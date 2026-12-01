"""Recalculate scenario allowances and capacity; this does not validate prices."""

from decimal import Decimal
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    assumptions = json.loads((root / "docs/planning/estimates.json").read_text())
    people = assumptions["contributors"]
    print("Fictional planning arithmetic; not vendor quotes or observed effort.")
    for person in people:
        if len(person["planned"]) != 4 or len(person["available"]) != 4:
            raise ValueError("Each contributor needs four weekly allocations.")
        if person["follow_up"] < 0 or any(
            not 0 <= planned <= available
            for planned, available in zip(person["planned"], person["available"])
        ):
            raise ValueError(f"Invalid or overallocated capacity: {person['role']}")
    for label, subset in (
        ("Engineering", [p for p in people if p["group"] == "engineering"]),
        ("All contributors", people),
    ):
        weekly = [sum(p["planned"][week] for p in subset) for week in range(4)]
        available = sum(sum(p["available"]) for p in subset)
        print(f"{label}: weekly {weekly}; planned {sum(weekly)}h; "
              f"available {available}h; reserve {available - sum(weekly)}h")
    contributor_total = sum(sum(p["planned"]) + p["follow_up"] for p in people)
    manager = assumptions["manager"]
    manager_total = sum(manager["planned"]) + manager["follow_up"]
    print(f"Including follow-up: contributors {contributor_total}h + manager "
          f"{manager_total}h = {contributor_total + manager_total}h (client time extra)")

    fixed = sum(assumptions["fixed_allowances_thb"].values())
    reserved = fixed + assumptions["contingency_thb"] + assumptions["follow_up_allowance_thb"]
    rate = Decimal(assumptions["allowance_per_attempt_thb"])
    attempts = assumptions["attempts_per_ticket"]
    budget = assumptions["operating_budget_thb"]
    for tickets in assumptions["ticket_scenarios"]:
        total = reserved + tickets * attempts * rate
        print(f"{tickets:,} tickets: {tickets * attempts:,} attempts; "
              f"THB {total:,.0f}; headroom THB {budget - total:,.0f}")
        if total > budget:
            raise ValueError("A planned base-rate scenario exceeds the budget.")
    base = reserved + assumptions["base_tickets"] * attempts * rate
    print(f"Base envelope: THB {base:,.0f}; fixed/reserved THB {reserved:,.0f}")
    if base >= Decimal("0.8") * budget:
        raise ValueError("Base plan reaches the proposed 80% warning boundary.")
    doubled_base = reserved + assumptions["base_tickets"] * attempts * rate * 2
    joint_stress = reserved + max(assumptions["ticket_scenarios"]) * attempts * rate * 2
    print(f"Double allowance, base volume: THB {doubled_base:,.0f}")
    print(f"Joint volume/allowance stress: THB {joint_stress:,.0f}; "
          f"headroom THB {budget - joint_stress:,.0f} (requires replan before launch)")
    print("Capacity and base-rate budget arithmetic passed. "
          "Document consistency and client agreement require review.")


if __name__ == "__main__":
    main()
