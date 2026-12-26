# Queue Rearrangement Prediction for K1 (Green, SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects color G) when the two green cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the positions of both green cards in the current queue
2. Confirm they are in a SPLIT configuration (one in left half, one in right half)
3. Apply the K1-specific rearrangement rule for SPLIT configuration
4. Reconstruct the new queue state based on the rule

## Retrieved Lessons
- From "state-prediction-q10-h15": When K1 is pressed with SPLIT configuration, the left green card moves to position 1 while the right green card remains in place.
- From "key-driven-color-configuration-rearrangement": The transformation rule depends on the key and configuration, and must be applied consistently.

## Execution Checklist
1. **Identify green cards**: In current queue [R75, G42, R80, G81, B51, B97], green cards are at positions 2 (G42) and 4 (G81)
2. **Verify SPLIT configuration**: Position 2 (left half) and position 4 (right half) - confirms SPLIT
3. **Apply K1 SPLIT rule**: Move the left green card (position 2: G42) to position 1
4. **Reconstruct queue**: 
   - New position 1: G42 (from position 2)
   - Remaining cards shift to fill the gap: R75 (from position 1) moves to position 2, others remain unchanged

## Cautions
- This rule applies specifically to K1 with SPLIT configuration. Other keys/configurations require different rules.
- The rule assumes the left green card is the one in positions 1-3 (as in the retrieved examples). If both green cards were in the right half but still split, this rule would not apply.
- If no rule is documented for a specific key/configuration pair, the action may have undefined behavior.

Current observations and environment feedback always override this skill.