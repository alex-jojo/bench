

## Key-Specific Rearrangement Rules

### K1 (R)
- **BOTH_LEFT**: Swap both R cards in positions 1-3.
- **SPLIT**: Move the right R card to the front (position 1).
- **BOTH_RIGHT**: Move the first R card to the end (position 6).

### K2 (B)
- **BOTH_LEFT**: Move the right B card (positions 2-3) to the end (position 6).
- **SPLIT**: Swap the two B cards in their current positions.
- **BOTH_RIGHT**: Swap both B cards in positions 4-6.

### K3 (G)
- **BOTH_LEFT**: Move the left G card to the end (position 6).
- **SPLIT**: Move the right G card (positions 4-6) to the end (position 6).
- **BOTH_RIGHT**: Swap both G cards in positions 4-6.

### State Transition Constraints
- A move operation must explicitly alter the queue; otherwise, it counts as an action but not a valid step toward the goal (e.g., H04 step 7 failed to change the queue).

### Budget and Goal Check
- Exhausting the budget without reaching the target earns 0 reward. Trajectories H03 and H04 used all steps but failed to match the goal, confirming incomplete rule application.
