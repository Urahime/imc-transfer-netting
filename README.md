# Bank Transfer Netting Project

Converts portfolio-level transfers (XML) into a minimized set of account-to-account transfers (XML),
reducing bank fees while preserving final balances.

Run: `python main.py data/sample_transfers.xml data/accounts.json --first-name YourName`
Tests: `pytest -q`
