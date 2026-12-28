

If a cell is clicked:
- Flip its value (0→1, 1→0)
- For neighbors, apply neighbor_table[clicked_value][neighbor_value] using original values before the click
- Stencils define affected neighbors (e.g., down_right affects lower and right cells)
- Glyph-specific rules determine stencil and neighbor_table entries

Glyph-specific neighbor_table:
- g1: [[0, 1], [0, 0]] (clicked=0: [0,1]; clicked=1: [0,0])
- g2: [[1, 1], [0, 1]] (clicked=0: [1,1]; clicked=1: [0,1])
- g3: [[1, 1], [0, 1]] (clicked=0: [1,1]; clicked=1: [0,1])

For glyph 'g3':
- Stencil: down (affects lower neighbor)
- neighbor_table: 00→1, 01→1, 10→0, 11→1

For glyph 'g2':
- Stencil: right_down (affects right and lower neighbors)
- neighbor_table: 00→1, 01→1, 10→0, 11→1
