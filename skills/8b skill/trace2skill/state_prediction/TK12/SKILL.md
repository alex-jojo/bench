# Complete skill directory

## File SKILL.md

---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

### Comparison Case Calculation
1. For the valve's assigned tanks (e.g., C/D for V3), compare left vs right levels:
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
2. Use this case to select the correct delta vector from rules[action][comparison_case].

### Delta Application Constraints
- Apply changes **only** to tanks directly connected by the valve (e.g., V3 modifies C and D only)
- Verify delta vectors match the valve's assigned tanks
- Use this table to cross-check:

| Valve | Affected Tanks |
|-------|----------------|
| V1    | A, B           |
| V2    | B, C           |
| V3    | C, D           |

### Valve Operation Workflow
1. **Identify the valve**: Determine which valve (V1/V2/V3) is activated. V1 affects A/B, V2 affects B/C, V3 affects C/D.
2. **Compare assigned tanks**: For V1 (A/B), V2 (B/C), V3 (C/D), check if left > right (HIGH), equal (EQUAL), or left < right (LOW) using the before state.
3. **Retrieve delta vector**: Use the rule table (rules[action][comparison_case]) to get the [A,B,C,D] delta changes. Ensure deltas affect only the valve's assigned tanks.
4. **Apply deltas**: Update all four tanks simultaneously with next_state[i] = max(0, before[i] + delta[i]).
5. **Validate**: Confirm single-valve operation, no negative values, and delta alignment with comparison_case. Prioritize valves influencing goal-dependent tanks (e.g., select V2 to raise C when B < C).

### Step-by-step procedure
1. Identify the specified valve (V1/V2/V3)
2. Compare tank pairs: V1=A-B, V2=B-C, V3=C-D
3. Determine comparison_case: HIGH if left > right, EQUAL if equal, LOW if left < right
4. Apply delta vector from rules[action][comparison_case] to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])

- [transition-rule-evidence](references/transition-rule-evidence.md)### Valve Comparison Rules
1. **V1 (A-B)**: Compare A and B. Use delta [-1, 0, +1, 0] if HIGH (A>B), [0, 0, 0, 0] if EQUAL, or [+1, 0, -1, 0] if LOW (A<B).
2. **V2 (B-C)**: Compare B and C. Use delta [0, -1, +1, 0] if HIGH (B>C), [0, 0, +1, 0] if EQUAL, or [0, 0, +1, -1] if LOW (B<C).
3. **V3 (C-D)**: Compare C and D. Use delta [0, 0, -1, +1] if HIGH (C>D), [0, 0, 0, 0] if EQUAL, or [0, 0, +1, -1] if LOW (C<D).


## File references/transition-rule-evidence.md

## Valve Delta Rules

### V1 (A-B)
- HIGH (A>B): Δ = [-1, 0, +1, 0]
- EQUAL (A=B): Δ = [0, 0, 0, 0]
- LOW (A<B): Δ = [+1, 0, -1, 0]

### V2 (B-C)
- HIGH (B>C): Δ = [0, -1, +1, 0]
- EQUAL (B=C): Δ = [0, 0, +1, 0]
- LOW (B<C): Δ = [0, 0, +1, -1]

### V3 (C-D)
- HIGH (C>D): Δ = [0, 0, -1, +1]
- EQUAL (C=D): Δ = [0, 0, 0, 0]
- LOW (C<D): Δ = [0, 0, +1, -1]

