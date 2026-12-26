# Queue Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on color inspection rules and branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspection color for the pressed key (K1: B, K2: G, K3: R)
2. Locate both cards of the inspection color in the current queue
3. Determine branch type based on their positions
4. Apply the key-specific rearrangement rule for the branch type
5. Generate the new queue state using the rearrangement pattern

## Retrieved Lessons
- **card-position-rearrangement**: General framework for color-based card reordering. Confirms branch type must match card positions before applying rules.
- **state-prediction-q12-h03**: Confirms K1 (B) with BOTH_LEFT branch uses the rule: Swap positions 2 ↔ 4.
- **state-prediction-q12-h05**: Validates that confirmed cases (like K1/BOTH_LEFT) must follow documented patterns despite using shared operations.

## Execution Checklist
1. Verify the pressed key's inspection color (K1: B)
2. Confirm both B cards are in positions 1-3 (BOTH_LEFT case)
3. Apply the K1/BOTH_LEFT rule: Swap positions 2 ↔ 4
4. Generate new queue state by rearranging cards at positions 2 and 4

## Cautions
- Only applies when exactly two cards of the inspection color exist
- Assumes consistent rule application per key-branch pair
- Does not handle unconfirmed cases (e.g., K1/SPLIT)
- Branch type determination must be accurate

Current observations and environment feedback always override this skill.