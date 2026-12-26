## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rules
- Pressing a key swaps the two cards of its color with the two cards of the other color, regardless of their positions, to progress toward the target queue.
- When both cards are in the left half (BOTH_LEFT), move them to the left.
- When both cards are in the right half (BOTH_RIGHT), move them to the right.
- When cards are split (SPLIT), do not trigger any card movement. Only BOTH_LEFT/BOTH_RIGHT cases initiate half-position-based rearrangements.

### Split Case Clarification
- For SPLIT cases: 
  - If the key is red (K2), swap the two cards with the right card moving to the left.
  - If the key is blue (K1), swap the two cards with the right card moving to the right.
  - If the key is green (K3), do not swap cards in split cases.

### Position-Based Movement
- When cards are in BOTH_LEFT for K2 (red), pressing K2 moves them to positions 4-5; when split, swap them; when BOTH_RIGHT, move one to left half.