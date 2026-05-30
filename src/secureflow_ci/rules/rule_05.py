from secureflow_ci.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "SECUREFLOW_CI-005"
    title = 'Review Secrets in logs control'
    severity = 'critical'
    field = 'secrets_in_logs'
    operator = 'truthy'
    expected = 'Workflow may expose secrets in logs'
    description = 'Detects risky value for secrets_in_logs'
    remediation = 'Mask secrets, avoid shell tracing and never print credentials.'
