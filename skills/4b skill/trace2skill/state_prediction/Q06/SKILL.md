---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Identification
When using a key, **always identify the two cards matching the key's color** (e.g., B for K2). Swap them directly without involving other cards. For example:
- K1 (G): Swap G95 and G88
- K2 (B): Swap B65 and B12
- K3 (R): Swap R81 and R29

### Case Determination
1. Locate both cards of the target color
2. If both in positions 1-3 → BOTH_LEFT
3. If both in 4-6 → BOTH_RIGHT
4. If split → SPLIT

### Case-Specific Actions
- **BOTH_LEFT**: Swap cards in the left half.
- **BOTH_RIGHT**: Leave cards unchanged in the right half.
- **SPLIT**: Swap cards across halves.

### Consistency Rule
The same key and case must use the same rearrangement rule throughout the task. Verify positions before applying any action.

### Color-Specific Rearrangement
- **BOTH_LEFT**: Swap cards if both target color cards are in positions 1-3.
- **BOTH_RIGHT**: Swap cards if both target color cards are in positions 4-6.
- **SPLIT**: Swap cards when one is in each half (positions 1-3 and 4-6).

### Key Sequence
- Press keys in order: K1 (G) → K2 (B) → K3 (R) to systematically address each color's alignment.

### Split-Case Prioritization
- Always resolve SPLIT cases first to balance the queue and avoid unnecessary actions.

### Iterative Alignment
- Use repeated key presses (e.g., K3→K2→K3→K1→K2→K3→K2) to gradually align colors. Each action contributes to systematic progress.

### Final State Check
- If the queue matches the target state after any press (even if no change occurs), reward is granted. Validate the goal state before exhausting budget.

⚠️ **Validation**: Check that after rearrangement, the color's two cards are either both in the same half or swapped if split.
