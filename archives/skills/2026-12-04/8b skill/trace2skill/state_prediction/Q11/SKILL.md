---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key Transition Rules
- **BOTH_LEFT (e.g., K1/R):** Move both cards to right half (positions 4-6) by swapping their order within the left half
- **BOTH_RIGHT (e.g., K3/B):** Move both cards to left half (positions 1-3) by swapping their order within the right half
- **SPLIT (e.g., K2/G):** Swap left card (positions 1-3) with right card (positions 4-6). For B cards: move left B to position 2 and leave right B in its original right-half position

### Case Handling
- **BOTH_LEFT**: Move both cards to right half (positions 4-6) while maintaining relative order
- **BOTH_RIGHT**: Move both cards to left half (positions 1-3) while maintaining relative order
- **SPLIT**: Move left card to position 1 and right card to position 4. Example: R97 (pos 2) and R33 (pos 5) should both be shifted to positions 4-6

### Core Strategies
- **Half-Alignment Priority**: Resolve BOTH_RIGHT colors (e.g., K3/B) first by moving right cards to left half. Use key repetition for SPLIT cases to gradually align
- **Split Resolution**: For SPLIT configurations, press the key to move right-half cards left (e.g., K1/R) or directly swap split cards into target halves (e.g., K2/G). Use iterative presses to cycle cards through positions
- **Color Order Execution**: Follow inspection priority: red (K1) → green (K2) → blue (K3). Consolidate split colors into left halves first, then reposition BOTH_LEFT cards within halves using corresponding keys

### Verification
1. Always verify both cards' positions before applying actions
2. After each action, cross-verify the queue against the goal state
3. Confirm the target card's position post-action and ensure the queue matches the required state
