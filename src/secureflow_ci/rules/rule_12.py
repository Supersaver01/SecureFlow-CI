from secureflow_ci.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "SECUREFLOW_CI-012"
    title = 'Review Secret scanning control'
    severity = 'high'
    field = 'secret_scanning'
    operator = 'falsey'
    expected = 'Repository secret scanning is disabled'
    description = 'Detects risky value for secret_scanning'
    remediation = 'Enable secret scanning and push protection where available.'
