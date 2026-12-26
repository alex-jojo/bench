---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Tank Assignments
V1: Tanks A and B
V2: Tanks B and C
V3: Tanks C and D

### Comparison Case Determination
For valve X (assigned to tanks Y and Z): compare Y and Z before opening. Use HIGH if Y > Z, EQUAL if Y = Z, and LOW if Y < Z.

### Delta Application Rules
1. Validate valve assignment: deltas only affect the two tanks explicitly assigned to the valve.
2. Determine comparison case: compare left vs right using HIGH/EQUAL/LOW rules.
3. Fetch delta from rule table for the valve and comparison case.
4. Apply delta vector to all four tanks [A, B, C, D] simultaneously.
5. Clamp values: set all tanks to max(0, value) after updates.

### Delta Rules:
- **V1 (A/B)**: If A < B → delta [0, +1], else delta [0, 0]
- **V2 (B/C)**: If B < C → delta [+1, 0], else delta [0, 0]
- **V3 (C/D)**: If C < D → delta [0, 0], else delta [0, +1]
Always apply deltas simultaneously to all tanks.

### Example Patterns:
- **EQUAL case**: V1 reduces A by 1 when A=B.
- **LOW case**: V3 increases A by 1 when A < B.
- **HIGH case**: V2 raises C by 1 when C > B.

### Key Strategies
1. **Prioritize Goal Tanks**: Focus on valves directly affecting tanks in the target state.
2. **Sequential Applications**: Use multiple valve steps incrementally to refine states.
3. **Multi-Tank Effects**: Recognize valves influence multiple tanks; time their use strategically.

### Validation Checklist
- [ ] Identify the specified valve
- [ ] Determine comparison case from before state
- [ ] Apply delta vector to all four tanks
- [ ] Clamp negative values to zero
- [ ] Verify results align with observed transitions
