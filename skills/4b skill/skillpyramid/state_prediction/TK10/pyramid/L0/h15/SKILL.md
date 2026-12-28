---
name: state-prediction-tk10-h15
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H15 establishes the following rules for valve changes:  
- **V1 (A/B):**  
  - **HIGH (A > B):** Delta [1, 0, -1, 1] (e.g., [4,2,4,3] → [5,2,3,4]).  
  - **EQUAL (A = B):** No evidence.  
  - **LOW (A < B):** No evidence.  

- **V2 (B/C):**  
  - **HIGH (B > C):** Delta [1, -1, 0, -1] (e.g., [7,2,1,6] → [8,1,1,5]).  
  - **EQUAL (B = C):** Delta [0, 0, 0, 1] (e.g., [10,0,0,5] → [10,0,0,6]).  
  - **LOW (B < C):** No evidence.  

- **V3 (C/D):**  
  - **LOW (C < D):** Delta [0, 0, 0, -1] (e.g., [10,0,0,6] → [10,0,0,5]).  
  - **EQUAL (C = D):** No evidence.  
  - **HIGH (C > D):** No evidence.  

**Unresolved Cases:**  
- V1's EQUAL/LOW and V2's LOW, V3's EQUAL/HIGH remain untested.  
- The trajectory does not provide examples for these, so rules cannot be inferred.  

**Evidence:**  
- Steps 1–3 (V1 HIGH), 4–5 (V2 HIGH), 7–8 (V2 EQUAL, V3 LOW) confirm the above rules.  
- No contradictions in observed outcomes.  

**Conclusion:**  
The rules for HIGH and EQUAL cases in V2 and V3 are validated by the trajectory. Other cases require additional data.
