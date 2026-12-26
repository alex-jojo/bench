## Transition rules

For each clicked cell, apply glyph-specific rules based on its pre-click value (0/1) and position:

- **g1**: Always toggles only itself (0↔1), no neighbor effects.
- **g2**: If clicked cell was 1 before the click, toggle itself and right neighbor (if exists). If clicked cell was 0, only toggle itself.
- **g3**: If clicked cell was 0 before the click, toggle itself and left neighbor (if exists). If clicked cell was 1, only toggle itself.

**Boundary guardrails**: Neighbor toggles are ignored if the neighbor is outside the grid. All changes occur simultaneously using the original pre-click state.