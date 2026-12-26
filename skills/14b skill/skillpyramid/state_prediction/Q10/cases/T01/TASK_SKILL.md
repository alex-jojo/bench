# Queue Rearrangement for K2 (B) - BOTH_LEFT Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the two blue cards are in positions 1-3 (BOTH_LEFT configuration).

## Possible Strategies
1. Identify the two blue cards in the current queue
2. Confirm they are in positions 1-3 (BOTH_LEFT)
3. Apply the K2-BOTH_LEFT rule: swap the second blue card's position with position 5

## Retrieved Lessons
- **key-driven-color-configuration-rearrangement**: Provides general framework for key-based card rearrangement
- **state-prediction-q10-h04**: Confirms that K2-BOTH_LEFT swaps the second blue card (position 3 in example) with position 5

## Execution Checklist
1. **Verify configuration**: Confirm blue cards are in positions 1-3
2. **Identify second blue card**: Determine which of the two blue cards is in the later position (e.g., position 2 in this case)
3. **Apply transformation**: Swap the second blue card's position with position 5
   - Original queue: [B44, B12, R43, G18, G34, R94]
   - After swap: [B44, G34, R43, G18, B12, R94]

## Cautions
- This rule applies only to K2 with BOTH_LEFT configuration
- Rule assumes consistent application across instances
- If blue cards are not in BOTH_LEFT configuration, this rule does not apply

Current observations and environment feedback always override this skill.