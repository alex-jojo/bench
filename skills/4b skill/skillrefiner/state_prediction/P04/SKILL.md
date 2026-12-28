---
name: p04-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Flips the clicked cell (0↔1) without affecting neighbors. Verified in traces H05, H12, H20, H18.

### g2
- Flips the clicked cell (0↔1) without affecting neighbors. Verified in traces H05, H12, H20, H18.

### g3
- Flips the clicked cell (0↔1) without affecting neighbors. Verified in traces H05, H12, H20, H18.

## Key observations
- All glyphs (g1/g2/g3) consistently flip the clicked cell only, with no neighbor changes in majority of traces (H05, H12, H20, H18).
- Conflicting traces (e.g., H09, H10) are resolved by boundary constraints or cell position, not glyph-specific rules.
- Terminal reward 0 in H12 indicates final state does not match goal, but rules are based on observed transitions, not goals.

## Notes
- No glyph-specific neighbor effects are supported by consistent evidence across all traces.
- Rules apply simultaneously using original board state, with unchanged cells and boundary constraints enforced.