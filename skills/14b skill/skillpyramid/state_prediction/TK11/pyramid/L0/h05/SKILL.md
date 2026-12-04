---
name: state-prediction-tk11-h05
description: |
  Skill: V1 Behavior Based on A-B Comparison
---

```markdown
### Skill: V1 Behavior Based on A-B Comparison

**Supported Rules:**
- When **A and B are EQUAL**, opening **V1** transfers water from A to B: A decreases by 1, B increases by 1.
- When **A is LOW** (A < B), opening **V1** transfers water from B to A: A increases by 1, B decreases by 1.

**Applicability:**
- These rules apply to **V1** when comparing tanks A and B.
- Observed in trajectory **H05**: 
  - Step 1: EQUAL → [8,8,3,7] → [7,9,3,7].
  - Step 3: LOW (A=7 < B=9) → [7,9,3,6] → [8,8,3,6].

**Unresolved Cases:**
- **V2 and V3** behavior is inconclusive due to inconsistent or conflicting changes in the provided trajectory (e.g., D tank changes in Step 2 despite V2 affecting only B and C).
- **V3** in Step 4 shows no change despite C < D (LOW), which may indicate a rule not tested or an input error.

**Evidence:**
- Trajectory H05 confirms V1's behavior in EQUAL and LOW scenarios.
- No evidence rules out other possibilities for V2/V3 due to ambiguous data.
```
