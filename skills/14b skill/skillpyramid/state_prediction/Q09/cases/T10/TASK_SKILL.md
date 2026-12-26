# Queue Prediction for K1 Split Case in Instance Q09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 when red cards are in SPLIT configuration (one in positions 1-3, one in 4-6) in Instance Q09.

## Possible Strategies
1. Identify both red cards in the queue (R96 and R66)
2. Confirm SPLIT configuration (R96 in position 1, R66 in position 4)
3. Apply K1's SPLIT rearrangement rule based on observed patterns from similar cases
4. Generate the new queue state by moving the left red card to position 3

## Retrieved Lessons
- **state-prediction-q09-h04**: Demonstrates handling of split configurations for different keys, though primarily focused on K3
- **state-prediction-q09-h16**: Shows K1 SPLIT rule as moving the left red card to position 3 (observed in step 2: R89 moved from position 2 to 3)
- **state-prediction-q09-h02**: Provides context for position-specific transformations when keys are pressed

## Execution Checklist
1. Verify current queue: [R96, B84, B40, R66, G37, G4]
2. Confirm red cards are in SPLIT configuration (R96 in 1-3, R66 in 4-6)
3. Apply K1 SPLIT rule: Move left red card (R96) from position 1 to position 3
4. Maintain all other card positions unchanged
5. Resulting queue: [B84, B40, R96, R66, G37, G4]

## Cautions
- K1's SPLIT rule is not fully documented in retrieved skills, but inferred from limited observations
- Assumes consistent rule application across keys/colors based on available evidence
- No explicit rules for other card movements in SPLIT case, so only left red card is modified
- If additional rules emerge from environment feedback, this prediction should be revised

Current observations and environment feedback always override this skill.