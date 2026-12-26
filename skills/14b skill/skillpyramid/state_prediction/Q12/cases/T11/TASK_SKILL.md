# Card Position Rearrangement for Q12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (inspecting G) with a confirmed BOTH_RIGHT branch type in Instance Q12.

## Possible Strategies
1. Identify the two G cards in the current queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT)
3. Apply the key-specific rearrangement rule for K2/BOTH_RIGHT
4. Generate the new queue state based on the rule

## Retrieved Lessons
- From `state-prediction-q12-h03`: K2 (G) with SPLIT branch swaps positions 3 ↔ 6
- From `state-prediction-q12-h20`: Confirmed rules exist for K2 with BOTH_RIGHT branch
- From `card-position-rearrangement`: Branch type must match card positions before applying rules

## Execution Checklist
1. Confirm current queue: [R43, B66, R13, G27, B3, G99]
2. Identify G cards at positions 4 (G27) and 6 (G99)
3. Validate branch type is BOTH_RIGHT (both in positions 4-6)
4. Apply K2/BOTH_RIGHT rule: Swap positions 4 ↔ 6
5. Generate new queue: [R43, B66, R13, G99, B3, G27]

## Cautions
- Assumes consistent K2/BOTH_RIGHT rule (not explicitly documented in retrieved skills)
- Does not handle unconfirmed cases for K2
- Requires exact branch type determination before applying rules

Current observations and environment feedback always override this skill.