#!/usr/bin/env python3

import sys
import os
print(f"Current working directory: {os.getcwd()}")
print(f"Python path : {sys.path}")
print(f"Scipt location: {__file__}")
from pathlib import Path
import argparse
import json
from imcnetting import parse_transfers, map_to_accounts, build_transfers
from imcnetting.writer import write_xml

def main():
    parser = argparse.ArgumentParser(description="Net portfolio transfers into minimal account transfers")
    parser.add_argument("transfers_xml", type=Path, help="Path to transfers XML")
    parser.add_argument("accounts_json", type=Path, help="Path to accounts JSON mapping")
    parser.add_argument("--first-name", type=str, default="Candidate", help="Output filename first name")
    parser.add_argument("--outdir", type=Path, default=Path('.'), help="Output directory")
    args = parser.parse_args()

    rows = parse_transfers(args.transfers_xml)
    mapping = json.loads(args.accounts_json.read_text())
    deltas = map_to_accounts(rows, mapping)
    transfers = build_transfers(deltas)

    out = args.outdir / f"output_{args.first_name}.xml"
    write_xml(transfers, out)
    print(f"Wrote {out} with {len(transfers)} transfers")

if __name__ == '__main__':
    main()
