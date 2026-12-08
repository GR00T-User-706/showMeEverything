import re
from .. import config

_OPS=re.compile(r'\s+(AND\s+NOT|AND|OR)\s+',re.IGNORECASE)

def _match_clause(value,clause):
    if config.REGEX: return re.search(clause,value,re.IGNORECASE) is not None
    return clause.casefold() in value.casefold()

def matches(value,pattern):
    if not pattern: return True
    parts=_OPS.split(pattern)
    if len(parts)==1: return _match_clause(value,pattern)
    # AND / AND NOT bind tighter than OR; evaluation is left to right.
    or_acc=False
    chain=_match_clause(value,parts[0])
    i=1
    while i<len(parts):
        op=parts[i].upper()
        m=_match_clause(value,parts[i+1])
        i+=2
        if op=='AND NOT': m=not m
        if op.startswith('AND'): chain=chain and m
        else:
            or_acc=or_acc or chain
            chain=m
    return or_acc or chain

def filter_results(items,pattern):
    for item in items:
        if matches(item,pattern): yield item
