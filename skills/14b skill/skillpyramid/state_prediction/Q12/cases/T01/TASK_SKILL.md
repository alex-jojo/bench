# Color-Configuration Queue Rearrangement for K3 (R) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R) when the two R cards are in a SPLIT configuration (one in positions 1-3, one in positions 4-6).

## Possible Strategies
1. Identify the two R cards in the current queue
2. Confirm they are in SPLIT configuration (positions 1-3 and 4-6)
3. Apply the K3-specific rearrangement rule for SPLIT configuration:
   - Move the R card in the right half (positions 4-6) to position 4
   - Swap it with the card currently in position 4

## Retrieved Lessons
- From *state-prediction-q12-h01*: When K3 (R) is pressed with SPLIT configuration, the R card in the back half (positions 4-6) moves to position 4, swapping with the card in position 4.
- From *conditional-rearrangement-strategy*: Configuration-specific rules must be applied without assuming untested patterns.

## Execution Checklist
1. Verify current queue: [R98, B62, G1, G51, B54, R38]
2. Identify R cards: R98 (position 1), R38 (position 6)
3. Confirm SPLIT configuration: One R in left half (position 1), one in right half (position 6)
4. Execute K3 press:
   - Swap R38 (position 6) with G51 (position 4)
   - Resulting queue: [R98, B62, G1, R38, B54, G51]

## Cautions
- This rule is derived from limited evidence in *state-prediction-q12-h01* and may not generalize to all SPLIT cases
- Avoid applying this rule to K3 with BOTH_LEFT or BOTH_RIGHT configurations
- If the observed behavior differs from the predicted result, document the discrepancy for further validation

Current observations and environment feedback always override this skill.