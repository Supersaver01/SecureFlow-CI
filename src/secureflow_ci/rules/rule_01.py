from secureflow_ci.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "SECUREFLOW_CI-001"
    title = 'Review Branch protection control'
    severity = 'high'
    field = 'branch_protection'
    operator = 'falsey'
    expected = 'Default branch protection is disabled'
    description = 'Detects risky value for branch_protection'
    remediation = 'Protect the default branch and require verified status checks.'
