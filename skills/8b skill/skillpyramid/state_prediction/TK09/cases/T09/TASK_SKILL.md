# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks (HIGH/LOW/EQUAL).

## Possible Strategies
1. Identify the connected tanks for the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. Compare the levels of the connected tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve-specific level changes based on the comparison result from the retrieved skill.
4. Clamp all tank levels to zero if negative after applying changes.

## Retrieved Lessons
- **Valve V3 (C & D):** 
  - When comparison is HIGH (C > D), C increases by 1. 
  - When comparison is LOW (C < D), D increases by 1. 
  - When comparison is EQUAL (C == D), no changes occur. 
- Ensure all changes are applied simultaneously and clamped to zero if negative.

## Execution Checklist
- **Input Validation:** Confirm the initial levels [A, B, C, D] and the specified valve (V1/V2/V3).
- **Comparison Check:** For valve V3, compare C and D. Since C=10 and D=3, the comparison is HIGH.
- **Apply Changes:** 
  - C increases by 1 → C = 10 + 1 = 11.
  - D remains unchanged → D = 3.
- **Clamp Values:** All levels are non-negative, so no clamping is needed.
- **Output Result:** Updated levels [A, B, C, D] = [2, 1, 11, 3].

## Cautions
- Assumes the retrieved valve effect rules are accurate and applicable to the current scenario.
- Ensure the comparison classification (HIGH/LOW/EQUAL) is correct based on the initial levels.
- No other valves are active; only the specified valve's effect is applied.