

```markdown
# Skill: Rearranging Cards Based on Color and Position

## Supported Rules
1. **Key Press Effect**: Pressing a key swaps the two cards of its associated color. The effect depends on their positions:
   - **BOTH_LEFT (positions 1-3)**: Swap the two cards to the left (e.g., move the left card to position 1 and the right card to position 2).
   - **BOTH_RIGHT (positions 4-6)**: Swap the two cards to the right (e.g., move the left card to position 5 and the right card to position 6).
   - **SPLIT (one in each half)**: Move the left card to the right half and the right card to the left half.

2. **Applicability**: This rule applies when the key is pressed, and the two cards of its color are in the same case (BOTH_LEFT, BOTH_RIGHT, SPLIT). The same key and case always use the same rearrangement rule.

## Unresolved Cases
- **Split Case Ambiguity**: The exact movement direction for split cases (e.g., left-to-right vs. right-to-left) may vary based on specific trajectories, but the general pattern of swapping across halves is consistent.

## Examples
- **Trajectory H01**: Pressing K3 (Blue) when both Blues are in positions 2-3 (BOTH_LEFT) moves them to positions 1 and 3.
- **Trajectory H02**: Pressing K2 (Green) when both Greens are in positions 4-6 (BOTH_RIGHT) swaps them to positions 1 and 5.
- **Trajectory H04**: Pressing K1 (Red) when split (positions 1 and 4) moves the right Red to position 3 and the left Red remains.

## Notes
- Always check the positions of the color cards before pressing to determine the case.
- The same key and case consistently use the same rearrangement rule across trajectories.
```