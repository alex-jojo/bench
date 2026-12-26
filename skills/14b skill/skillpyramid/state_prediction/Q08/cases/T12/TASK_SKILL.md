# Queue Transformation Prediction for K1-SPLIT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when the two G cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the target color for K1 (G)
2. Locate both G cards in the current queue
3. Confirm SPLIT configuration (one G in left half, one in right half)
4. Apply the K1-SPLIT rearrangement rule: swap positions 1 and 4
5. Generate the new queue state based on this rule

## Retrieved Lessons
- From state-prediction-q08-h05: When K1 (G) is pressed with SPLIT configuration, positions 1 and 4 are swapped. This was confirmed in multiple examples, including the transformation of [B58, G41, R5, R61, B62, G76] → [R61, G41, R5, B58, B62, G76].

## Execution Checklist
1. Confirm K1 inspects color G (from inspection_colors map)
2. Locate both G cards in the current queue:
   - Current queue: B21, B57, G95, R40, G67, R69
   - G cards at positions 3 (G95) and 5 (G67)
3. Validate SPLIT configuration:
   - Position 3 (left half) and position 5 (right half) → SPLIT confirmed
4. Apply K1-SPLIT rule: swap positions 1 and 4
   - Before: [B21, B57, G95, R40, G67, R69]
   - After: [R40, B57, G95, B21, G67, R69]

## Cautions
- This rule assumes consistency across all states for K1-SPLIT. If unexpected behavior occurs, verify with additional observations.
- The rule is specific to K1 and SPLIT configuration. Other key-branch combinations require different rules.

Current observations and environment feedback always override this skill.