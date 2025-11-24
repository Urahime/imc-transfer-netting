from __future__ import annotations
from collections import deque
from decimal import Decimal
from typing import Dict, List, Tuple
from uuid import uuid4


class Transfer:
    __slots__ = ("product", "acc_from", "acc_to", "qty", "trsf_id")

    def __init__(self, product: str, acc_from: str, acc_to: str, qty: Decimal):
        self.product = product
        self.acc_from = acc_from
        self.acc_to = acc_to
        self.qty = qty
        self.trsf_id = str(uuid4())

    def as_dict(self):
        return {
            "PrdId": self.product,
            "AccFrom": self.acc_from,
            "AccTo": self.acc_to,
            "Qty": self.qty,
            "TrsfId": self.trsf_id,
        }


def _net_for_product(deltas: Dict[str, Decimal]) -> List[Tuple[str, str, Decimal]]:
    """Greedy netting for a single product. Returns list of (acc_from, acc_to, qty)."""
    positives = [(acc, amt) for acc, amt in deltas.items() if amt > 0]
    negatives = [(acc, -amt) for acc, amt in deltas.items() if amt < 0]

    if not positives or not negatives:
        return []

    # sort descending to promote large matches and reduce number of transfers
    positives.sort(key=lambda x: x[1], reverse=True)
    negatives.sort(key=lambda x: x[1], reverse=True)

    pos = deque(positives)
    neg = deque(negatives)
    result = []

    while pos and neg:
        acc_to, need = pos[0]
        acc_from, avail = neg[0]
        flow = need if need <= avail else avail
        result.append((acc_from, acc_to, flow))
        if need == flow:
            pos.popleft()
        else:
            pos[0] = (acc_to, need - flow)
        if avail == flow:
            neg.popleft()
        else:
            neg[0] = (acc_from, avail - flow)
    return result


def build_transfers(account_deltas: Dict[str, Dict[str, Decimal]]) -> List[Transfer]:
    """Given account deltas per product, build Transfer objects minimal in count."""
    out: List[Transfer] = []
    for product, deltas in account_deltas.items():
        total = sum(deltas.values(), Decimal("0"))
        if total != 0:
            raise ValueError(f"Product {product} net not zero: {total}")
        for acc_from, acc_to, qty in _net_for_product(deltas):
            out.append(Transfer(product, acc_from, acc_to, qty))
    return out