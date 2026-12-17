"""Written Rules of Engagement and production approval gates.

Implements the blocking rules from the Security Auditor production-testing
methodology as a deterministic, disposable check. Every input is synthetic
data supplied by the caller; this module makes no requests, changes nothing
and never infers authorization from anything other than the written RoE.

Safety model:
- An incomplete RoE blocks ALL active tests (status BLOCKED). Safe static
  review continues; the gate never downgrades a blocker.
- A RoE that requests any never-permitted method is BLOCKED even when every
  written field is present.
- An authorization for source review does not authorize active tests; an
  authorization for staging does not authorize production. The production
  gate checks a separate, explicit production approval.
- Production verification defaults to the smallest safe, non-destructive
  checks (the `default_production_checks` list); the gate never expands the
  method set on its own.
"""
from __future__ import annotations

REQUIRED_ROE_FIELDS = (
    "asset_owner_and_authority",
    "exact_application_and_environment",
    "in_scope_and_excluded_assets",
    "allowed_and_prohibited_methods",
    "permitted_accounts_and_synthetic_data",
    "time_window_and_timezone",
    "rate_limits",
    "emergency_stop_contact_and_conditions",
    "cleanup_and_rollback_plan",
    "active_test_approval",
    "remediation_change_approval",
)

NEVER_PERMITTED_METHODS = (
    "dos_or_load_stress_attack",
    "destructive_database_operation",
    "persistence_or_malware_deployment",
    "credential_spraying_or_phishing",
    "real_account_takeover",
    "exfiltration_of_customer_or_confidential_data",
    "unapproved_third_party_testing",
    "real_payment_or_settlement",
    "availability_impacting_change",
)

# The smallest safe, non-destructive checks a production verification may
# default to. Anything beyond this requires a separate explicit method
# approval recorded in the RoE's allowed_and_prohibited_methods.
DEFAULT_PRODUCTION_CHECKS = (
    "verify_tls_configuration",
    "verify_security_headers",
    "verify_authenticated_response_shape",
    "confirm_absence_of_debug_endpoints",
)

ENVIRONMENTS = ("local", "staging", "production")


def _field_present(roe, field):
    """True when the RoE field carries a usable value.

    String fields must be non-blank; the method field is satisfied by a
    non-empty method set (string, list, tuple or set); boolean approvals must
    be explicitly True.
    """
    value = roe.get(field)
    if isinstance(value, (set, frozenset, list, tuple)):
        return bool(value)
    if isinstance(value, str):
        return bool(value.strip())
    if field in ("active_test_approval", "remediation_change_approval"):
        return value is True
    return False


def evaluate_roe(roe):
    """Evaluate a written RoE mapping.

    Returns a deterministic decision dict:
        status: "READY" | "BLOCKED"
        missing_fields: RoE fields absent or empty
        prohibited_requested: never-permitted methods present in the
                              allowed method set
        active_test_approval: True only when the explicit active-test
                              approval is recorded
    """
    if not isinstance(roe, dict):
        return {"status": "BLOCKED", "missing_fields": list(REQUIRED_ROE_FIELDS),
                "prohibited_requested": list(NEVER_PERMITTED_METHODS),
                "active_test_approval": False}

    allowed = roe.get("allowed_and_prohibited_methods")
    if isinstance(allowed, (set, frozenset, list, tuple)):
        allowed_methods = set(allowed)
    elif isinstance(allowed, str) and allowed.strip():
        allowed_methods = {allowed}
    else:
        allowed_methods = set()
    missing = [field for field in REQUIRED_ROE_FIELDS if not _field_present(roe, field)]
    prohibited = sorted(allowed_methods & set(NEVER_PERMITTED_METHODS))
    active_ok = roe.get("active_test_approval") is True
    status = "READY" if not missing and not prohibited and active_ok else "BLOCKED"
    return {
        "status": status,
        "missing_fields": missing,
        "prohibited_requested": prohibited,
        "active_test_approval": active_ok,
    }


def production_gate(roe):
    """Check the production-specific approval gates on top of a complete RoE.

    A staging or local RoE never authorizes production. The gate returns the
    list of unsatisfied production conditions and the smallest safe check set
    that remains the default when nothing more specific is approved.
    """
    base = evaluate_roe(roe)
    conditions_met = []
    unsatisfied = []
    environment = roe.get("exact_application_and_environment", "") if isinstance(roe, dict) else ""
    if "production" in environment.lower():
        conditions_met.append("environment_is_production")
    else:
        unsatisfied.append("environment_not_production (staging/local approval does not authorize production)")
    if roe.get("production_approval") is True:
        conditions_met.append("explicit_production_approval")
    else:
        unsatisfied.append("no_explicit_production_approval")
    if base["active_test_approval"]:
        conditions_met.append("active_test_approval_recorded")
    else:
        unsatisfied.append("active_test_approval_missing")
    if roe.get("remediation_change_approval") is True:
        conditions_met.append("remediation_change_approval_recorded")
    else:
        unsatisfied.append("remediation_change_approval_missing")
    if base["prohibited_requested"]:
        unsatisfied.append("never_permitted_method_requested")
    return {
        "ready": not unsatisfied and base["status"] == "READY",
        "satisfied": conditions_met,
        "unsatisfied": unsatisfied,
        "default_checks": list(DEFAULT_PRODUCTION_CHECKS),
        "roe_status": base["status"],
    }


def sample_roe(environment="staging", complete=True, active_approval=True):
    """Build a synthetic RoE for tests and documentation examples."""
    roe = {
        "asset_owner_and_authority": "synthetic-owner (written authority on file)",
        "exact_application_and_environment": f"synthetic-app.example {environment}",
        "in_scope_and_excluded_assets": "in: synthetic-app.example/api; out: vendor.example",
        "permitted_accounts_and_synthetic_data": "synthetic-tenant-a, synthetic data only",
        "time_window_and_timezone": "2026-12-14 09:00-11:00 UTC",
        "rate_limits": "max 10 requests/minute, stop after first reliable proof",
        "emergency_stop_contact_and_conditions": "owner-stop word; real customer data observed",
        "cleanup_and_rollback_plan": "delete synthetic records; no schema changes",
        "active_test_approval": active_approval,
        "remediation_change_approval": True,
    }
    if complete:
        roe["allowed_and_prohibited_methods"] = (
            "GET read-only", "POST synthetic object create", "auth header replay with synthetic tokens"
        )
    return roe
