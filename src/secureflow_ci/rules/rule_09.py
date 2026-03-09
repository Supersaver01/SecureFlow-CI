from secureflow_ci.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "SECUREFLOW_CI-009"
    title = 'Review Dependency scanning control'
    severity = 'medium'
    field = 'dependency_scanning'
    operator = 'falsey'
    expected = 'Dependency vulnerability scanning is missing'
    description = 'Detects risky value for dependency_scanning'
    remediation = 'Scan dependencies and define severity-based failure thresholds.'
