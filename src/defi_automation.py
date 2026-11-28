"""DeFi strategy research framework (safe skeleton)."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class RiskLimits:
    max_position_pct: float = 5.0
    max_slippage_pct: float = 0.5
    cooldown_seconds: int = 60


@dataclass
class Action:
    name: str
    protocol: str
    action_type: str
    size_pct: float


class Strategy:
    def __init__(self, name: str, limits: RiskLimits, dry_run: bool = True):
        self.name = name
        self.limits = limits
        self.dry_run = dry_run
        self.log: list[dict] = []

    def prepare(self, action: Action) -> bool:
        if action.size_pct > self.limits.max_position_pct:
            self.log.append({"action": action.name, "status": "rejected", "reason": "position cap"})
            return False
        self.log.append({"action": action.name, "status": "prepared", "dry_run": self.dry_run})
        return True

    def evaluate(self, action: Action) -> dict:
        allowed = self.prepare(action)
        return {"strategy": self.name, "action": asdict(action), "allowed": allowed, "dry_run": self.dry_run}

    def report(self) -> str:
        return json.dumps(self.log, indent=2, ensure_ascii=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="DeFi strategy research framework")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    strategy = Strategy("sample", RiskLimits(), dry_run=True)
    if args.demo:
        print(strategy.evaluate(Action("demo-swap", "sample-dex", "swap", 1.0)))
        print(strategy.report())
    else:
        print("Use --demo. No adapter is bundled by design.")


if __name__ == "__main__":
    main()
