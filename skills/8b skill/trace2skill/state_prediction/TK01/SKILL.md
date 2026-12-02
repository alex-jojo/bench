# Complete skill directory

## File SKILL.md

---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment Rules
V1 connects A and B
V2 connects B and C
V3 connects C and D
Always verify valve assignments before applying changes

### Valve Effect Rules
For each valve:
- **V1 (A-B)**: If A > B (HIGH), decrease A and increase B; if A < B (LOW), increase A and decrease B; if equal (EQUAL), no change.
- **V2 (B-C)**: If B > C (HIGH), decrease B and increase C; if B < C (LOW), increase B and decrease C; if equal (EQUAL), no change.
- **V3 (C-D)**: If C > D (HIGH), decrease C and increase D; if C < D (LOW), increase C and decrease D; if equal (EQUAL), no change.

### Priority & Consistency
1. Always apply valve effects based on the comparison of its connected tanks.
2. Prioritize valves that directly affect target tanks (e.g., V3 for D).
3. Verify all valve effects happen simultaneously and respect zero-bound limits.

### Valve Sequencing Strategy
When comparisons remain consistent:
1. Reopen same valve for incremental adjustments
2. Alternate valves to address adjacent tanks (V1 → V2 → V3)
3. Prioritize valves with most imbalanced comparisons

Example: If A > B (HIGH) and B < C (LOW), open V1 then V2 for systematic progress.

- [transition-rule-evidence](references/transition-rule-evidence.md)

- [valve-prioritization](references/valve-prioritization.md)


## File references/transition-rule-evidence.md

---
# Transition Rule Evidence

## Valve Behavior by Comparison
- **V1 (A/B)**: If A < B → +1 A, -1 B; if A > B → -1 A, +1 B; if equal → no change.
- **V2 (B/C)**: If B < C → +1 B, -1 C; if B > C → -1 B, +1 C; if equal → no change.
- **V3 (C/D)**: If C < D → +1 C, -1 D; if C > D → -1 C, +1 D; if equal → no change.

## Validation Examples
- B=7, C=8 (B < C) → V2 → B=6, C=9
- D=5, target=6 → V3 required for direct increment
---

## File references/valve-prioritization.md

---
# Valve Prioritization Strategies

## Tank Gap Analysis
1. Calculate target gaps: (Goal - Current) for all tanks.
2. Select valves connecting tanks with largest positive gaps (need to increase) or most negative gaps (need to decrease).

## Budget Efficiency
- Use valves that address multiple gaps (e.g., V2 affects B and C).
- Avoid actions that don't reduce the total gap sum.

## Example
If D=5 (target=6) and other tanks are met, prioritize V3 over V1 (which affects A/B).
---

