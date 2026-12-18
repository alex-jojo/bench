# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the valve**: Determine which valve (V1, V2, or V3) is specified to open.
2. **Determine comparison case**: Compare the levels of the tanks connected by the valve. Use HIGH if left > right, EQUAL if they match, and LOW if left < right.
3. **Retrieve delta vector**: Use the rule table to fetch the fixed delta vector for the specified valve and comparison case.
4. **Apply delta vector**: Update all four tanks simultaneously using the delta vector, ensuring non-negative levels by clamping to zero.

## Retrieved Lessons
- **Valve Delta Rules**: 
  - **V3 (C and D) with EQUAL**: Delta vector `[0, 0, 0, 0]` (no change, inferred from absence of evidence).
  - **General Application**: Apply delta vectors simultaneously to all tanks, clamping negative values to zero.

## Execution Checklist
- **Step 1: Identify Valve**  
  - Valve: V3 (C and D).
- **Step 2: Determine Comparison Case**  
  - Tanks C and D: [2, 2] → EQUAL.
- **Step 3: Retrieve Delta Vector**  
  - For V3 and EQUAL case: `[0, 0, 0, 0]`.
- **Step 4: Apply Delta Vector**  
  - New levels: `[max(0, 3+0), max(0, 8+0), max(0, 2+0), max(0, 2+0)]` → `[3, 8, 2, 2]`.

## Cautions
- **Delta Vector Consistency**: Ensure the delta vector matches the valve and comparison case. Conflicting rules in retrieved skills may require prioritizing the most directly applicable rule.
- **Clamping to Zero**: Always set negative results to zero.
- **Unresolved Cases**: EQUAL comparisons for V3 lack explicit examples; assume no change unless contradicted by further evidence.

Current observations and environment feedback always override this skill.