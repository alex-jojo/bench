# Queue-Rearrangement K1 Bundle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both red cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
Apply the key-specific rule for K1 (red) when the target color cards are in the BOTH_LEFT position case. Based on observed patterns from lower-level skills, this likely involves swapping blue cards in positions 2 and 6, as seen in state-prediction-q11-h10.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Rules are deterministic and depend on key-color-position triples.
- **state-prediction-q11-h10**: When K1 is pressed with red cards in the left half, blue cards in positions 2 and 6 may be swapped.

## Execution Checklist
1. **Identify red cards**: Confirm both red cards (R6 and R23) are in positions 1-3 (BOTH_LEFT case).
2. **Apply K1 rule**: Swap blue cards in positions 2 (B22) and 6 (B52) based on observed pattern from h10.
3. **Maintain other positions**: Leave green cards (G12, G41) and other red cards in their original positions.

## Cautions
- This rule is inferred from limited data (state-prediction-q11-h10) and may not be universally applicable.
- No explicit rule for K1's BOTH_LEFT case is provided in the context, so this prediction relies on pattern extrapolation.
- If the environment's actual rule differs, this skill may fail to predict the correct queue state.

Current observations and environment feedback always override this skill.