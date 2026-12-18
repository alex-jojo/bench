---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Position & Key Mapping
1. For the key's inspected color (K1: B, K2: R, K3: G), verify if both cards are in BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half). Apply consistent rules for matching key-color cases.

### Rearrangement Rules
- **BOTH_LEFT**: Move cards to positions 4-5 (K1: B leaves queue unchanged; K3: G moves to right half)
- **BOTH_RIGHT**: Move cards to positions 1-2 (K2: R swaps to left half)
- **SPLIT**: Swap cards across halves (e.g., K2: R in positions 3/4 → 4/3; K3: G in positions 1/5 → 5/1)

### Prioritized Workflow
1. Address colors in order: K2 (R) > K3 (G) > K1 (B) to resolve conflicts
2. For SPLIT cases: Use iterative presses to gradually adjust positions (e.g., K3: G requires 3 steps)
3. Lock end positions: Move right-half cards to queue end (BOTH_LEFT) to stabilize final adjustments

### Critical Checks
- Verify inspected color positions match case definitions before applying rules
- Ensure actions alter the queue; skip presses if before/after states are identical
- Cross-check intermediate states against target configuration after each action
