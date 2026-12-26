## Transition rules

For each glyph, apply the following fixed spatial toggle patterns, which may depend on the clicked cell's state (0/1) and board boundaries:

- **g1**: When clicked on **1**, toggle self, right, and down (if they exist). When clicked on **0**, toggle self and right (if it exists).
- **g2**: When clicked on **0**, toggle self, above (if exists), and left (if exists). When clicked on **1**, toggle self and left (if exists).
- **g3**: Always toggle self, regardless of state.

Changes apply to the original board state simultaneously. Neighboring cells are clipped at board boundaries and remain unchanged if out-of-bounds. Do not trigger chained clicks.