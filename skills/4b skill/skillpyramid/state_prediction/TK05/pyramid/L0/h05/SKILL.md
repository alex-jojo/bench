---
name: state-prediction-tk05-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H05, the following rules are supported:  

1. **V1 (A/B):**  
   - **HIGH (A > B):** A decreases by 1, B increases by 1.  
   - **Unverified:** EQUAL or LOW cases not observed.  

2. **V3 (C/D):**  
   - **LOW (C < D):** C and D each increase by 1.  
   - **Unverified:** HIGH or EQUAL cases not observed.  

3. **V2 (B/C):**  
   - **LOW (B < C):** C increases by 1, B remains unchanged.  
   - **Unverified:** HIGH or EQUAL cases not observed.  

**Unresolved Cases:**  
- For all valves, comparisons other than the ones explicitly tested (e.g., EQUAL, HIGH) remain untested.  
- The skill does not confirm or deny changes for these scenarios, as no evidence exists in the provided trajectory.  

**Evidence:**  
- Step 1 (V1, HIGH): [5,2,2,10] → [4,3,2,11].  
- Step 2 (V3, LOW): [4,3,2,11] → [4,2,3,12].  
- Step 3 (V3, LOW): [4,2,3,12] → [4,1,4,13].  
- Step 4 (V2, LOW): [4,1,4,13] → [5,1,5,13].  

**Note:** The skill is provisional and does not generalize beyond the observed cases.
