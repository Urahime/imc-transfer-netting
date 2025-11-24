"""Parsing utilities: read transfers XML and map portfolios to accounts."""
from decimal import Decimal
from pathlib import Path
from typing import Dict, List
import xml.etree.ElementTree as ET


def parse_transfers(xml_path: Path) -> List[dict]:
    """Parse input XML into rows with keys: PrdId, PrtflNm, Qty, Side, TrsfId."""
    root = ET.parse(xml_path).getroot()
    rows = []
    for tr in root.findall("Trsf"):
        prd = tr.findtext("PrdId").strip()
        prtfl = tr.findtext("PrtflNm").strip()
        qty = Decimal(tr.findtext("Qty").strip())
        side = tr.findtext("Side").strip().upper() if tr.findtext("Side") is not None else "BUY"
        trsf_id = tr.findtext("TrsfId").strip() if tr.findtext("TrsfId") is not None else None
        rows.append({"PrdId": prd, "PrtflNm": prtfl, "Qty": qty, "Side": side, "TrsfId": trsf_id})
    return rows


def map_to_accounts(rows: List[dict], mapping: Dict[str, str]) -> Dict[str, Dict[str, Decimal]]:
    """Aggregate net deltas per product/account. BUY => +qty, SELL => -qty."""
    from collections import defaultdict
    result: Dict[str, Dict[str, Decimal]] = defaultdict(lambda: defaultdict(Decimal))
    for r in rows:
        portfolio = r["PrtflNm"]
        if portfolio not in mapping:
            raise KeyError(f"Portfolio '{portfolio}' not found in accounts mapping")
        account = mapping[portfolio]
        qty = r["Qty"] if r["Side"] == "BUY" else -r["Qty"]
        result[r["PrdId"]][account] += qty
    return result