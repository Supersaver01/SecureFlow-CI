from secureflow_ci.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "SECUREFLOW_CI-002"
    title = 'Review Required reviews control'
    severity = 'medium'
    field = 'required_reviews'
    operator = 'lt'
    expected = 1
    description = 'Detects risky value for required_reviews'
    remediation = 'Require at least one independent review for protected changes.'
