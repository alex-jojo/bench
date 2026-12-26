name: p05-next-state
description: Predict the complete state after one action.

## Transition rules

Apply glyph-specific transitions based on pre-click cell value (0/1) and position, with simultaneous updates using original state. For each glyph:
- g1(0): toggle self + down/right
- g1(1): toggle self + up/left
- g2(0): toggle self
- g2(1): toggle self + up/down
- g3(0): toggle self + left
- g3(1): toggle self + right

Handle boundary clipping: cells at edges only affect valid adjacent cells. All changes occur simultaneously using pre-action state.