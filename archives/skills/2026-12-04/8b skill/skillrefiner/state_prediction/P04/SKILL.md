name: p04-next-state
description: Predict the complete state after one action.

## Transition rules

Apply glyph-specific state-dependent toggling patterns:
- g1: Toggle itself always
- g2: Toggle itself and right neighbor if 1, only itself if 0
- g3: Toggle itself and left neighbor if 0, only itself if 1

Boundary clipping: Leftmost cells affect only right neighbor, rightmost cells affect only left neighbor. All changes apply simultaneously using the original board state.

Guardrails:
1. Do not apply transition rules to g3 when no observations exist for its behavior
2. Check both glyph type and pre-click state before applying any transition rule
3. Prioritize self-toggling over neighbor interactions when glyph-specific rules are ambiguous

