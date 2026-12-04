## Transition rules

When a cell is clicked, apply the following glyph-specific rules, checking the clicked cell's pre-click value (0/1) and clipping neighbor flips at board boundaries:

- **g1**: Toggle self unconditionally (0↔1)
- **g2**: If cell is 0, toggle self and right neighbor (if exists); if cell is 1, toggle self only
- **g3**: Toggle self and left neighbor (if exists) unconditionally, regardless of cell value

For unobserved glyph-state combinations (e.g., g1 on 1, g3 on 0), assume no effect unless explicitly described in the rules above.