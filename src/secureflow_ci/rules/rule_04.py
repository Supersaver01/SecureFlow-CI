from secureflow_ci.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "SECUREFLOW_CI-004"
    title = 'Review Third party actions unpinned control'
    severity = 'high'
    field = 'third_party_actions_unpinned'
    operator = 'truthy'
    expected = 'Third-party CI actions are not pinned to immutable commits'
    description = 'Detects risky value for third_party_actions_unpinned'
    remediation = 'Pin third-party actions to verified full commit SHAs.'
