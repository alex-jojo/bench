---
name: state-prediction-tk07-h05
description: |
  Skill: Valve Action and Level Change Rules from Trajectory H05
---

### Skill: Valve Action and Level Change Rules from Trajectory H05

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - If **EQUAL** (A = B), apply `[+1, +1, 0, 0]` (A and B increase by 1).  
   - *Evidence:* Step 1 of H05: `[2,2,2,5]` → `[3,3,2,4]`.

2. **V2 (B-C comparison):**  
   - If **HIGH** (B > C), apply `[0, 0, -1, 0]` (C decreases by 1).  
   - *Evidence:* Steps 2 and 4 of H05:  
     - Step 2: `[3,3,2,4]` → `[3,3,1,4]` (C = 2 → 1).  
     - Step 4: `[3,2,1,4]` → `[3,2,0,4]` (C = 1 → 0).

3. **V3 (C-D comparison):**  
   - If **LOW** (C < D), apply `[0, -1, 0, 0]` (B decreases by 1).  
   - *Evidence:* Step 3 of H05: `[3,3,1,4]` → `[3,2,1,4]` (B = 3 → 2).

**Unresolved Cases:**  
- No evidence for **V1** when A > B or A < B.  
- No evidence for **V2** when B = C or B < C.  
- No evidence for **V3** when C = D or C > D.  

**Limitations:**  
- Rules are specific to observed comparison cases in H05.  
- Other scenarios (e.g., V3 affecting C/D directly) are untested.  

**Trajectory ID:** H05.  
**Conclusion:** Apply observed deltas for the tested comparison cases, but avoid generalizing beyond them.
