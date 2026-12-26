## Transition rules

Infer how the requested action changes the pre-action state by explicitly checking the clicked cell's pre-click value (0/1). Apply glyph-specific rules conditioned on this value:

- **g1**: Always toggles the clicked cell (0→1 or 1→0), with no neighbor effects.
- **g2**: If the clicked cell is 0, toggle only the cell. If the cell is 1, toggle the cell and its right neighbor (clip at board boundaries).
- **g3**: If the clicked cell is 0, toggle only the cell. If the cell is 1, toggle the cell and its left neighbor (clip at board boundaries).

All changes occur simultaneously using the original board state. Do not assume uniform rules across states; validate behavior for both 0 and 1 pre-click values.