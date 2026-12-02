# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with case BOTH_RIGHT, using color-position rules and key-specific rearrangement patterns.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm their positions are in the second half (BOTH_RIGHT case).
3. Apply the K2 press rearrangement rule for BOTH_RIGHT case.
4. Simulate the resulting queue state.

## Retrieved Lessons
- **Key-Color Queue Rearrangement**: For BOTH_RIGHT case, swap the two G cards with the first and last positions.
- **Key Press Effects**: Pressing K2 swaps the two G cards, with case determining their positions.
- **Position Rules**: Both G cards in the second half (positions 4–6) trigger the BOTH_RIGHT rule.

## Execution Checklist
1. **Identify G Cards**: Locate the two G cards in the current queue. Current queue: G63 (position 5), G62 (position 6).
2. **Confirm Case**: Both G cards are in the second half (positions 4–6), so case is BOTH_RIGHT.
3. **Apply K2 Press Rule**: Swap the two G cards with the first and last positions.
   - First position (B85) and last position (G62) swap.
4. **Predict Resulting Queue**: 
   - New queue: [G62, R37, B13, R94, G63, B85].

## Cautions
- Assumes consistent key-case rule application.
- If the queue violates case requirements, the rule may not apply.
- The same action can have different effects in different states, so verify with environment feedback.