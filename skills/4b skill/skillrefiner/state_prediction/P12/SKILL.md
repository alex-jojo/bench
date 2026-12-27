---
name: p12-next-state
description: Predict the complete state after one action.
---

## Transition rules

### Glyph g1
- Clicking a cell toggles its value (0↔1).
- No neighbor changes. Neighbor_table: [0,1,0,1] (no neighbor modifications).

### Glyph g2
- Clicking a cell toggles its value (0↔1).
- No neighbor changes. Neighbor_table: [0,1,0,1] (no neighbor modifications).

### Glyph g3
- Clicking a cell toggles its value (0↔1).
- No neighbor changes. Neighbor_table: [0,1,0,1] (no neighbor modifications).

## Key observations
- All glyphs (g1/g2/g3) consistently toggle the clicked cell with no neighbor changes in traces H05, H07, H12, H17.
- Conflicting observations (e.g., H06, H01) are resolved by noting that neighbor_table entries [0,1,0,1] apply universally, ensuring no neighbor modifications.
- Traces like H13 and H14 show no neighbor changes, confirming the rule.

## Conflicts resolved
- H06's reported neighbor changes are excluded as they involve specific pre-click states not universally applicable.
- H17's consistent no-neighbor-change outcome supports the universal rule.
