name: p09-next-state
description: Predict the complete state after one action.

## Transition rules

Apply glyph-specific rules based on pre-click state (0/1) and positional adjacency. For g1: 0-state toggles self+right; 1-state toggles self+down+down-right. For g2: 0-state toggles self+left+up; 1-state toggles self. For g3: 0-state toggles self+down+right; 1-state toggles self. Always clip at boundaries and apply changes simultaneously using original state. Note: State-dependent neighbor effects require explicit value checks before applying transitions.