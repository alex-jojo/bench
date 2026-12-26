# Complete skill directory

## File SKILL.md

---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Comparison Cases
- **V1 (A-B)**: Compare A vs B. Use HIGH (A>B), EQUAL (A=B), LOW (A<B)
- **V2 (B-C)**: Compare B vs C. Use HIGH (B>C), EQUAL (B=C), LOW (B<C)
- **V3 (C-D)**: Compare C vs D. Use HIGH (C>D), EQUAL (C=D), LOW (C<D)

### Delta Application Rules
Valve deltas affect all four tanks simultaneously but only modify tanks connected to the active valve. Non-connected tanks default to 0 in delta vectors. Apply updates to [A, B, C, D] in order, ensuring all tanks are modified even if not directly connected.

### Workflow for State Transitions
1. Identify the valve's assigned tanks: V1 (A/B), V2 (B/C), V3 (C/D)
2. Determine comparison_case by comparing the left vs right tank of the valve's pair
3. Apply delta vector from the rule table for the valve and comparison_case
4. Clamp all tank levels to ≥0 after simultaneous updates

### Valve Delta Rules

| Valve | Comparison Case | Delta Vector [A,B,C,D] |
|-------|----------------|------------------------|
| V1    | HIGH           | [-1, +1, 0, 0]         |
| V1    | EQUAL          | [0, 0, 0, 0]           |
| V1    | LOW            | [+1, -1, 0, 0]         |
| V2    | HIGH           | [0, -1, +1, 0]         |
| V2    | EQUAL          | [0, 0, 0, 0]           |
| V2    | LOW            | [0, +1, -1, 0]         |
| V3    | HIGH           | [0, 0, -1, +1]         |
| V3    | EQUAL          | [0, 0, 0, 0]           |
| V3    | LOW            | [0, 0, +1, -1]         |

**Critical Evaluation Steps**:
1. For the selected valve, apply its delta vector to all four tanks (A-D), not just assigned ones
2. Track cumulative delta effects across all steps
3. Verify that non-assigned tanks' levels are not inadvertently altered by valve actions
4. When choosing between valves, compare their full delta impacts on all tanks

### Delta Rule Reference

**Valve Effects by Comparison Case:**
- V1 (A/B): HIGH → [A-1, B+1], EQUAL → [A0, B0], LOW → [A+1, B-1]
- V2 (B/C): HIGH → [B-1, C+1], EQUAL → [B0, C0], LOW → [B+1, C-1]
- V3 (C/D): HIGH → [C-1, D+1], EQUAL → [C0, D0], LOW → [C+1, D-1]

**Validation Step:** After determining comparison_case, cross-check delta vector against the above rules before applying changes.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Delta Rule Evidence

### V2 HIGH Case Correction
When B > C (HIGH), V2 must increase B and decrease C. Example: B=7, C=0 → B=8, C=-1 (clamped to 0). The previous error used [B+1, C0] instead of [B+1, C-1].

### General Pattern
Deltas always adjust connected tanks oppositely in HIGH/LOW cases. EQUAL cases leave both tanks unchanged.

