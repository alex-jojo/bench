---
name: state-prediction-tk02-h08
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A and B):** If A < B (LOW), A increases by 1. If A > B (HIGH), A decreases by 1. If equal, no change.
- **V2 (B and C):** If B < C (LOW), B increases by 1. If B > C (HIGH), B decreases by 1. If equal, no change.
- **V3 (C and D):** If C > D (HIGH), C increases by 1. If C < D (LOW), D increases by 1. If equal, no change.

**Applicability:**
- The rules are derived from trajectories where valve effects are explicitly observed (e.g., V3 increasing C when C > D, V1 increasing A when A < B).
- **Unresolved Cases:** The third step in the trajectory shows D increasing by 1 when V2 is opened (B=7, C=11), which contradicts the rule that only B and C should change. This suggests a potential error in the trajectory or unaccounted interactions.

**Tested Possibilities:**
- The rules hold for V1, V2, and V3 in cases where the comparison is LOW or HIGH.
- **Unverified Possibility:** When comparisons are EQUAL, the changes are not specified in the trajectory, so no conclusion can be drawn.

**Citations:**
- Trajectory ID: H08
- Observations: Steps 2 (V3), 4 (V1), and 6 (V2) confirm the rules for HIGH/LOW comparisons. Step 3 (V2) shows an inconsistency with D changing, which may indicate a data error or untested edge case.
```
