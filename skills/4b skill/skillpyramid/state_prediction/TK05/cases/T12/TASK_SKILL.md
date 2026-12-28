# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve using comparison-based delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3).
2. Compare the tanks assigned to the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Use the comparison result (HIGH, EQUAL, or LOW) to determine the delta vector from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp all values to zero if negative.

## Retrieved Lessons
- Delta vectors are fixed per valve and comparison case (e.g., V1 with LOW comparison uses a specific delta).
- Comparison logic follows: HIGH (left > right), EQUAL (left = right), LOW (left < right).
- All changes occur simultaneously, and clamping is mandatory.

## Execution Checklist
1. **Identify valve**: Extract "action" from input (e.g., "V1").
2. **Determine comparison case**:
   - For V1: Compare A and B.
   - For V2: Compare B and C.
   - For V3: Compare C and D.
   - Use "HIGH", "EQUAL", or "LOW" based on before values.
3. **Retrieve delta vector**:
   - Use the rule table (e.g., rules[action][comparison_case]).
   - Example: If V1 has LOW comparison, delta might be [-1, 0, 0, 0] (hypothetical).
4. **Apply delta**:
   - Calculate next_state[i] = max(0, before[i] + delta[i]).
5. **Output result**:
   - Return [max(0, A+deltaA), max(0, B+deltaB), max(0, C+deltaC), max(0, D+deltaD)].

## Cautions
- Rule tables are environment-specific; this skill assumes they exist.
- Clamping is critical to prevent negative values.
- Use only the specified valve; other valves remain inactive.
- This skill is for prediction, not direct action execution.