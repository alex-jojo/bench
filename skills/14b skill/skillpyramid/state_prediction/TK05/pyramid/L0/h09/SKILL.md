---
name: state-prediction-tk05-h09
description: |
  Skill: Valve Action Rules from Trajectory H09
---

### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** `[-1, +1, 0, +1]` (e.g., step 3: [10,8,8,10] → [8,9,9,11]).  
   - **LOW (A < B):** `[-1, 0, +1, 0]` (e.g., steps 4–5: [9,8,9,10] → [6,9,11,11]).  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** `[-1, 0, +1, -1]` (e.g., step 1: [10,8,8,10] → [9,8,9,9]).  
   - **LOW (B < C):** `[+1, 0, +1, 0]` (e.g., steps 7–8: [7,9,12,12] → [8,9,13,12]).  

3. **V3 (C-D):**  
   - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., step 2: [9,8,9,9] → [9,8,9,10]).  

**Unresolved Cases:**  
- **V2 (B-C):** No evidence for **HIGH (B > C)**.  
- **V3 (C-D):** No evidence for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- **H09** confirms the above rules via steps 1–8.  
- All changes respect non-negative levels (e.g., no negative values in final state [8,9,13,12]).  

**Application Guidance:**  
Use the tested rules for V1/V2/V3 in their respective comparison cases. Avoid assuming behavior for untested scenarios (e.g., V2 in HIGH, V3 in LOW/HIGH).
