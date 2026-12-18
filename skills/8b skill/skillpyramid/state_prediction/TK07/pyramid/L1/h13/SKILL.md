---
name: state-prediction-tk07-h13
description: |
  Skill: Valve Rule Inference from Trajectory Observations using shared delta application
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**  
- **V1 (A & B):**  
  - **Comparison HIGH (B > A):** Delta vector `[+1, -1, 0, 0]` (from step 6).  
  - **Comparison LOW (A > B):** Not observed in the provided data.  
  - **Comparison EQUAL (A = B):** Not observed in the provided data.  

- **V2 (B & C):**  
  - **Comparison HIGH (B > C):** Delta vector `[0, 0, -1, 0]` (from step 2).  
  - **Comparison LOW (C > B):** Not observed in the provided data.  
  - **Comparison EQUAL (B = C):** Not observed in the provided data.  

- **V3 (C & D):**  
  - **Comparison EQUAL (C = D):** Delta vector `[0, +1, +1, 0]` (from step 1).  
  - **Comparison HIGH (C > D):** Delta vector `[0, +1, 0, 0]` (from step 3) and `[1, -1, +1, 0]` (from step 4). **Inconsistency detected**—same comparison case yields different deltas.  
  - **Comparison LOW (D > C):** Not observed in the provided data.  

**Unresolved Cases:**  
- **V3 HIGH Case:** Delta vectors vary between `[0, +1, 0, 0]` and `[1, -1, +1, 0]`, suggesting potential missing data or non-fixed rules.  
- **V1 and V2 LOW/EQUAL Cases:** No observations to infer rules, leaving these cases untested.  

**Observations:**  
- The trajectory confirms that **V3's EQUAL case** uses `[0, +1, +1, 0]`, and **V2's HIGH case** uses `[0, 0, -1, 0]`.  
- **Step 4** and **Step 5** for V3 show conflicting deltas for the same comparison case, indicating possible errors in the data or unaccounted variables.  
- **Step 6** for V1 demonstrates a delta of `[0, -1, 0, 0]` for HIGH, but earlier steps (e.g., step 5) show a different pattern, highlighting inconsistency.  

**Conclusion:**  
The provided trajectory supports rules for specific valve-comparison pairs but contains unresolved inconsistencies. Future tasks should prioritize testing the observed rules (V2 HIGH, V3 EQUAL) while acknowledging the ambiguity in V3 HIGH and V1 LOW/EQUAL cases.

[reuse skill: valve-delta-application | when: valve-comparison-case determined | provides: delta vector application]
