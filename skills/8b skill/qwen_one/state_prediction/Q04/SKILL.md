

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (Red)**: 
  - **BOTH_LEFT**: Swap the two red cards.
  - **BOTH_RIGHT**: Swap the two red cards.
  - **SPLIT**: Move the left red card to the right half, and the right red card to the left half (effectively swapping positions).
  
- **K2 (Green)**: 
  - **BOTH_LEFT**: Swap the two green cards.
  - **BOTH_RIGHT**: Swap the two green cards.
  - **SPLIT**: Move the left green card to the right half, and the right green card to the left half (effectively swapping positions).
  
- **K3 (Blue)**: 
  - **BOTH_LEFT**: Swap the two blue cards.
  - **BOTH_RIGHT**: Swap the two blue cards.
  - **SPLIT**: Move the left blue card to the right half, and the right blue card to the left half (effectively swapping positions).

## Applicability
- **BOTH_LEFT/RIGHT**: When both cards of the color are in the same half (positions 1-3 or 4-6), the key swaps their positions.
- **SPLIT**: When one card is in the left half and the other in the right, the key swaps their positions by moving the left card to the right and the right card to the left.

## Unresolved Cases
- **Ambiguity in SPLIT Scenarios**: Some trajectories (e.g., H03, H04) show inconsistent behavior when cards are split, suggesting potential variations in rules or additional factors affecting rearrangement. Further analysis with more examples is needed to confirm the exact behavior.
- **Unchanged Queues**: In some steps (e.g., H03, H07), pressing a key resulted in no visible change, which may indicate either a rule exception or a misinterpretation of the card positions.

## Evidence
- **Trajectory H01**: K3 (Blue) swaps both left cards and later splits them.
- **Trajectory H02**: K2 (Green) swaps both right cards.
- **Trajectory H04**: K1 (Red) swaps split cards.
```