---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Pre-Action Verification
1. Confirm color positions: Verify both cards of the key's color are in BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half).
2. Track card movement: Document positional changes (e.g., B33 → pos4, B61 remains) to detect misalignments.
3. Apply strict rules: Use consistent rearrangement patterns for identical key-color cases.

### Key-Specific Rules
- **K1 (R)**: 
  - BOTH_LEFT: Prioritize placing cards in goal positions (e.g., R51 → pos1, R56 → pos6) without disrupting order.
  - SPLIT: Swap left R (pos1-3) with pos1, right R (pos4-6) with pos4.
- **K2 (G)**: 
  - BOTH_LEFT: Move to positions 4-6 (e.g., G40 → pos3, G35 → pos4).
  - SPLIT: Move cards to pos3 and pos5 (e.g., G53 ↔ pos4 → pos3, G62 ↔ pos6 → pos5).
- **K3 (B)**: 
  - BOTH_LEFT: Swap within pos1-3 (e.g., B68 → pos3, B61 → pos2).
  - SPLIT: Move left card to pos4-6 (e.g., B68 → pos4, B61 remains).

### Split Handling
- **K1/R**: Prioritize left-half consolidation (pos1-3). Verify both cards are in left half before proceeding.
- **K2/G**: Swap to minimize distance from target (e.g., G53 ↔ pos4 → pos3).
- **K3/B**: Systematically reorder split cards while maintaining relative order.

### Iterative Workflow
1. Apply keys in fixed sequence: K2 → K1 → K3 → K1 → K3 → K1.
2. Prioritize split cases blocking target cards.
3. Use repetition for incremental adjustments (e.g., K3/B swaps with pos5).

### Validation
- Always verify color positions before swaps.
- Detect no-op actions (e.g., K3/B split with no movement) and skip.
- Ensure target cards converge toward goal state without disrupting other elements.
