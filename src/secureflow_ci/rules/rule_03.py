from secureflow_ci.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "SECUREFLOW_CI-003"
    title = 'Review Workflow permissions control'
    severity = 'critical'
    field = 'workflow_permissions'
    operator = 'eq'
    expected = 'write-all'
    description = 'Detects risky value for workflow_permissions'
    remediation = 'Use least-privilege workflow and job-level permissions.'
