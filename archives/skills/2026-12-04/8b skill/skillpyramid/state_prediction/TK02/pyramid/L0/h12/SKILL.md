---
name: state-prediction-tk02-h12
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons
---

```markdown
## Skill: Valve Effect Rules Based on Tank Comparisons

### Supported Rules
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **LOW (A < B):** A increases by 1, B remains unchanged.
   - **EQUAL (A == B):** No change to A or B.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.
   - **LOW (B < C):** C decreases by 1, B remains unchanged.
   - **EQUAL (B == C):** C increases by 1, B remains unchanged.

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.
   - **LOW (C < D):** C decreases by 1, D remains unchanged.
   - **EQUAL (C == D):** No change to C or D.

### Applicability
These rules are derived from observed changes in the trajectory `H12`:
- **V1** effects: Steps 1 and 5 show A changes based on comparison.
- **V2** effect: Step 4 shows C increases when B == C.
- **V3** effects: Steps 2 and 3 show C decreases when C < D.

### Unresolved Cases
- **V2** behavior when **B < C** (LOW) may not always result in C decreasing by 1 if other constraints (e.g., tank limits) apply, but this is not tested in the provided data.
- **V3** behavior when **C > D** (HIGH) is untested, as no such case appears in the trajectory.

### Evidence
- **Trajectory H12** confirms the rules for V1 (steps 1, 5), V2 (step 4), and V3 (steps 2, 3). 
- No evidence rules out these rules for the observed cases.
```
