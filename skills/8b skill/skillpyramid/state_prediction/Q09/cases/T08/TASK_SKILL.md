# Predict K3 Split Queue State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (G) with a SPLIT position case using color-specific movement rules.

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Apply the SPLIT case rule for K3 (G): move the right G card to position 3.
3. Adjust the queue by swapping the right G card with the card currently in position 3.

## Retrieved Lessons
- **K3 (G) - SPLIT**: Move the right G card to position 3 (left half). This rule is derived from observed transitions in trajectory H20 and H02, where the right G card is moved to position 3 when split.
- **Position Case Detection**: Use the position-based framework to confirm the SPLIT case (one G in left half, one in right half).

## Execution Checklist
1. **Identify G card positions**: Current queue has G13 (position 3) and G84 (position 6) → SPLIT case.
2. **Apply movement rule**: Move G84 (right G) to position 3, displacing G13 to position 4.
3. **Generate next_state**: 
   - Position 3: G84
   - Position 4: G13
   - Other cards remain unchanged.

## Cautions
- Assumes fixed movement rule for K3/SPLIT case based on retrieved examples.
- Requires exact position mapping from the current queue to apply the rule.
- Actions that leave the queue unchanged still cost an action, but this case involves a swap.