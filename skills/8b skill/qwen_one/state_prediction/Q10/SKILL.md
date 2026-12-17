

```markdown
# Skill: Rearrangement Rules for K1, K2, K3 Based on Color Positioning

## Supported Rules
- **K1 (Green)**:
  - **BOTH_LEFT**: Move both to the right half, swapping positions to the right.
  - **BOTH_RIGHT**: Move both to the left half, swapping positions to the left.
  - **SPLIT**: Move the right green card to the left half, maintaining the left green card's position.

- **K2 (Blue)**:
  - **BOTH_LEFT**: Move both to the right half, swapping positions to the right.
  - **BOTH_RIGHT**: Move both to the left half, swapping positions to the left.
  - **SPLIT**: Move the right blue card to the left half, maintaining the left blue card's position.

- **K3 (Red)**:
  - **BOTH_LEFT**: Move both to the right half, swapping positions to the right.
  - **BOTH_RIGHT**: Move both to the left half, swapping positions to the left.
  - **SPLIT**: Move the right red card to the left half, maintaining the left red card's position.

## Applicability
- **BOTH_LEFT/RIGHT**: When both cards of the color are in the same half (positions 1-3 or 4-6), the key swaps them to the opposite half.
- **SPLIT**: When one card is in the left half and the other in the right, the key moves the right card to the left half, preserving the left card's position.

## Unresolved Cases
- **Ambiguity in Positioning**: Some trajectories show inconsistent movements (e.g., H03, H05), but the majority of cases align with the above rules. Further evidence may refine the exact swapping logic.

## Example Trajectories
- **H01**: K2 (Blue) → BOTH_RIGHT → Moved to LEFT_HALF.
- **H08**: K3 (Red) → BOTH_RIGHT → Moved to LEFT_HALF.
- **H03**: K2 (Blue) → BOTH_LEFT → Moved to RIGHT_HALF.
- **H05**: K2 (Blue) → SPLIT → Right card moved to LEFT_HALF.

This skill generalizes observed patterns, prioritizing consistent movement across majority cases while acknowledging potential variations in edge scenarios.
```