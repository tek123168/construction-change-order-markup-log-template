#!/usr/bin/env python3
"""Calculate itemized Change Order totals (direct cost + OH&P + bond)
and roll forward the revised contract sum."""

import csv
import sys
from decimal import Decimal, ROUND_HALF_UP

def q2(d: Decimal) -> Decimal:
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def run(csv_path: str, original_contract: Decimal = Decimal("145000.00")) -> None:
    approved_total = Decimal("0.00")
    pending_total = Decimal("0.00")
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            direct = Decimal(row["labor_usd"]) + Decimal(row["material_usd"]) + Decimal(row["sub_usd"])
            ohp = q2(direct * (Decimal(row["ohp_pct"]) / Decimal("100")))
            bond = q2((direct + ohp) * (Decimal(row["bond_pct"]) / Decimal("100")))
            total = direct + ohp + bond
            st = row["status"].strip().lower()
            if st == "approved":
                approved_total += total
            elif st == "pending":
                pending_total += total
            print(f"{row['co_number']} [{row['status']:8s}] Direct=${direct:.2f} OH&P=${ohp:.2f} Bond=${bond:.2f} -> Total=${total:.2f}")
    print(f"Original Contract:      ${original_contract:,.2f}")
    print(f"Approved Change Orders: ${approved_total:,.2f}")
    print(f"Revised Contract Sum:   ${original_contract + approved_total:,.2f}")
    print(f"Pending Exposure:       ${pending_total:,.2f}")

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "sample_change_order_log.csv")
