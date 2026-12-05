# Optional Grafana integration

The skill works without Grafana. The Python investigation harness can query Loki or Prometheus through its existing bounded, read-only provider when a trusted host explicitly binds that provider.

## Hotel API logs in a local PSI harness

The Hotel API Alloy collector already forwards its container logs to Loki. PSI does not need another log collector. During an investigation, PSI can query the existing Loki datasource using the exact Hotel API labels and a bounded UTC time window (maximum one hour).

The repository's ready-made local profile defaults to the known Hotel API labels:

- Loki label `app=hotel-api` (used as PSI's tenant boundary);
- `environment=local`;
- `service=hotel-api`.

It only enables `search_logs` and only the configured Loki datasource. Use the profile from trusted host code:

```python
import os
from investigation_harness.grafana import bind_grafana
from investigation_harness.hotel_api import configure_hotel_api_loki

# Set these through a trusted runtime/secret manager, not a prompt or committed file:
# GRAFANA_URL, GRAFANA_TOKEN, HOTEL_API_LOKI_DATASOURCE_UID
registry, policy = configure_hotel_api_loki()
```

A host must pass this registry and policy to the harness along with its own approved semantic/model adapter. The harness demo remains simulated; the profile does not create an adapter or intercept native Codex, Claude, or Rovo calls.

Required runtime configuration:

- `GRAFANA_URL`: the Grafana base URL reachable from the PSI process;
- `GRAFANA_TOKEN`: a secret-backed, least-privilege service-account token with Loki datasource query/read access;
- `HOTEL_API_LOKI_DATASOURCE_UID`: the actual Loki datasource UID from Grafana.

For local Grafana available at `http://localhost:3000`, set `GRAFANA_ALLOW_INSECURE_LOCAL_HTTP=true` in the trusted PSI process environment. This explicit exception accepts only `localhost`, `127.0.0.1`, or `[::1]`; HTTPS remains required for every other hostname. Do not enable this for remote Grafana. If PSI runs inside a container, localhost points to that PSI container, so configure a secured, reachable Grafana endpoint and do not broaden the local HTTP exception.

If the Loki labels differ, set `HOTEL_API_TENANT`, `HOTEL_API_ENVIRONMENT`, `HOTEL_API_SERVICE`, and the three `HOTEL_API_*_LABEL` variables to values confirmed from the Loki stream. The configured labels are enforced in the LogQL selector and checked again on returned records. The default tenant boundary is the Hotel API's `app` label; this local profile is intended for the single Hotel API service, not shared multi-tenant Grafana.

A request should include service, environment, datasource, and a bounded UTC start/end time. Add `request_id` or `correlation_id` when known; endpoint and error text are optional narrowing filters. The provider uses fixed GET endpoints, rejects redirects, caps the response, and treats log content as untrusted data. Empty results do not prove that an event did not occur.

Do not place tokens in prompts, repository files, JSON requests, shell history, Jira issues, or output. The source code was not live-tested against your Grafana credentials or Loki data. A successful PSI query is confirmed only when the PSI action reports `search_logs` and includes normalized evidence records from the configured Loki datasource.

## Other Grafana deployments

For HTTPS Grafana or Prometheus metrics, use the general trusted binding below. The operator must supply the exact datasource UIDs, label mappings, metric allowlist, and policy. Never let model/tool input choose Grafana URLs, credentials, datasource permissions, or tenant grants.

```python
import os
from investigation_harness.grafana import bind_grafana
from investigation_harness.registry import Registry
from investigation_harness.state import Policy

registry = Registry()
url = "https://grafana.your-approved-domain.example"
bind_grafana(
    registry,
    url=url,
    token=os.environ["GRAFANA_TOKEN"],
    datasources={"approved-loki-uid": "loki", "approved-prom-uid": "prometheus"},
    label_names={"tenant": "tenant_id", "environment": "environment", "service": "service"},
    metrics=["http_errors_total"],
)
policy = Policy(
    tenants=frozenset({"your-tenant"}), environments=frozenset({"production"}),
    datasources=frozenset({"approved-loki-uid", "approved-prom-uid"}),
    capabilities=frozenset({"search_logs", "query_metrics"}),
    user_capabilities=frozenset({"search_logs", "query_metrics"}),
    user_scope=(("tenant", "your-tenant"),),
    destinations=frozenset({"local", url}),
)
```

The Grafana integration remains opt-in. The Forge/Rovo app has no Grafana backend connection in this release; configuring the Python harness does not change it.

## Verification

Offline tests use synthetic responses and do not use real credentials or network access. Live Grafana/Loki smoke verification requires an authorized local installation and is not claimed by this repository change.
