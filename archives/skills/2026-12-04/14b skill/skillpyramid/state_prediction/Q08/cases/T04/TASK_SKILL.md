# Queue Prediction for K3 with B Cards in BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color B) when both B cards are in the left half (positions 1-3), using instance-specific rules from Q08.

## Possible Strategies
1. Identify both B cards in the current queue
2. Confirm they are in positions 1-3 (BOTH_LEFT)
3. Apply Q08's rule for K3 (B) in BOTH_LEFT: move both B cards to the right half (positions 4-6) while swapping their positions

## Retrieved Lessons
- From `color-position-inspection-and-action`: Methodology to identify card pairs and configurations
- From `state-prediction-q08-h16`: Specific rule for K3 (B) in BOTH_LEFT case
- From `state-prediction-q08-h05`: General framework for applying instance-specific rules

## Execution Checklist
1. Identify B cards in the queue: B67 (position 2) and B75 (position 3)
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply Q08's rule for K3 (B) in BOTH_LEFT:
   - Move B67 and B75 to the right half (positions 4-6)
   - Swap their positions (B75 → position 4, B67 → position 5)
   - Replace positions 2-3 with the original right half cards (G89 and G59)

## Cautions
- This rule is specific to instance Q08 and may not apply to other instances
- No explicit rules are provided for untested configurations (e.g., K3 with SPLIT B cards)
- Always verify that the current queue matches the assumed configuration before applying rules

Current observations and environment feedback always override this skill.