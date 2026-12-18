

## Glyph Transition Rules

- **g1**:
  - Clicked 0: Flip self, left (A), and down (E)
  - Clicked 1: Flip self and down-right (E)

- **g2**:
  - Clicked 0: Flip self, left (B), and down (D)
  - Clicked 1: Flip self, right (C), and up (A)

- **g3**:
  - Clicked 0: Flip self, up (A), and down (D)
  - Clicked 1: Flip self, left (F), and right (H)

## Neighbor Table Lookup
For each neighbor, use original clicked value (0/1) and neighbor value (0/1) to determine final value from neighbor_table_00_01_10_11 in this order:
- **g1**: 1110 (clicked 0) / 0001 (clicked 1)
- **g2**: 1110 (clicked 0) / 0001 (clicked 1)
- **g3**: 1110 (clicked 0) / 0001 (clicked 1)

## Rule: Click Toggle
When a button is clicked, its value is flipped (0→1 or 1→0). This applies to all glyphs, including g1, g2, and g3.

## Rule: Click Application
All changes apply simultaneously using the original board state before the click. Neighbors are updated based on their original values and the clicked cell's original value.
