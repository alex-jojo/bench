# Predict K1 Split Blue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (blue) when the two blue cards are in a split configuration (one in each half).

## Possible Strategies
1. Identify the positions of the two blue cards (B21 and B51).
2. Apply the split-case rearrangement rule: swap the positions of the blue cards between the left and right halves.
3. Predict the resulting queue configuration after the rearrangement.

## Retrieved Lessons
- **color-position-rearrangement**: For split cases, swap the positions of the two cards (left to right, right to left).
- **state-prediction-q05-h13**: Split configurations are rearranged to positions 2 and 5 for all keys.
- **state-prediction-q05-h04**: Color-specific swapping follows standardized positional logic.

## Execution Checklist
1. **Confirm split state**: Verify B21 is in positions 1–3 (left half) and B51 is in positions 4–6 (right half).
2. **Apply swap rule**: Move B21 to the right half (position 5) and B51 to the left half (position 2).
3. **Predict new queue**: 
   - Positions 1–3: R17, B51, R3
   - Positions 4–6: G26, B21, G40
4. **Cost one action** regardless of queue change.

## Cautions
- Assumes standardized split-case rules apply consistently.
- Verify the positional state before and after the action.
- The action costs one action even if the queue remains unchanged.

Current observations and environment feedback always override this skill.