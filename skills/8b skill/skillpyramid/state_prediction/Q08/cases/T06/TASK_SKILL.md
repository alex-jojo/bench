# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply key-specific position-based rearrangement rules for K2 (color R) with BOTH_RIGHT case to determine the queue state after pressing K2.

## Possible Strategies
1. Identify the target color (R) for K2
2. Confirm both R cards are in positions 4-6 (BOTH_RIGHT)
3. Apply the rule: Move the left R card to position 1, keep the right R card in its original position
4. Generate the new queue state by reordering cards

## Retrieved Lessons
- **card-position-based-rearrangement**: BOTH_RIGHT case requires moving the left card to position 1
- **state-prediction-q08-h18**: K2 (R) transformations follow shared position logic with key-specific overrides
- **state-prediction-q08-h06**: K2's BOTH_LEFT case moves left R to position 3, implying BOTH_RIGHT follows shared logic

## Execution Checklist
- **Verify target color**: Confirm K2 maps to R
- **Check position case**: Ensure both R cards (positions 4 and 5) are in the right half
- **Apply transformation**: Move left R (position 4) to position 1
- **Construct next_state**: 
  - Position 1: R87 (from original position 4)
  - Positions 2-6: G47, G18, B8, R96, B59 (unchanged except for R87 movement)

## Cautions
- Assumes consistent application of shared position logic for BOTH_RIGHT case
- Requires validation with environment feedback for accuracy
- No explicit rule override for K2's BOTH_RIGHT case in retrieved skills
Current observations and environment feedback always override this skill.