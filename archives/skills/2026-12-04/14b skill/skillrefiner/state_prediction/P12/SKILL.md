## Transition rules

For each clicked cell, determine its pre-click value (0/1) and glyph, then apply these rules:

- **g1**: When clicked, if the cell is 0, flip the cell itself and any right/below neighbors that are 1 (clip at board boundaries). If the cell is 1, flip only the cell itself.
- **g2**: When clicked, if the cell is 0, flip the cell itself, the cell above (if row > 1), and the cell to the left (if column > 1). If the cell is 1, flip the cell itself and the cell to the left (if column > 1).
- **g3**: When clicked, always flip only the cell itself, regardless of its value.

All flips are applied simultaneously using the pre-click state. Neighboring cells outside the board are ignored. These rules are validated against multiple examples per glyph/state combination.