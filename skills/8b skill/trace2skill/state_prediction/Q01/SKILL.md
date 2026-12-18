---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Position & Case Validation
1. **Confirm inspected color positions** (K1=R, K2=B, K3=G): BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half). 2. **Prioritize key-specific actions**:
   - **K1 (R) SPLIT**: Move left card (1-3) to front.
   - **K2 (B) SPLIT**: Swap split cards directly.
   - **K3 (G) SPLIT**: Move right card (4-6) to end.

### Case Handling Rules
- **BOTH_LEFT**: Swap reversed pair (e.g., R9-R35 in positions 1-3).
- **BOTH_RIGHT**: Always swap cards (e.g., G72-G61 in 4-6). Do not move.
- **SPLIT**: Follow key-specific movement (see above).

### Action Selection
- **BOTH_RIGHT**: Use SWAP; **SPLIT**: Use MOVE (key-specific). Example: K3/G requires moving G42 to end.
- **Verification**: Cross-check post-action positions against target state. Avoid redundant moves that leave queue unchanged.
- **Color Sequence**: Apply K1 (R) → K2 (B) → K3 (G) order for systematic progress.
