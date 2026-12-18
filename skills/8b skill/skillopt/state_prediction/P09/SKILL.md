

## Glyph Transition Rules

### g1:
- Clicked=0: Flip cell to 1, no neighbor changes
- Clicked=1: Flip cell to 0, flip right and down neighbors

### g2:
- Clicked=0: Flip cell to 1, flip up and down neighbors
- Clicked=1: Flip cell to 0, flip left and right neighbors

### g3:
- Clicked=0: Flip cell to 1, no neighbor changes
- Clicked=1: Flip cell to 0, no neighbor changes

## Terminal State:
- When remaining_clicks=0: terminal_reward=1 if colors match goal_colors, else 0
