# Key-Branch Queue Prediction for Q08 (K1 Press, SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects green cards) when the two green cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two green cards in the queue
2. Confirm they are in a SPLIT configuration (positions 2 and 4 in this case)
3. Apply the K1-SPLIT rule: move the right green card to front (position 1) and move the original front card to the previous position of the right green card

## Retrieved Lessons
- From state-prediction-q08-h20: When K1 is pressed and green cards are split (one in left half, one in right half), the right green card moves to front and the front card moves to the previous position of the right green card
- From state-prediction-q08-h05: Confirmed that K1-SPLIT involves position swaps between front and right half

## Execution Checklist
1. Locate both green cards in the queue (G81 at position 2, G83 at position 4)
2. Verify SPLIT configuration (one in left half, one in right half)
3. Apply transformation:
   - Move G83 (position 4) to position 1
   - Move R90 (original position 1) to position 4
   - Leave other positions unchanged

## Cautions
- This rule applies only to K1 with SPLIT configuration
- If green cards were in BOTH_LEFT or BOTH_RIGHT configuration, different rules would apply
- Always verify the position case before applying the rule

Current observations and environment feedback always override this skill.