# Queue Prediction for K3 Press (SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color B) when the position case is SPLIT (one B card in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify both B cards in the current queue
2. Verify their positions fall into the SPLIT configuration
3. Apply the instance-specific rule for K3/SPLIT (swap positions 1 and 6)
4. Compute the resulting queue configuration

## Retrieved Lessons
- From *color-position-inspection-and-action*: The foundation for identifying card pairs and configurations
- From *state-prediction-q08-h05*: Instance-specific rule for K3/SPLIT (swap positions 1 and 6)
- From *state-prediction-q08-h16*: Emphasis on strict validation of position indices and configuration detection

## Execution Checklist
1. [Identify B cards] Locate both cards with color B in the current queue
2. [Validate SPLIT case] Confirm one B card is in positions 1-3 and the other in 4-6
3. [Apply rule] Swap the card in position 1 with the card in position 6
4. [Compute result] Update the queue with the new positions while preserving other cards

## Cautions
- Ensure correct identification of B cards (B77 and B84 in this case)
- Strictly validate position indices (1-3 vs 4-6)
- The rule "swap positions 1 and 6" is specific to instance Q08 and must not be assumed for other instances
- If the configuration is not SPLIT, this rule does not apply

Current observations and environment feedback always override this skill.