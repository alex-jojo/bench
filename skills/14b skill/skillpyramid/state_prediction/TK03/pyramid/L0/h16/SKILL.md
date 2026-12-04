---
name: state-prediction-tk03-h16
description: |
  Skill: Valve Effect Patterns from Trajectory H16
---

```markdown
### Skill: Valve Effect Patterns from Trajectory H16

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **LOW (C < D):** Increases C by +1 (Step 1: [10,7,8,9] → [9,8,9,9]).
   - **EQUAL (C = D):** Decreases C by -1 (Step 2: [9,8,9,9] → [8,8,8,9]).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** Decreases A by -1 and C by -1 (Step 3: [8,8,8,9] → [7,8,7,9]).
   - **HIGH (B > C):** Increases D by +1 (Step 4: [7,8,7,9] → [7,8,7,10]).

**Unresolved Cases:**
- **V3 (HIGH, C > D):** No observed effect in H16. Could involve other tank changes (e.g., D).
- **V1 (A-B comparison):** Not tested in H16. Effects unknown.

**Constraints:**
- Changes are deterministic per valve/comparison state.
- Unobserved cases remain speculative (e.g., V3's HIGH state).
```

**Evidence:**
- Trajectory H16 Steps 1–4 confirm the above rules for V2 and V3.
- No conflicting data in the provided steps.
