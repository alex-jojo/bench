

If clicked_cell.glyph == 'g1':
  clicked_cell.value = 1 - clicked_cell.value
  for neighbor in [up, right]:
    if neighbor exists:
      if (clicked_cell.value_before_click == 0 and neighbor.value_before_click == 0):
        neighbor.value = 0
      elif (clicked_cell.value_before_click == 0 and neighbor.value_before_click == 1):
        neighbor.value = 1
      elif (clicked_cell.value_before_click == 1 and neighbor.value_before_click == 0):
        neighbor.value = 1
      else:
        neighbor.value = 1

If clicked_cell.glyph == 'g2':
  clicked_cell.value = 1 - clicked_cell.value
  for neighbor in [down, right]:
    if neighbor exists:
      if (clicked_cell.value_before_click == 0 and neighbor.value_before_click == 0):
        neighbor.value = 0
      elif (clicked_cell.value_before_click == 0 and neighbor.value_before_click == 1):
        neighbor.value = 1
      elif (clicked_cell.value_before_click == 1 and neighbor.value_before_click == 0):
        neighbor.value = 1
      else:
        neighbor.value = 1

If clicked_cell.glyph == 'g3':
  clicked_cell.value = 1 - clicked_cell.value
  no neighbors are affected

If a cell is clicked and its original value is 0, it becomes 1. For each neighbor in the stencil of the glyph, their new value is determined by rules[glyph][clicked_value][neighbor_value].
