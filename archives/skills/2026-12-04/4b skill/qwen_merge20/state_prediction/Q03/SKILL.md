

# Card Rearrangement via Position-Based Swaps

## Application Procedure

1. **Identify the Key and Color**: When pressing a key (K1, K2, or K3), determine the color associated with the key (G for K1, R for K2, B for K3).

2. **Locate the Two Cards**: Find the two cards of the key's color in the queue. Note their positions to determine the case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

3. **Apply the Rearrangement Rule**:
   - **BOTH_LEFT**: Both cards are in positions 1–3. Move both cards to the right half (positions 4–6).
   - **BOTH_RIGHT**: Both cards are in positions 4–6. Move both cards to the left half (positions 1–3).
   - **SPLIT**: One card is in the left half (positions 1–3), and the other is in the right half (positions 4–6). Move the left card to the front (position 1) and the right card to the back (position 6).

4. **Check for Goal Completion**: After the rearrangement, check if the queue matches the goal state. If it does, reward 1. If the budget is exhausted without reaching the goal, reward 0.

---

## Conditional Rules

- **BOTH_LEFT**: Move both cards to the right half. This may involve swapping with other cards in the right half.
- **BOTH_RIGHT**: Move both cards to the left half. This may involve swapping with other cards in the left half.
- **SPLIT**: Move the left card to the front (position 1) and the right card to the back (position 6). This may involve swapping with other cards in the front and back.

---

## Unresolved Cases

- **BOTH_LEFT/BOTH_RIGHT**: The exact mechanism for moving cards to the opposite half (e.g., swapping with other cards) is not fully determined by the trajectory. Some sources suggest that cards may be swapped with other cards in the same half, while others indicate that the two cards are moved as a group.
- **SPLIT**: The trajectory shows inconsistent patterns for SPLIT cases. For example, in some steps, only one card is moved to the front, while others show both cards being rearranged.
- **Goal State**: The goal queue may not always be achievable within the budget, even if the rearrangement rules are correct. This is evidenced by trajectories where the goal is not reached despite following the rules.

---

## Evidence

- **Trajectories H01, H07, H12, H18, H19, H20** support the position-based rearrangement rules.
- **Terminal Reward**: Confirming that reaching the goal queue is possible if the correct sequence of key presses is used.
- **Budget Constraint**: The goal may not be achievable within the allowed number of actions, even if the rules are followed.

---

## Note

- The skill is based on observed patterns and may require further validation for edge cases.
- The budget constraint may limit the ability to reach the goal, even if the rearrangement rules are correct.