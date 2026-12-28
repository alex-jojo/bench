

If a cell is clicked, its value is flipped (0→1, 1→0).

If the clicked cell has glyph g1, neighbor_table is [0, 1, 0, 1].

For glyph 'g2':
  neighbor_table = {
    (1,1): 0, (1,0): 1, (0,1): 0, (0,0): 0
  }

For glyph 'g3':
  neighbor_table = {
    (1,1): 1, (1,0): 0, (0,1): 1, (0,0): 0
  }
