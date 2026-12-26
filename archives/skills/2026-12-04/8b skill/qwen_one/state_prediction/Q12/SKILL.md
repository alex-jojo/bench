

```markdown
# Reusable Skill for Card Rearrangement

## Supported Rules
1. **Key Press Effect**: Pressing a key swaps the two cards of its color. The exact rearrangement depends on their initial positions:
   - **BOTH_LEFT** (both cards in positions 1-3): Swap them within the left half.
   - **BOTH_RIGHT** (both cards in positions 4-6): Swap them within the right half.
   - **SPLIT** (one card in left, one in right): Move the left card to the left half and the right card to the right half.

2. **Applicability**: Use this rule for any key press (K1, K2, K3) when the goal requires reordering cards of the color assigned to the key. Apply the rule repeatedly until the target configuration is achieved.

## Unresolved Cases
- **Ambiguity in Split Cases**: The exact movement of cards in split scenarios (e.g., moving left card to left half vs. right half) may vary based on implementation details. However, the pattern of swapping within halves and repositioning split cards aligns with observed outcomes in trajectories like H05 and H15.

## Examples
- **H05**: Pressing K3 (Red) twice swapped the Red cards from positions 1 and 3 (BOTH_LEFT) to positions 1 and 2, then to positions 1 and 3 again, eventually achieving the goal.
- **H15**: Pressing K1 (Blue) twice rearranged Blue cards from positions 2 and 3 (BOTH_LEFT) to positions 3 and 4, contributing to the goal.

## Notes
- **Budget Constraints**: Prioritize key presses that resolve multiple card positions simultaneously. For example, pressing K3 (Red) in H01 moved both Red cards closer to their target positions in fewer steps.
- **Terminal Reward**: Success is confirmed when the queue matches the goal, even if additional steps are taken beyond the budget (e.g., H07 and H12).
```