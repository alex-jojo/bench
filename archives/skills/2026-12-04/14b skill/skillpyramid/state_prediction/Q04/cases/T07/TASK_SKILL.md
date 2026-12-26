# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-state-prediction for queue transformations after key presses based on color distribution and positional cases.

## Possible Strategies
Apply key-specific rearrangement rules based on inspected color's positional case (BOTH_LEFT/BOTH_RIGHT/SPLIT) using consistent transformation patterns identified in lower-level skills.

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides high-level schema for key-activated card rearrangement, emphasizing that each key-color pair has distinct rules based on positional configuration.
- **state-prediction-q04-h16**: Confirms that when K1 (R) is pressed and both red cards are in BOTH_LEFT (positions 1-3), the right half (positions 4-6) has its 4th and 6th elements swapped.

## Execution Checklist
1. Identify the inspected color based on the key (K1 → R).
2. Locate both cards of the inspected color (R38 and R36 in positions 1 and 3).
3. Confirm the positional case is BOTH_LEFT (both cards in positions 1-3).
4. Apply the K1-specific rule for BOTH_LEFT: Swap positions 4 and 6 of the queue.
   - Before: [R38, G57, R36, B25, G86, B17]
   - After: [R38, G57, R36, B17, G86, B25]

## Cautions
- This rule applies only to K1 with R cards in BOTH_LEFT configuration. Other configurations (BOTH_RIGHT, SPLIT) may follow different rules not tested here.
- Ensure the transformation adheres strictly to the observed pattern from state-prediction-q04-h16 to avoid inconsistencies.

Current observations and environment feedback always override this skill.