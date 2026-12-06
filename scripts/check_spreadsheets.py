#!/usr/bin/env python3
"""Recalculate the Mosca spreadsheets with an independent formula engine and
check the worked examples give the expected RED / GREEN results.

    pip install openpyxl==3.1.5 formulas==1.3.4
    python3 scripts/check_spreadsheets.py
"""
import os
import sys

import formulas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHECKS = [
    ("labs/03-mosca-calculator/mosca_calculator.xlsx", "CALCULATOR", {
        2: ["RED", "RED", "RED"],        # patient records: x=20, y=5
        3: ["GREEN", "GREEN", "GREEN"],  # marketing data: x=1, y=2
        4: ["", "", ""],                 # blank row stays blank
        13: ["", "", ""],                # last blank row
    }),
    ("capstone/example/quantum_readiness_pack_example.xlsx", "2 MOSCA ASSESSMENT", {
        2: ["RED", "RED", "RED"],        # 20 + 5
        4: ["GREEN", "RED", "RED"],      # 8 + 3 = 11
        5: ["GREEN", "GREEN", "RED"],    # 7 + 2 = 9
        6: ["GREEN", "GREEN", "GREEN"],  # 1 + 2 = 3
    }),
]

failed = 0
for rel, sheet, expected in CHECKS:
    sol = formulas.ExcelModel().loads(os.path.join(ROOT, rel)).finish().calculate()
    values = {}
    for key, val in sol.items():
        if f"[{os.path.basename(rel).upper()}]{sheet}!" in key.upper().replace("'", ""):
            values[key.split("!")[-1]] = val.value[0][0]
    for row, want in expected.items():
        got = [values.get(f"{col}{row}") for col in "HIJ"]
        ok = got == want
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {rel} row {row}: {got}" + ("" if ok else f" (expected {want})"))

print("All spreadsheet checks passed." if not failed else f"{failed} spreadsheet check(s) failed.")
sys.exit(1 if failed else 0)
