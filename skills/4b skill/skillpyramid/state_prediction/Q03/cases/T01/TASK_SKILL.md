# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_LEFT, applying the rearrangement rule for K1 and the specified case.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm their positions fall within the LEFT half (positions 1-3).
3. Apply the rearrangement rule for K1 with BOTH_LEFT case: swap the first card with the fifth card.
4. Generate the next_state by swapping the specified cards.

## Retrieved Lessons
- **K1 (G) - BOTH_LEFT**: Swap the first card with the fifth card (as per state-prediction-q03-h09).
- **Queue Preservation**: Ensure the six distinct card IDs are maintained after rearrangement.

## Execution Checklist
1. **Locate G Cards**: Check positions 2 and 3 in the initial queue [B13, G88, G35, R22, R23, B93].
2. **Confirm Case**: Both G cards are in positions 1-3 (BOTH_LEFT).
3. **Apply Rule**: Swap the first card (B13) with the fifth card (R23).
4. **Generate Next State**: 
   - New queue: [R23, G88, G35, R22, B13, B93].

## Cautions
- The exact rearrangement rule depends on the rule table, but the case (BOTH_LEFT) dictates the positioning logic.
- Ensure the G cards are indeed in the LEFT half before applying the rule.
- The terminal reward is 0 if the target is not reached, but the skill focuses on predicting the queue state after the press.