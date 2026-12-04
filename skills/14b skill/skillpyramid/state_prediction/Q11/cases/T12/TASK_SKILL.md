# Predict Queue After K2 Press (BOTH_LEFT Green Cards)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (which targets green cards) when both green cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
Apply the K2-specific rule for the BOTH_LEFT case: when both green cards are in positions 1-3, pressing K2 moves them to positions 2 and 4. This rule was observed in state-prediction-q11-h12 and aligns with the color-rearrangement-key-schema.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Confirms that key-specific rules depend on color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q11-h12**: Explicitly states that K2 (G) with BOTH_LEFT green cards moves them to positions 2 and 4.

## Execution Checklist
1. **Verify green card positions**: Confirm both green cards (G45 and G92) are in positions 1-3 (BOTH_LEFT).
2. **Apply K2 rule**: Move green cards to positions 2 and 4.
3. **Adjust queue**: Shift non-green cards accordingly to maintain six distinct positions.

## Cautions
- This rule is specific to K2 and the BOTH_LEFT case. Unobserved cases (e.g., K2 with SPLIT green cards) may have different behaviors.
- Ensure the queue maintains six distinct cards with no duplicates after transformation.

Current observations and environment feedback always override this skill.