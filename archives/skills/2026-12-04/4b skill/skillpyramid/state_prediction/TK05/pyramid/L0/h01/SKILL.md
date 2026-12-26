---
name: state-prediction-tk05-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H01, the following rules are supported:  

1. **Valve V1 (A and B):**  
   - **Comparison HIGH (A > B):** A decreases by 1, B increases by 1.  
   - **Comparison EQUAL or LOW (A = B or A < B):** A decreases by 1, B remains unchanged.  

2. **Valve V2 (B and C):**  
   - **Comparison HIGH (B > C):** C increases by 1, B remains unchanged.  

3. **Valve V3 (C and D):**  
   - **Comparison LOW (C < D):** No change to C or D.  

**Unverified Cases:**  
- For V2, when the comparison is EQUAL (B = C) or HIGH (B > C) in other scenarios.  
- For V3, when the comparison is HIGH (C > D) or EQUAL (C = D).  

**Evidence:**  
- Step 1 (V2, HIGH): C increases by 1.  
- Step 2 (V1, HIGH): A-1, B+1.  
- Step 4 (V1, EQUAL): A-1, B unchanged.  
- Step 5 (V1, LOW): A-1, B unchanged.  
- Step 3 (V3, LOW): No change.  

**Unresolved Cases:**  
- The effect of V2 when B = C or B < C.  
- The effect of V3 when C = D or C > D.  

**Note:** The observed rules apply only to the comparisons explicitly tested in the trajectory. Other cases remain untested and require further evidence.
