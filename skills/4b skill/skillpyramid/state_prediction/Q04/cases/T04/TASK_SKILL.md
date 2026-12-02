# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with the BOTH_RIGHT case, using color-position rules and key-color rearrangement patterns.

## Possible Strategies
1. **Identify B Cards**: Locate both B cards in the current queue.
2. **Confirm Position**: Verify both B cards are in the RIGHT half (positions 4–6).
3. **Apply BOTH_RIGHT Rule**: Swap the B cards with the first and last positions of the queue.
4. **Predict Result**: Output the rearranged queue after the key press.

## Retrieved Lessons
- **Key-Color Queue Rearrangement**: For BOTH_RIGHT, swap the two B cards with the first and last positions of the queue.
- **State-Prediction-Q04-H07**: Both cards in the right half are swapped with first and last positions.
- **State-Prediction-Q04-H02**: K3 (B) split case moves the right B card to after the left B card, but BOTH_RIGHT requires a different rule.

## Execution Checklist
1. **Locate B Cards**: Check current queue for B cards. Current queue: [G60, R40, R1, G16, B86, B57]. B cards are at positions 5 and 6 (RIGHT half).
2. **Confirm Case**: Both B cards are in positions 4–6 → apply BOTH_RIGHT rule.
3. **Apply Rule**: Swap B cards with first and last positions:
   - First B (position 5) → position 1.
   - Last B (position 6) → position 6 (unchanged, as it is already the last position).
4. **Predict Queue**: After swapping, the queue becomes [B86, R40, R1, G16, G60, B57].

## Cautions
- Assumes consistent case rule application. If B cards are not in the RIGHT half, the rule may not apply.
- A press that leaves the queue unchanged still costs one action. This skill accounts for that by validating the rule application.
- The final queue must match the target state for reward. If not, further actions may be required.