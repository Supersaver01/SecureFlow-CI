from secureflow_ci.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "SECUREFLOW_CI-007"
    title = 'Review Artifact retention days control'
    severity = 'low'
    field = 'artifact_retention_days'
    operator = 'gt'
    expected = 365
    description = 'Detects risky value for artifact_retention_days'
    remediation = 'Set an appropriate artifact retention period and data lifecycle.'
