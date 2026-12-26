# Valve Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve based on the comparison of its assigned tanks before opening.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the levels of the assigned tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve's pre-defined effect based on the comparison result.
4. Update the tank levels and clamp any negative values to zero.

## Retrieved Lessons
- **V3 (C/D) when EQUAL**: C increases by 1, D remains unchanged (confirmed in multiple trajectory steps).
- **Valve effects are fixed per comparison**: Only the specified valve operates, and its effect is determined solely by the comparison of its assigned tanks.
- **Clamping values**: If any tank level becomes negative after applying the effect, set it to zero.

## Execution Checklist
- **Step 1**: Confirm the valve to open (V3 in this case).
- **Step 2**: Identify the assigned tanks (C and D).
- **Step 3**: Compare C and D levels. Since the comparison is EQUAL (1 == 1), apply the EQUAL effect for V3.
- **Step 4**: Apply the EQUAL effect for V3: C increases by 1, D remains unchanged.
- **Step 5**: Update tank levels: [5, 2, 1+1, 1] → [5, 2, 2, 1].
- **Step 6**: Clamp all values to zero or higher (no negative values here).

## Cautions
- Ensure the comparison is evaluated before applying effects.
- Validate that only the valve's assigned tanks are modified.
- Clamp values to zero if negative.
- Use the provided comparison result (EQUAL) directly, as it overrides any ambiguous rules.