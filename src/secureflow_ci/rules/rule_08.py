from secureflow_ci.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "SECUREFLOW_CI-008"
    title = 'Review Code scanning control'
    severity = 'medium'
    field = 'code_scanning'
    operator = 'falsey'
    expected = 'Code scanning is not enabled in CI'
    description = 'Detects risky value for code_scanning'
    remediation = 'Run static analysis on pull requests and scheduled builds.'
