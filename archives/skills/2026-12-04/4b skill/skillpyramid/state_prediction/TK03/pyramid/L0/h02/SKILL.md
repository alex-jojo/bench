---
name: state-prediction-tk03-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H02, the following rules are supported:  

1. **V1 (A/B):**  
   - **EQUAL (A = B):** A increases by +1, B decreases by -1.  
   - **HIGH (A > B):** A increases by +1, B remains unchanged (0).  

2. **V2 (B/C):**  
   - **LOW (B < C):** B decreases by -1, C increases by +1.  

3. **V3 (C/D):**  
   - **HIGH (C > D):** C decreases by -1, D remains unchanged (0).  

**Unresolved Cases:**  
- **V1 (A < B):** No evidence; possible changes not determined.  
- **V2 (B = C or B > C):** No evidence; possible changes not determined.  
- **V3 (C = D or C < D):** No evidence; possible changes not determined.  

**Evidence:**  
- Trajectory H02 confirms V1’s behavior in EQUAL and HIGH cases, V2 in LOW, and V3 in HIGH.  
- All changes occur simultaneously, and tank levels are clamped to ≥0.  

**Note:** Single examples cannot establish universal rules; other cases remain untested.
