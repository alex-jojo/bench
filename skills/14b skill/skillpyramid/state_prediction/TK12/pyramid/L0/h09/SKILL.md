---
name: state-prediction-tk12-h09
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**  
1. **V2 (B-C comparison):**  
   - **LOW (B < C):** Apply `[0, 0, +1, -1]` (B/C unchanged, C+1, D-1).  
   - *Supported by trajectory H09 steps 1,5,6,7,8.*  

2. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Apply `[-1, 0, +1, -1]` (A-1, B/C/D unchanged, C+1, D-1).  
   - *Supported by H09 steps 2,3.*  

3. **V3 (C-D comparison):**  
   - **HIGH (C > D):** Apply `[0, +1, -1, 0]` (B+1, C-1, D unchanged).  
   - *Supported by H09 step 4.*  

**Unresolved Cases:**  
- **V2** (B-C: HIGH or EQUAL) and **V1** (A-B: EQUAL or LOW) and **V3** (C-D: EQUAL or LOW) have no observed effects.  
- **No evidence** rules out alternative effects for these untested cases.  

**Application:**  
Use the above rules when the pre-opening comparison matches the observed condition (e.g., V2 with B < C). For untested cases, avoid assumptions and treat as unknown.  

**Trajectory Evidence:**  
- H09 confirms the rules for the tested scenarios.  
- No conflicts detected in the provided trajectory.
