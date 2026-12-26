# Valve Action Prediction for V1-HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels [A', B', C', D'] after opening valve V1 when the comparison between tanks A and B is HIGH (A > B).

## Possible Strategies
Apply valve-specific adjustment rules based on pre-defined comparison states (HIGH/EQUAL/LOW) for V1 (A-B), using retrieved patterns from state-prediction-tk11 skills.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparisons**: Provides schema for valve-comparison state mapping
- **state-prediction-tk11-h08**: Confirms that when V1 is opened and A > B (HIGH), B increases by 1
- **state-prediction-tk11-h05**: Contains V1 behavior patterns for A-B comparisons (EQUAL and LOW cases)

## Execution Checklist
1. **Identify Valve Pair**: V1 affects tanks A and B
2. **Determine Comparison State**: A = 7, B = 6 → A > B (HIGH)
3. **Apply Rule-Based Changes**:
   - B increases by 1 (from 6 → 7)
   - A, C, D remain unchanged
   - Clamp levels to 0 if negative (not needed here)
4. **Final Levels**: [7, 7, 7, 4]

## Cautions
- Assumes no cross-tank interactions beyond V1's assigned tanks (A and B)
- Rules for V1-HIGH are derived from limited examples in state-prediction-tk11-h08
- No evidence of changes to A, C, or D when V1 is opened in HIGH state

Current observations and environment feedback always override this skill.