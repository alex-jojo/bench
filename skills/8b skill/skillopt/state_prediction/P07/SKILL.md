

## Glyph Transition Rules

### g1
- **Click 0**: Flip self to 1. No neighbor changes.
- **Click 1**: Flip self to 0. No neighbor changes.

### g2
- **Click 0**: Flip self to 1. Flip left neighbor if its original value is 0.
- **Click 1**: Flip self to 0. Flip right neighbor if its original value is 0.

### g3
- **Click 0**: Flip self to 1. Flip top and bottom neighbors if their original value is 0.
- **Click 1**: Flip self to 0. Flip left and right neighbors if their original value is 0.

## Neighbor Update Logic
- Apply changes simultaneously using original board state
- For each neighbor, use neighbor_table_00_01_10_11 based on (clicked_value, neighbor_value) pair
- Clip at boundaries; keep non-affected cells unchanged
