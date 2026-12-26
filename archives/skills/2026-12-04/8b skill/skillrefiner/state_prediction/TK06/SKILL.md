tk06-next-state

## Transition rules

When opening a valve, compare its two connected tanks (V1: A-B, V2: B-C, V3: C-D). For each valve:
- **HIGH** (left > right): decrease left tank by 1, increase right tank by 1
- **EQUAL** (left = right): decrease right tank by 1
- **LOW** (left < right): increase left tank by 1, decrease right tank by 1

All changes are applied simultaneously. If any tank's level drops below zero, set to zero. Valve effects only modify directly connected tanks (V1:A/B, V2:B/C, V3:C/D) - no cross-connections allowed.