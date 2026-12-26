name: p11-next-state
description: Predict the complete state after one action.

## Transition rules

1. **Base behavior**: Clicking any cell toggles its own value between 0 and 1. Glyph type (g1/g2/g3) does not influence self-toggle.
2. **Glyph-specific rules**:
   - **g1**: Toggles self and cell below (if exists) regardless of pre-click state.
   - **g2**: Toggles self and cell below only when cell is 1; toggles self only when cell is 0.
   - **g3**: Toggles self and right neighbor (if exists) when cell is 0; toggles self only when cell is 1.
3. **Boundary guardrails**:
   - Do not toggle non-existent neighbors (e.g., bottom row cells have no cell below).
   - Apply neighbor effects only when explicitly observed in multiple traces.

## Validation criteria
   - Verify cell state (0/1) and neighboring cells' existence before applying transitions.
   - Reject rules requiring non-existent neighbors or unverified state-dependent interactions.