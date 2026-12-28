

When a cell is clicked:
- Flip its value (0→1 or 1→0)
- For each neighbor in the stencil:
  - Use original clicked value and neighbor value
  - Apply neighbor_table[glyph][clicked][neighbor] to determine new value

Stencils define affected neighbors:
- Self: no neighbors
- down_right: lower and right neighbors
- up_left: upper and left neighbors
- all: all adjacent cells

For glyph 'g2':
- Clicked value flips 0→1 or 1→0 with no neighbors affected

Clicks are applied simultaneously using original board state. No chained clicks are triggered.
