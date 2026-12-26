tk11-next-state

## Transition rules

For each valve action:
1. Compare the two tanks it connects (V1:A-B, V2:B-C, V3:C-D)
2. Apply fixed deltas based on comparison state:
   - LOW (left < right): lower tank +1, higher tank -1
   - EQUAL (left = right): swap values (left +1, right -1)
   - HIGH (left > right): lower tank +1, higher tank -1
3. All changes apply simultaneously to connected tanks only
4. Clamp all levels ≥0 after calculation

Valves only modify directly connected tanks (V1:A/B, V2:B/C, V3:C/D). No cross-connections allowed.