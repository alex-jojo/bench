---
name: state-prediction-tk07-h18
description: |
  Skill: Valve Delta Rules for [A,B,C,D] Tanks
---

```markdown
## Skill: Valve Delta Rules for [A,B,C,D] Tanks

### Supported Rules
1. **V1 (A,B):**
   - **EQUAL (A=B):** Delta [1, 1, 0, -1]
   - **HIGH (A>B):** Delta [0, -1, 1, 0]

2. **V3 (C,D):**
   - **HIGH (C>D):** Delta [0, -1, 1, 0]

3. **V2 (B,C):**
   - **LOW (B<C):** Delta [0, 1, -1, 0]

### Applicability
- **V1** is triggered when comparing A and B. Delta applies to all tanks, but only A and B are directly affected by the comparison.
- **V3** is triggered when comparing C and D. Delta applies to all tanks, but only C and D are directly affected by the comparison.
- **V2** is triggered when comparing B and C. Delta applies to all tanks, but only B and C are directly affected by the comparison.

### Unresolved Cases
- **V3's HIGH case** causes a delta of [0, -1, 1, 0], which affects B (not assigned to V3), but this is consistent with the trajectory's observed changes.
- **V1's EQUAL case** causes a delta of [1, 1, 0, -1], which affects D (not assigned to V1), but this is consistent with the trajectory's observed changes.

### Evidence
- **Trajectory H18** confirms the delta vectors for V1, V3, and V2 in their respective comparison cases.
- **Unverified**: The delta for V3 in HIGH case might also affect B, but this is supported by the trajectory's steps.
```
