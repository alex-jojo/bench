# Predict K3 Rearrangement with Both R in Left Half

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both R cards are in the left half (positions 1-3).

## Possible Strategies
1. Identify the inspected color (R for K3) and verify the position case (BOTH_LEFT).
2. Apply the specific rearrangement rule for K3 in BOTH_LEFT scenarios.
3. Predict the resulting queue configuration based on the rule.

## Retrieved Lessons
- **color-based-card-rearrangement-rule**: For BOTH_LEFT, move the rightmost card of the target color to the right half (position 6).
- **state-prediction-q02-h19**: For K3 in BOTH_LEFT, move the leftmost R card one position to the right.
- **state-prediction-q02-h03**: For BOTH_LEFT, move the rightmost card to the right end (position 6).

## Execution Checklist
1. **Identify Target Color**: Confirm K3 corresponds to color R.
2. **Verify Position Case**: Check that both R cards are in positions 1-3 (BOTH_LEFT).
3. **Apply Rearrangement Rule**: 
   - For K3 in BOTH_LEFT, move the rightmost R card to position 6.
4. **Predict Resulting Queue**: 
   - Original queue: [B39, R13, R6, B77, G30, G46]
   - After moving R6 (position 3) to position 6: [B39, R13, B77, G30, G46, R6]

## Cautions
- Assumes consistent behavior for K3 in BOTH_LEFT scenarios.
- If the rule for K3 in BOTH_LEFT differs, additional validation may be required.
- The result is based on the most applicable rule from retrieved skills.

Current observations and environment feedback always override this skill.