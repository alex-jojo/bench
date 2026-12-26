

## Glyph Transition Rules

### g1 (buttons D, G, I)
- **clicked_update**: flip (0→1, 1→0)
- **stencil**: right (affects cell and right neighbor)
- **neighbor_table_00_01_10_11**: [1, 1, 0, 0] (clicked=0, neighbor=0→1; clicked=0, neighbor=1→1; clicked=1, neighbor=0→0; clicked=1, neighbor=1→0)

### g2 (buttons B, F, H)
- **clicked_update**: flip (0→1, 1→0)
- **stencil**: right (affects cell and right neighbor)
- **neighbor_table_00_01_10_11**: [1, 1, 0, 0] (clicked=0, neighbor=0→1; clicked=0, neighbor=1→1; clicked=1, neighbor=0→0; clicked=1, neighbor=1→0)

### g3 (buttons A, C, E)
- **clicked_update**: flip (0→1, 1→0)
- **stencil**: down (affects cell and down neighbor)
- **neighbor_table_00_01_10_11**: [1, 1, 0, 0] (clicked=0, neighbor=0→1; clicked=0, neighbor=1→1; clicked=1, neighbor=0→0; clicked=1, neighbor=1→0)

### Exceptions
- Clicking a 0 cell may trigger changes (e.g., g3 clicked=0 flips self and down neighbor).
