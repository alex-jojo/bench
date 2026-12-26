# Complete skill directory

## File SKILL.md

---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Connection Rules
| Valve | Connected Tanks |
|-------|----------------|
| V1    | A, B           |
| V2    | B, C           |
| V3    | C, D           |

**Key**: Valves only modify tanks in their connection list. Always verify pre-action comparisons for connected tanks before applying changes.

### Valve Adjustment Rules

For each valve:
1. **V1 (A-B)**: If A > B → A-1, B+1; if A < B → A+1, B unchanged; if equal → no change.
2. **V2 (B-C)**: If B > C → B-1, C+1; if B < C → B+1, C unchanged; if equal → no change.
3. **V3 (C-D)**: If C > D → C-1, D+1; if C < D → C+1, D unchanged; if equal → no change.

**Key Constraint**: Valves only affect their directly connected tanks. All level changes occur simultaneously, with levels clamped to ≥0.

### Prioritization & Validation
- Prioritize valves connected to tanks in the goal state (e.g., V2 for B/C)
- Use repeated valve openings for incremental adjustments
- Validate all changes against pre-action comparisons
- Clamp negative levels to zero after all updates
- Monitor indirect impacts on unrelated tanks (e.g., V3 may affect B)

### Workflow Steps
1. Analyze pre-action comparisons (A-B, B-C, C-D)
2. Apply valve changes based on HIGH/EQUAL/LOW states
3. Simulate all changes simultaneously
4. Clamp values ≥0
5. Re-evaluate comparisons for subsequent steps

- [valve-sequence-patterns](references/valve-sequence-patterns.md)


## File references/valve-sequence-patterns.md

## Balancing Sequences
For tank chains (A-B-C-D):
1. Open V2 (B-C) first to align B and C
2. Then open V3 (C-D) to balance C and D
3. Finally, address A-B with V1 if needed

### Edge Case Handling
- If a valve's tanks are equal (EQUAL), apply 0 Δ
- If a tank would drop below 0, set to 0 after all Δs

### Debugging Tip
When uncertain, recheck the valve's assigned tanks and their pre-action comparison state.

