---
name: p08-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Core Rule
Clicking any cell toggles its value (0↔1) regardless of glyph. All changes occur simultaneously using the original board state.

### Glyph-Specific Neighbor Effects
When a cell is clicked with value **0**, the following additional effects apply based on the glyph:

1. **g1**: Flip the **down** neighbor (if it exists). Example: H09 step 1 (B:0→1, E:0→1).
2. **g2**: Flip the **right** neighbor (if it exists). Example: H09 step 5 (G:0→1, H:0→1).
3. **g3**: Flip the **right** neighbor (if it exists). Example: H02 step 7 (A:0→1, B:1→0).

### Boundary Handling
Neighbor flips are clipped at board boundaries. For example, clicking **C** (column 3) has no right neighbor, so g2 on 0 toggles only itself (H09 step 6).

### Exceptions
- Clicking **1** on any glyph triggers **only self-toggle** (no neighbor effects). Example: H11 (A:1→0, F:1→0, I:1→0).
- Conflicting observations (e.g., H10: g1 on 0 flips right neighbor instead of down) are unresolved and require further validation.

### Supported Observations
- **H08, H15, H16, H20**: All glyphs toggle self only when clicked (positive).
- **H09, H02, H14**: Glyph-specific neighbor flips on 0-state (positive).
- **H13**: Inconsistent no-effects (negative) suggest possible exceptions but do not override core rules.
