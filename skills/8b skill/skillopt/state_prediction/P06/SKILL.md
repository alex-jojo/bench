

## Glyph Transition Rules

- **g1**:
  - Clicked cell flips (0→1 or 1→0)
  - Adjacent cells (up/down/left/right) flip if clicked cell was 0
  - Diagonals flip if clicked cell was 1
  - neighbor_table_00_01_10_11 = [1, 1, 0, 0]

- **g2**:
  - Clicked cell flips
  - Right and bottom-right cells flip if clicked cell was 0
  - Left and top-left cells flip if clicked cell was 1
  - neighbor_table_00_01_10_11 = [1, 0, 1, 0]

- **g3**:
  - Clicked cell flips
  - Left and bottom-left cells flip if clicked cell was 0
  - Right and top-right cells flip if clicked cell was 1
  - neighbor_table_00_01_10_11 = [1, 1, 0, 0]

## Terminal Reward Condition

- Achieved only when:
  1. Final colors exactly match goal_colors
  2. remaining_clicks reaches 0
  3. No chained clicks or boundary clipping effects alter the state

## Rule: Simultaneous Updates
All cell changes are applied simultaneously using the original board state before the click. Neighbors are updated based on their original values and the clicked cell's original value.
