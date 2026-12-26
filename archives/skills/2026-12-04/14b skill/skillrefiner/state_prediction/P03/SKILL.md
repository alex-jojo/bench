## Transition rules

For any click, first check the clicked cell's value (0/1) and apply glyph-specific rules:
- **g1**: If clicked cell is 1, toggle itself and right neighbor (if present). If 0, toggle itself and below neighbor (if present).
- **g2**: If clicked cell is 1, toggle itself, above neighbor (if present), and left neighbor (if present). If 0, toggle only itself.
- **g3**: If clicked cell is 1, toggle only itself. If 0, toggle itself, below neighbor (if present), and right neighbor (if present).

All changes occur simultaneously using the original board state. Neighboring cell toggles are clipped at board boundaries. Do not assume unobserved state-glyph combinations (e.g., g2 on 0) without explicit validation.