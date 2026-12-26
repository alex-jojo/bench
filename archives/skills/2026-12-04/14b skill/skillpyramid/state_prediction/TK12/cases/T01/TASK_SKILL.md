# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve, based on the comparison state (HIGH, LOW, EQUAL) of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the assigned tanks to determine the comparison state (HIGH, LOW, EQUAL).
3. Apply the valve-specific rule for the observed comparison state.
4. Update all tank levels simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes based on the comparison state.
- **state-prediction-tk12-h09**: For V2 (B-C) with LOW (B < C), apply `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).
- **state-prediction-tk12-h14**: For V2 (B-C) with LOW (B < C), C increases by 1 and D decreases by 1.

## Execution Checklist
1. **Identify Valve Assignment**: Confirm V2 is assigned to tanks B and C.
2. **Determine Comparison State**: Compare B (3) and C (4) → LOW (B < C).
3. **Apply Rule for V2-LOW**: 
   - A: 4 → 4 (no change)
   - B: 3 → 3 (no change)
   - C: 4 → 4 + 1 = 5
   - D: 4 → 4 - 1 = 3
4. **Clamp Values**: All resulting levels are non-negative.

## Cautions
- Rules are specific to observed comparison states; untested states (e.g., V2 EQUAL) are undefined.
- Always apply changes to all tanks simultaneously; intermediate steps are invalid.
- Ensure levels are clamped to zero if negative, even if not explicitly mentioned in rules.

Current observations and environment feedback always override this skill.