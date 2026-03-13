from secureflow_ci.models.asset import Asset
from secureflow_ci.models.scan import ScanResult
from secureflow_ci.engine.evaluator import Evaluator
from secureflow_ci.engine.normalizer import normalize_inventory
from secureflow_ci.engine.dedupe import deduplicate

class Scanner:
    def __init__(self, evaluator=None): self.evaluator = evaluator or Evaluator()
    def scan(self, raw_assets):
        normalized = normalize_inventory(raw_assets)
        assets = [Asset.from_dict(item) for item in normalized]
        findings = []
        for asset in assets: findings.extend(self.evaluator.evaluate(asset))
        return ScanResult(scanned_assets=len(assets), findings=deduplicate(findings))
