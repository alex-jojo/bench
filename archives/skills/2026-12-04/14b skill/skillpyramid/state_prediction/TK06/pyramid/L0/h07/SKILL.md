---
name: state-prediction-tk06-h07
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H07:**
1. **V1 (A vs. B):**
   - **EQUAL**: `[A, B, C, D]` → `[0, -1, -1, 0]` (Step 1: A=B=2 → B/C -1).
   - **HIGH (A > B)**: `[+1, 0, -1, +1]` (Step 3: A=3, B=1 → A+1, C-1, D+1).

2. **V2 (B vs. C):**
   - **EQUAL**: `[+1, 0, 0, 0]` (Step 2: B=C=1 → A+1).
   - **HIGH (B > C)**: `[0, 0, +1, -1]` (Step 5: B=2, C=0 → C+1, D-1).

3. **V3 (C vs. D):**
   - **LOW (C < D)**: `[0, +1, 0, -1]` (Steps 4 and 6: C=0/1, D=8/6 → B+1, D-1).

**Untested Possibilities:**
- **V1 (A < B)**: No observed changes for this case.
- **V2 (B < C)**: No observed changes for this case.
- **V3 (C = D or C > D)**: No observed changes for these cases.

**Applicability:**  
The rules apply to the comparison states explicitly observed in H07. Unobserved cases (e.g., V1 when A < B) remain unresolved and require further testing. The trajectory confirms specific valve behaviors but does not rule out alternative explanations for untested scenarios.
