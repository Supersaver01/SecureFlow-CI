from secureflow_ci.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "SECUREFLOW_CI-011"
    title = 'Review Provenance required control'
    severity = 'medium'
    field = 'provenance_required'
    operator = 'falsey'
    expected = 'Release provenance is not required'
    description = 'Detects risky value for provenance_required'
    remediation = 'Generate verifiable build provenance for published artifacts.'
