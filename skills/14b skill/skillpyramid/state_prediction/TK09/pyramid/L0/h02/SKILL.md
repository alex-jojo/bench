---
name: state-prediction-tk09-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**
1. **V3 (C-D comparison):**  
   - **EQUAL (C = D):** Delta `[-1, -1, +1, 0]` (observed in step 1 of H02).  
   - **HIGH (C > D):** Delta `[0, 0, +1, 0]` (observed in steps 2–3 of H02).  

2. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Delta `[0, -1, +1, +1]` (observed in step 4 of H02).  

3. **V2 (B-C comparison):**  
   - **LOW (B < C):** Delta `[0, 0, 0, +1]` (observed in step 6 of H02).  

**Unresolved Cases:**  
- V3's **LOW (C < D)** case.  
- V1's **EQUAL (A = B)** or **LOW (A < B)** cases.  
- V2's **EQUAL (B = C)** or **HIGH (B > C)** cases.  

**Observations from H02:**  
- V3's EQUAL and HIGH deltas are confirmed.  
- V1's HIGH delta is confirmed when A > B.  
- V2's LOW delta is confirmed when B < C.  

**Limitations:**  
- No evidence rules out alternative deltas for untested cases (e.g., V3 LOW, V1 EQUAL/LOW, V2 EQUAL/HIGH).  
- A single trajectory cannot establish universal rules; further testing is required for unresolved cases.
