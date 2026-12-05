"""Trusted local Hotel API → Loki configuration for the Python PSI harness.

This binds only the operator-approved Loki datasource and the Hotel API labels.
It does not start a collector or alter the Forge/Rovo/Codex native runtimes.
"""
import os

from .grafana import bind_grafana
from .registry import Registry
from .state import Policy


def configure_hotel_api_loki():
    """Return a read-only Registry and Policy for this local Hotel API instance.

    Required secrets/configuration:
      GRAFANA_URL, GRAFANA_TOKEN, HOTEL_API_LOKI_DATASOURCE_UID

    Known Hotel API labels default to app=hotel-api, service=hotel-api,
    environment=local. Override through the HOTEL_API_* variables only when
    confirmed from the Loki stream labels.
    """
    url = os.environ.get("GRAFANA_URL", "").strip()
    token = os.environ.get("GRAFANA_TOKEN", "")
    datasource_uid = os.environ.get("HOTEL_API_LOKI_DATASOURCE_UID", "").strip()
    if not url or not token or not datasource_uid:
        raise ValueError(
            "Set GRAFANA_URL, GRAFANA_TOKEN, and HOTEL_API_LOKI_DATASOURCE_UID "
            "in the trusted PSI runtime environment"
        )

    tenant = os.environ.get("HOTEL_API_TENANT", "hotel-api").strip()
    environment = os.environ.get("HOTEL_API_ENVIRONMENT", "local").strip()
    service = os.environ.get("HOTEL_API_SERVICE", "hotel-api").strip()
    labels = {
        "tenant": os.environ.get("HOTEL_API_TENANT_LABEL", "app").strip(),
        "environment": os.environ.get("HOTEL_API_ENVIRONMENT_LABEL", "environment").strip(),
        "service": os.environ.get("HOTEL_API_SERVICE_LABEL", "service").strip(),
    }
    allow_local_http = os.environ.get("GRAFANA_ALLOW_INSECURE_LOCAL_HTTP", "").lower() == "true"

    registry = Registry()
    bind_grafana(
        registry,
        url=url,
        token=token,
        datasources={datasource_uid: "loki"},
        label_names=labels,
        allow_local_http=allow_local_http,
    )
    capability = frozenset({"search_logs"})
    policy = Policy(
        tenants=frozenset({tenant}),
        environments=frozenset({environment}),
        datasources=frozenset({datasource_uid}),
        capabilities=capability,
        user_capabilities=capability,
        user_scope=(("tenant", tenant), ("environment", environment), ("service", service)),
        destinations=frozenset({"local", url.rstrip("/")}),
    )
    return registry, policy
