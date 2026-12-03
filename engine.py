"""Deterministic financial rules; amounts are integer USD cents."""
from dataclasses import dataclass
from datetime import date
from collections import defaultdict

@dataclass(frozen=True)
class Obligation:
    id: str
    vendor: str
    site: str
    cents: int
    due: str
    milestone: str
    clause: str
    def __post_init__(self):
        if type(self.cents) is not int or self.cents <= 0: raise ValueError('Positive integer cents required')
        date.fromisoformat(self.due)
        if not all([self.id,self.vendor,self.site,self.milestone,self.clause]): raise ValueError('Missing evidence or identifier')

def forecast(items):
    totals=defaultdict(int)
    seen=set()
    for item in items:
        if item.id in seen: raise ValueError('Duplicate obligation')
        seen.add(item.id)
        totals[item.due[:7]]+=item.cents
    return dict(sorted(totals.items()))

def can_release(item, verified, approved, budget_remaining):
    return item.milestone in verified and item.id in approved and item.cents <= budget_remaining

SAMPLE=[Obligation('PO-101','Atlas Electrical','Austin',1200000000,'2027-01-15','Power inspection','§4.1: USD 12,000,000 due 2027-01-15 after Power inspection.'),Obligation('PO-102','Mesa Cooling','Austin',800000000,'2027-02-15','Cooling acceptance','§3.2: USD 8,000,000 due 2027-02-15 after Cooling acceptance.'),Obligation('PO-103','Nova Compute','Dallas',2400000000,'2027-03-15','Equipment acceptance','§5.1: USD 24,000,000 due 2027-03-15 after Equipment acceptance.')]
