

## Glyph Transition Rules

### g1:
- Click 0: Flip self (0→1)
- Click 1: Flip self (1→0)

### g2:
- Click 0: Flip self (0→1)
- Click 1: Flip self (1→0)

### g3:
- Click 0: Flip self (0→1)
- Click 1: Flip self (1→0)

## Neighbor Table Lookup
For each neighbor, use (clicked, neighbor) pair to determine final value:
- 00 → 0
- 01 → 1
- 10 → 0
- 11 → 1
Apply changes simultaneously using original board state.

## Neighbor Table Details
- **g1**:
  - Click 0: `neighbor_table_00=0`, `neighbor_table_01=1`, `neighbor_table_10=0`, `neighbor_table_11=1`
  - Click 1: `neighbor_table_00=1`, `neighbor_table_01=0`, `neighbor_table_10=1`, `neighbor_table_11=0`

- **g2**:
  - Click 0: `neighbor_table_00=0`, `neighbor_table_01=1`, `neighbor_table_10=1`, `neighbor_table_11=0`
  - Click 1: `neighbor_table_00=1`, `neighbor_table_01=0`, `neighbor_table_10=0`, `neighbor_table_11=1`

- **g3**:
  - Click 0: `neighbor_table_00=0`, `neighbor_table_01=0`, `neighbor_table_10=0`, `neighbor_table_11=0`
  - Click 1: `neighbor_table_00=1`, `neighbor_table_01=1`, `neighbor_table_10=1`, `neighbor_table_11=1`
