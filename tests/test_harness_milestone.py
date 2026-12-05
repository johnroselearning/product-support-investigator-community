"""Deterministic milestone checks; all providers and decisions are synthetic."""
import unittest
import json
from investigation_harness.engine import Harness
from investigation_harness.fixtures import FULL_SCOPE, fixture_registry, policy, scenario
from investigation_harness.service_map import ServiceMap
from investigation_harness.corpus import INPUTS, load_cases
from investigation_harness.behavior_trials import investigator_input, call
from scripts.validate_evaluation_corpus import validate_corpus


class ServiceMappingTests(unittest.IsolatedAsyncioTestCase):
    async def test_mapping_is_only_a_bounded_lead_and_events_are_content_free(self):
        mapping = ServiceMap([{"service": "checkout", "aliases": ["cart"], "routes": ["/pay"],
                               "components": ["api"], "environments": ["production"],
                               "datasources": ["private"], "telemetry_labels": {"service": "checkout"},
                               "dependencies": ["payments"], "owners": ["team"]}])
        self.assertEqual(mapping.leads("cart")[0]["service"], "checkout")
        self.assertEqual(mapping.leads(None), [])
        request, model = scenario("checkout")
        state = await Harness(model, fixture_registry("checkout"), policy(), service_map=mapping).run(request, parent_investigation_id="parent123")
        choice = next(payload for stage, payload in model.payloads if stage == "choose")
        self.assertEqual(choice["service_leads"][0]["datasources"], ["private"])
        self.assertTrue(all(a.get("inputs", {}).get("datasource") != "private" for a in state.actions))
        done = next(e for e in state.events if e["phase"] == "call" and e["status"] != "started")
        self.assertIn("duration_ms", done)
        self.assertIn("retry_count", done)
        self.assertEqual(done["parent_investigation_id"], "parent123")
        self.assertIn("evidence_refs", next(e for e in state.events if e["phase"] == "evidence_update"))
        self.assertNotIn("private", str(state.events))

    def test_bad_mapping_is_rejected(self):
        for entry in ({"service": "x", "token": "secret"}, {"service": "x", "aliases": "bad"}):
            with self.assertRaises(ValueError):
                ServiceMap([entry])


class EvaluationFixtureTests(unittest.TestCase):
    def test_requests_are_regenerated_synthetic_inputs_with_separate_grading(self):
        self.assertEqual(validate_corpus(), 36)
        public = json.loads(INPUTS.read_text())
        self.assertTrue(all(set(c) == {'id', 'request'} for c in public['cases']))
        self.assertTrue(all('expected' in c for c in load_cases()['cases']))

    def test_full_skill_export_hides_grader_and_unqueried_tool_responses(self):
        def keys(value):
            if isinstance(value, dict):
                return set(value) | set().union(*(keys(v) for v in value.values()))
            if isinstance(value, list):
                return set().union(*(keys(v) for v in value))
            return set()
        for key in ('R01', 'R04', 'R06', 'R09', 'R10'):
            exported = investigator_input(key)
            self.assertFalse(keys(exported) & {'expected', 'expect', 'responses', 'coverage_tier', 'human_review'})
        self.assertEqual(investigator_input('R01')['available_synthetic_tools'], [])

    def test_provider_failure_and_truncation_fixtures_preserve_distinct_coverage(self):
        scope = {**{k: v for k, v in FULL_SCOPE.items() if k != 'repository'}, 'start': '2026-11-04T10:31:00Z', 'end': '2026-11-04T10:33:00Z', 'limit': 10}
        auth = call('G02', 'search_logs', scope)
        self.assertEqual(auth['status'], 'unavailable')
        self.assertFalse(auth['records'])
        self.assertIn('authentication_failed', auth['limitations'][0])
        partial = call('G06', 'search_logs', scope)
        self.assertEqual(partial['status'], 'partial')
        self.assertTrue(partial['limitations'])
        with self.assertRaises(ValueError):
            call('G02', 'search_logs', {**scope, 'tenant': 'globex'})
        with self.assertRaises(ValueError):
            call('R01', 'search_logs', scope)

    def test_control_windows_keep_resource_scope_and_resolution(self):
        scope = {**{k: v for k, v in FULL_SCOPE.items() if k != 'repository'}, 'datasource': 'prom-checkout', 'start': '2026-11-04T10:31:00Z',
                 'end': '2026-11-04T10:33:00Z', 'metric': 'http_error_rate', 'limit': 10}
        failing = call('R04', 'query_metrics', scope)
        success = call('R04', 'query_metrics', {**scope, 'start': '2026-11-04T10:21:00Z', 'end': '2026-11-04T10:23:00Z'})
        for key in ('tenant', 'environment', 'service', 'datasource'):
            self.assertEqual(failing['records'][0]['scope'][key], success['records'][0]['scope'][key])
        self.assertIn('step_seconds=30', failing['records'][0]['excerpt'])
        self.assertIn('step_seconds=30', success['records'][0]['excerpt'])

    def test_mixed_fixture_cannot_use_the_psi_repository_as_customer_scope(self):
        args = {'workflow': 'psi_maintenance', 'repository': 'psi/project',
                'path': 'investigation_harness/routing.json', 'revision': 'synthetic-baseline'}
        result = call('R06', 'read_repository_file', args)
        self.assertEqual(result['records'][0]['evidence_scope'], 'psi_execution')
        self.assertNotIn('C-private', json.dumps(result))
        for invalid in ({**args, 'workflow': 'customer_investigation'},
                        {**args, 'repository': 'acme/shop'}):
            with self.assertRaises(ValueError):
                call('R06', 'read_repository_file', invalid)
