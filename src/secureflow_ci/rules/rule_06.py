from secureflow_ci.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "SECUREFLOW_CI-006"
    title = 'Review Deployment approval control'
    severity = 'high'
    field = 'deployment_approval'
    operator = 'falsey'
    expected = 'Production deployment lacks an approval gate'
    description = 'Detects risky value for deployment_approval'
    remediation = 'Require environment protection and independent approval.'
