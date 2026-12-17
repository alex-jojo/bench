

## Glyph Transition Rules

### g1
- **If value is 0**: Flip self to 1. Toggle right neighbor (B→C, E→F, H→I) using neighbor_table_00_01_10_11 with (clicked, neighbor) = 00/01 values
- **If value is 1**: Flip self to 0. Toggle left neighbor (A→B, D→E, G→H) using neighbor_table_00_01_10_11 with (clicked, neighbor) = 10/11 values

### g2
- **If value is 0**: Flip self to 1. Toggle cell below (C→D, F→G, I→none) using neighbor_table_00_01_10_11 with (clicked, neighbor) = 00/01 values
- **If value is 1**: Flip self to 0. Set all neighbors to 1 using neighbor_table_00_01_10_11 with (clicked, neighbor) = 10/11 values

### g3
- **If value is 0**: Flip self to 1. Toggle right neighbor (B→C, E→F, H→I) using neighbor_table_00_01_10_11 with (clicked, neighbor) = 00/01 values
- **If value is 1**: Flip self to 0. Toggle left neighbor (A→B, D→E, G→H) using neighbor_table_00_01_10_11 with (clicked, neighbor) = 10/11 values

## Neighbor Update Logic
For each neighbor, use neighbor_table_00_01_10_11 with (clicked, neighbor) = 00, 01, 10, 11. The entry is the neighbor's final value. Apply all changes simultaneously using the original board state.

## Neighbor Table (00/01/10/11)
- (0,0) → 1, (0,1) → 1, (1,0) → 1, (1,1) → 0
