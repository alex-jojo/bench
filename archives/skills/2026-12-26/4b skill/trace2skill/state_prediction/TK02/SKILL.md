---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. Identify valve based on assigned tanks: V1 (A/B), V2 (B/C), V3 (C/D)
2. Compare valve's tanks: HIGH (left > right), EQUAL (match), LOW (left < right)
3. Apply delta vector from rules[action][comparison_case] to all tanks [A, B, C, D]
4. Clamp negative values to zero: next_state[i] = max(0, before[i] + delta[i])
5. Use valve only once per action

### Valve Selection Examples:
- V1 when A=B (EQUAL)
- V2 when B>C (HIGH)
- V3 when C=D (EQUAL)
- V3 when C<D (LOW)
- V2 when B<C (LOW)

### Delta Application Rules:
- For EQUAL comparisons, apply [0, 0, 0, 0] delta
- For HIGH/Low comparisons, use rule table's HIGH/Low delta
- Ensure identical comparison cases use the same delta vector across all valve openings
- DO NOT assume EQUAL cases follow HIGH/LOW patterns; always use exact delta from rule table

### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Comparison Case Rules
For valve Vx, compare the two assigned tanks (e.g., V1 compares A vs B). Use HIGH, EQUAL, or LOW based on pre-action values.

### Delta Application
Apply delta vector only to the two tanks assigned to the valve. Other tanks remain unchanged.

1. For EQUAL comparisons (left = right), apply [0, 0, 0, 0] delta
2. For HIGH comparisons (left > right), use the rule table's HIGH delta
3. For LOW comparisons (left < right), use the rule table's LOW delta
4. Ensure identical comparison cases use the same delta vector across all valve openings

⚠️ DO NOT: Change delta vectors for the same comparison case across different valve openings. This causes inconsistent transitions and fails to reach goal states.
