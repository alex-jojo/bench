---
name: state-prediction-tk10-h15
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H15**, the following rules govern valve effects:  

- **V1 (A & B):**  
  - **If A > B (HIGH):**  
    - A +1, B 0, C -1, D +1.  
  - **Unverified:** No data for A = B (EQUAL) or A < B (LOW).  

- **V2 (B & C):**  
  - **If B > C (HIGH):**  
    - A +1, B -1, C 0, D -1.  
  - **If B = C (EQUAL):**  
    - A 0, B 0, C 0, D +1.  
  - **Unverified:** No data for B < C (LOW).  

- **V3 (C & D):**  
  - **If C < D (LOW):**  
    - C 0, D -1.  
  - **Unverified:** No data for C ≥ D.  

**Supported Rules:**  
- V1's HIGH case (A > B) consistently increases A, decreases C, and increases D.  
- V2's HIGH case (B > C) increases A and decreases B/D; EQUAL case (B = C) increases D.  
- V3's LOW case (C < D) decreases D.  

**Unverified Cases:**  
- V1's EQUAL/LOW comparisons.  
- V2's LOW case (B < C).  
- V3's ≥ D comparisons.  

**Evidence:**  
- Step 1-3 (V1): A > B → A+1, C-1, D+1.  
- Step 4 (V2): B > C → A+1, B-1, D-1.  
- Step 7 (V2): B = C → D+1.  
- Step 8 (V3): C < D → D-1.  

**Conclusion:**  
The rules are validated for specific comparison states in H15, but other cases remain untested. Future tasks must account for potential ambiguity in unobserved scenarios.
