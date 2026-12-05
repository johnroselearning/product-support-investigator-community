# Optional Grafana integration

The skill works without Grafana. Architecture:

```text
User → investigator → investigation question → evidence-provider contract
                                             → Grafana adapter → Loki / Prometheus
                                             → future providers
```

See [the common contract](../references/evidence-providers.md), [Grafana requests and limits](../references/grafana.md), and [the synthetic investigation example](../examples/grafana-checkout.md).

## Local runtime

Python 3.10+ and the standard library are sufficient. Configure `GRAFANA_URL` (HTTPS base URL, including a deployment subpath if needed) and `GRAFANA_TOKEN` using a trusted launcher or secret manager. Use a service account restricted to the necessary datasource metadata/read/query permissions. Do not put values in prompts, repository files, shell command history, Jira issues, or tool arguments. Never print the environment to diagnose setup.

Save only the non-secret request as JSON, then run from the repository/package root:

```bash
python3 scripts/grafana_evidence.py < request.json
```

Without configuration the CLI emits a `not_configured` evidence envelope. HTTP errors become access limitations; the investigator continues from user evidence or another provider. The CLI returns JSON even for provider failures: inspect `retrieval_status`, not the process exit code.

## Hotel API investigation (PSI only)

PSI can investigate Hotel API symptoms without a Jira issue by routing the request to the existing `search_logs` capability. Start an investigation with the product/service identifier, environment, and a bounded UTC window (maximum one hour), for example:

```text
Investigate the Hotel API symptom from 2026-12-05T10:31:00Z to 2026-12-05T10:33:00Z.
service=hotel-api environment=production request_id=req-81273
endpoint=/v1/rooms error_text="upstream timeout"
```

`request_id` or `correlation_id` is optional; `endpoint` and `error_text` are optional narrowing filters. The operator must supply the actual service value used by the Hotel API logs. PSI passes these fields through the existing evidence envelope and existing Grafana/Loki provider; it does not create a Hotel API client or a second log integration. Jira remains optional and is used only when an issue is supplied.

The following values are intentionally not guessed or committed here and must be supplied from trusted runtime configuration or the authorized Grafana installation:

- `GRAFANA_URL`: the HTTPS Grafana base URL, including any deployment subpath;
- `GRAFANA_TOKEN`: a secret-backed, least-privilege read-only service-account token;
- the Loki datasource UID (passed as the `datasource` value), verified through Grafana datasource metadata or trusted local configuration;
- the exact Loki label names and values for tenant, environment, and service, verified for the target installation;
- the Hotel API service identifier and environment value actually present in those labels.

The repository’s local demo configuration verifies only that its synthetic stack uses low-cardinality `service`, `environment`, and `level` labels and provisions a datasource named `Loki`; it does not establish the deployed datasource UID, Grafana URL, credentials, tenant label, or Hotel API labels. Do not put tokens in prompts, JSON requests, committed files, shell history, Jira issues, or output. A missing value returns `not_configured`/`invalid_configuration`; authentication, timeout, query, truncation, and availability failures are evidence-access limitations, not Hotel API failures. No successful live Hotel API query has been verified by this repository.

An existing read-only Grafana MCP integration can be used instead. No MCP server is automatically installed, registered, or required. Verify its permissions and enforce equivalent normalization/redaction/output bounds in its trusted backend. Never invoke mutation tools just because the MCP exposes them.

## Atlassian boundary

This release does not connect the deployed Forge app to Grafana. It preserves the current Jira action and manifest, and adds the common investigation behavior to the self-contained Rovo prompt. A future secure backend must enforce tenant/user authorization, datasource allowlists, limits, secret storage, and egress before exposing a telemetry action. Do not pass credentials through a Rovo action payload. See the platform contract above.

## Verification

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 scripts/validate_skill.py
python3 scripts/package_plugin.py
```

Tests use synthetic responses and no real credentials/network. They check acquisition and normalization; the behavior cases in `tests/cases.json` separately evaluate investigator reasoning. Live Grafana/MCP/Forge smoke tests require an authorized installation and are not part of offline validation.
