# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after activating a specific valve based on pre-defined comparison rules.

## Possible Strategies
1. Identify the target valve (V1/V2/V3)
2. Compare relevant tank pairs (V1: A-B, V2: B-C, V3: C-D)
3. Apply valve-specific delta vector based on comparison case
4. Clamp results to non-negative values

## Retrieved Lessons
- Use comparison case (HIGH/EQUAL/LOW) to determine valve behavior
- Valve V3 affects tanks C and D
- Delta vectors are pre-defined for each valve and comparison case

## Execution Checklist
1. Confirm valve is V3
2. Compare tanks C (7) and D (3) → HIGH
3. Retrieve delta vector for V3-HIGH (from rules[action][comparison_case]) → [0, 0, -1, 0]
4. Apply delta to all tanks [A, B, C, D]
   - A: 2 + 0 = 2
   - B: 4 + 0 = 4
   - C: 7 + (-1) = 6
   - D: 3 + 0 = 3
5. Clamp results: next_state = [2, 4, 6, 3]

## Cautions
- Ensure delta vector matches valve and comparison case
- Clamping is critical for non-negative results
- This skill assumes access to a rule table for delta lookup
- Current observations override all calculations