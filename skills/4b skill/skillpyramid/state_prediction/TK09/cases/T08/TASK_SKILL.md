# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve's Effect**: Determine the effect of the valve based on the comparison between its assigned tanks.
2. **Apply Changes**: Apply the fixed changes to the relevant tanks as per the comparison result.
3. **Validate Non-Negative Values**: Ensure all tank levels are non-negative after applying changes.

## Retrieved Lessons
- **Valve V1 (A & B)**: When A = B (EQUAL), C decreases by 1 (as per the rule in "valve-effects-based-on-tank-comparisons").
- **Valve V2 (B & C)**: When B < C (LOW), D increases by 1, but this is not relevant for V1.
- **Valve V3 (C & D)**: When C > D (HIGH), C increases by 1, but this is not relevant for V1.

## Execution Checklist
- **Step 1**: Compare the assigned tanks (A and B) for the specified valve (V1).
- **Step 2**: Apply the effect based on the comparison result:
  - If **A < B (LOW)**: B decreases by 1, A remains unchanged.
  - If **A > B (HIGH)**: B decreases by 1, C and D increase by 1.
  - If **A = B (EQUAL)**: C decreases by 1.
- **Step 3**: Clamp all tank levels to non-negative values if any result is below zero.

## Cautions
- Assumes consistent valve rule application across instances; may require adjustment for unique valve configurations.
- The retrieved skills indicate potential inconsistencies in some cases (e.g., V2's effect on D when B < C), but these are not relevant for V1.
- Always verify the comparison result and apply the corresponding rule as per the retrieved skills.