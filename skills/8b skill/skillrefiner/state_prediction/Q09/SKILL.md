q09-next-state

## Transition rules

When pressing a key:
1. If both cards are in the same half (BOTH_LEFT/BOTH_RIGHT):
   - Move the right card to the opposite half (BOTH_LEFT → move right card to right half; BOTH_RIGHT → move right card to left half)
2. If split (one card in each half):
   - Swap positions only if the left card is in the first three positions and the right card is in positions 4-6
3. Avoid pressing keys when both cards are in the left half (positions 1-3)

Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.