# Valve Impact Rules Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on pre-defined comparison-based effects, applying deterministic changes to assigned tanks and clamping negative values to zero.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare assigned tanks to determine comparison result (HIGH, EQUAL, LOW)
3. Apply valve's pre-defined effect based on comparison result
4. Clamp all tank levels to zero or higher after applying changes

## Retrieved Lessons
- V3 (C/D) LOW comparison: B decreases by 1 (valve-impact-rules)
- Changes applied simultaneously to all affected tanks (valve-impact-rules-framework)
- Negative values clamped to zero (valve-impact-rules)

## Execution Checklist
1. **Identify valve**: Confirm action is V3 (C/D)
2. **Compare tanks**: C=8, D=9 → C < D → COMPARISON: LOW
3. **Apply effect**: 
   - V3 LOW → B decreases by 1
   - No changes to C/D in this case
4. **Clamp values**: 
   - A=6, B=5-1=4, C=8, D=9 → All ≥0

## Cautions
- Only the specified valve's assigned tanks are modified
- Changes are applied simultaneously, not sequentially
- Negative tank levels are clamped to zero
- Unobserved comparison cases (e.g., V3 EQUAL) are not defined

Current observations and environment feedback always override this skill.