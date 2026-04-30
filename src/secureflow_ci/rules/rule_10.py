from secureflow_ci.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "SECUREFLOW_CI-010"
    title = 'Review Runner persistent control'
    severity = 'high'
    field = 'runner_persistent'
    operator = 'truthy'
    expected = 'Build runner is persistent across untrusted jobs'
    description = 'Detects risky value for runner_persistent'
    remediation = 'Use ephemeral isolated runners for pull requests and releases.'
