---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

- **K1 (B)**: 
  - *Both-left (1-3)*: Move to positions 1 and 2 (prioritize closer to position 1).
  - *Both-right (4-6)*: Move to positions 5 and 6.
  - *Split*: Place one in position 2 (left half) and one in position 5 (right half). Example: B20 (pos1) ↔ B6 (pos5).

- **K2 (R)**: 
  - *Both-left*: Move to positions 3 and 6.
  - *Both-right*: Move leftmost card to front (position 2), right card to position 5.
  - *Split*: Place one in position 3 (left half) and one in position 5 (right half). Example: R30 (pos4) → pos2.

- **K3 (G)**: 
  - *Both-left*: Move to positions 2 and 6.
  - *Both-right*: Move to positions 1 and 2 (front priority).
  - *Split*: Place one in position 3 (left half) and one in position 6 (right half).

### Position Verification
Before applying any key action, confirm the target color's card positions using these steps:
1. Check if both cards are in positions 1-3 (BOTH_LEFT)
2. Check if both are in 4-6 (BOTH_RIGHT)
3. Check if split (one in each half)

### Movement Tracking
After each action, document:
- Pre-action color positions
- Post-action color positions
- Any observed rearrangement patterns

**Critical Check**: Always verify the key's color using the inspection_colors map (K1: B, K2: R, K3: G) before applying transformations. For SPLIT cases, swap both cards regardless of position.
