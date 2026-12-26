# Valve Action Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a valve, based on the comparison state (HIGH, EQUAL, LOW) between its assigned tanks.

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Compare B (9) and C (2) → HIGH (left > right)
3. Apply valve-specific delta pattern for V2 HIGH
4. Clamp negative values to zero

## Retrieved Lessons
- **valve-action-comparison-based**: Use pre-defined delta patterns based on comparison state and valve type
- **state-prediction-tk05-h06**: V2 HIGH case is untested in some trajectories but may follow patterns from other valves
- **state-prediction-tk05-h02**: When applying changes, ensure boundary constraints (no negative levels)

## Execution Checklist
1. Confirm valve assignment: V2 → B and C
2. Verify comparison: B (9) > C (2) → HIGH
3. Apply delta pattern for V2 HIGH (from state-prediction-tk05-h10): C increases by 1
4. Update levels: [5, 9, 3, 9]
5. Clamp values: All levels ≥ 0 (no changes needed)

## Cautions
- V2 HIGH behavior may vary between trajectories; rely on explicitly tested patterns
- Ensure only the specified valve's delta pattern is applied
- Always clamp levels to zero if negative

Current observations and environment feedback always override this skill.