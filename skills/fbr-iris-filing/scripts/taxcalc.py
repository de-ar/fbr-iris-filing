#!/usr/bin/env python3
"""Independent tax computation and IRIS cross-check (TY 2026 salaried pack).

Usage:
  python3 taxcalc.py input.json [--check iris_totals.json]
  python3 taxcalc.py --self-test

Input JSON:
{
  "tax_year": 2026,
  "normal_income": [{"name": "salary", "amount": 3600000}],
  "final_items": [
    {"name": "export of services 154A", "base": 50000, "rate": 0.01, "tax_withheld": 0}
  ],
  "adjustable_wht": 480000,
  "refund_adjustment": 0
}
A final item may provide "tax_charged" explicitly instead of "rate".
Only the verified TY 2026 pack is implemented; other years are refused on purpose.
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

CHECK_KEYS = [
    "total_income",
    "taxable_income",
    "normal_tax",
    "final_tax",
    "tax_chargeable",
    "withholding",
    "refundable",
    "payable",
]


def D(x) -> Decimal:
    return Decimal(str(x))


def round_rupee(x: Decimal) -> Decimal:
    return x.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def normal_tax_2026(taxable: Decimal) -> Decimal:
    """Salaried slabs for TY 2026 (Finance Act 2025), half-up to whole rupees."""
    if taxable <= 600_000:
        return Decimal(0)
    if taxable <= 1_200_000:
        return round_rupee((taxable - 600_000) * D("0.01"))
    if taxable <= 2_200_000:
        return round_rupee(D(6_000) + (taxable - 1_200_000) * D("0.11"))
    if taxable <= 3_200_000:
        return round_rupee(D(116_000) + (taxable - 2_200_000) * D("0.23"))
    if taxable <= 4_100_000:
        return round_rupee(D(346_000) + (taxable - 3_200_000) * D("0.30"))
    return round_rupee(D(616_000) + (taxable - 4_100_000) * D("0.35"))


def compute(data: dict) -> dict:
    year = int(data.get("tax_year", 0))
    if year != 2026:
        raise ValueError(
            f"no verified year pack for tax_year={data.get('tax_year')!r}; build and verify one first"
        )

    normal_rows = []
    taxable = Decimal(0)
    for row in data.get("normal_income", []):
        amount = D(row["amount"])
        if amount < 0:
            raise ValueError(f"negative normal income: {row.get('name')!r}")
        taxable += amount
        normal_rows.append({"name": row.get("name", "normal income"),
                            "amount": int(round_rupee(amount))})

    final_rows = []
    final_tax = Decimal(0)
    final_wht = Decimal(0)
    final_bases = Decimal(0)
    for item in data.get("final_items", []):
        base = D(item["base"])
        if base < 0:
            raise ValueError(f"negative final base: {item.get('name')!r}")
        if item.get("tax_charged") is not None:
            tax = round_rupee(D(item["tax_charged"]))
        elif item.get("rate") is not None:
            tax = round_rupee(base * D(item["rate"]))
        else:
            raise ValueError(f"final item needs rate or tax_charged: {item.get('name')!r}")
        wht = round_rupee(D(item.get("tax_withheld", 0)))
        final_bases += base
        final_tax += tax
        final_wht += wht
        final_rows.append({
            "name": item.get("name", "final item"),
            "base": int(round_rupee(base)),
            "tax_charged": int(tax),
            "tax_withheld": int(wht),
        })

    taxable_r = round_rupee(taxable)
    normal_tax = normal_tax_2026(taxable_r)
    chargeable = normal_tax + round_rupee(final_tax)
    withholding = round_rupee(D(data.get("adjustable_wht", 0))) + final_wht
    balance = withholding - chargeable - round_rupee(D(data.get("refund_adjustment", 0)))

    return {
        "tax_year": 2026,
        "total_income": int(round_rupee(taxable_r + final_bases)),
        "taxable_income": int(taxable_r),
        "normal_tax": int(normal_tax),
        "final_tax": int(round_rupee(final_tax)),
        "tax_chargeable": int(chargeable),
        "withholding": int(withholding),
        "refundable": int(balance) if balance > 0 else 0,
        "payable": int(-balance) if balance < 0 else 0,
        "lines": {"normal_income": normal_rows, "final_items": final_rows},
    }


def self_test() -> None:
    slabs = [
        (0, 0), (500_000, 0), (600_000, 0), (1_200_000, 6_000),
        (2_200_000, 116_000), (3_200_000, 346_000), (4_100_000, 616_000),
        (4_500_000, 756_000),
    ]
    for income, expected in slabs:
        got = int(normal_tax_2026(D(income)))
        assert got == expected, (income, got, expected)

    sample = {
        "tax_year": 2026,
        "normal_income": [
            {"name": "salary", "amount": 3_600_000},
            {"name": "other normal", "amount": 20_000},
        ],
        "final_items": [
            {"name": "export of services 154A", "base": 50_000, "rate": 0.01, "tax_withheld": 0},
            {"name": "CGT 37A", "base": 10_000, "rate": 0.15, "tax_withheld": 1_500},
            {"name": "dividend", "base": 1_000, "rate": 0.15, "tax_withheld": 150},
        ],
        "adjustable_wht": 480_000,
        "refund_adjustment": 0,
    }
    res = compute(sample)
    assert res["total_income"] == 3_681_000
    assert res["taxable_income"] == 3_620_000
    assert res["normal_tax"] == 472_000
    assert res["final_tax"] == 2_150
    assert res["tax_chargeable"] == 474_150
    assert res["withholding"] == 481_650
    assert res["refundable"] == 7_500 and res["payable"] == 0

    payable_case = compute({
        "tax_year": 2026,
        "normal_income": [{"name": "salary", "amount": 1_000_000}],
        "final_items": [],
        "adjustable_wht": 0,
    })
    assert payable_case["normal_tax"] == 4_000
    assert payable_case["payable"] == 4_000 and payable_case["refundable"] == 0

    try:
        compute({"tax_year": 2025, "normal_income": []})
        raise AssertionError("unverified tax year was accepted")
    except ValueError:
        pass
    print("taxcalc self-test OK")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?")
    ap.add_argument("--check", metavar="IRIS_TOTALS_JSON")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if not args.input:
        ap.error("input.json required (or --self-test)")
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    try:
        result = compute(data)
    except (ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    if args.check:
        expected = json.loads(Path(args.check).read_text(encoding="utf-8"))
        mismatches = []
        for key in CHECK_KEYS:
            if key in expected and int(expected[key]) != result[key]:
                mismatches.append((key, expected[key], result[key]))
        if mismatches:
            for key, exp, got in mismatches:
                print(f"MISMATCH {key}: IRIS={exp} computed={got}", file=sys.stderr)
            return 1
        print("MATCH: IRIS totals equal independent computation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
