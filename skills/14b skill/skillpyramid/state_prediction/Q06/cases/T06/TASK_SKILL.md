# Queue Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color R) when the two red cards are in a SPLIT position case (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two red cards in the queue
2. Confirm their positions fall into the SPLIT case
3. Apply the K3-specific rule for SPLIT cases (from state-prediction-q06-h15): 
   - Move the left red card to position 4
   - Move the right red card to position 6
   - Shift other cards accordingly (based on observed pattern where position 6 card moves to 1 and position 4 card moves to 5)

## Retrieved Lessons
- From **state-prediction-q06-h15**: When K3 is pressed with red cards in SPLIT case, the left red card moves to position 4 and the right red card moves to position 6, with other cards shifting to fill gaps (e.g., position 6 card moves to 1, position 4 card moves to 5).
- From **color-distribution-based-rearrangement**: Emphasizes verifying position case before applying transformation rules.
- From **hierarchical-card-rearrangement-framework**: Highlights the need to use key-specific rules for distribution-based transformations.

## Execution Checklist
1. Validate the current queue contains exactly two red cards
2. Confirm the red cards are in SPLIT positions (one in 1-3, one in 4-6)
3. Apply the K3-specific SPLIT rule:
   - Move the left red card to position 4
   - Move the right red card to position 6
   - Shift the card from position 6 to position 1
   - Shift the card from position 4 to position 5

## Cautions
- This rule is specific to the observed pattern in state-prediction-q06-h15 and may not generalize to other instances
- Position case classification must be strictly validated before applying rules
- Transformation effects depend on initial queue configuration and remaining action budget

Current observations and environment feedback always override this skill.