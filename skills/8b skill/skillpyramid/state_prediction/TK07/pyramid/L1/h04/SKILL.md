---
name: state-prediction-tk07-h04
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reuse
---

### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **V1 (A-B):**  
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *Example:* Trajectory H04, step 1 (A=8, B=6 → [8,5,8,3]).  
  - **LOW (A < B):** Unobserved.  
  - **EQUAL (A = B):** Unobserved.  

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [-1, +1, -1, 0]  
    *Example:* Trajectory H04, step 2 (B=5, C=8 → [7,6,7,3]).  
  - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
    *Example:* Trajectory H04, step 8 (B=7, C=6 → [5,7,5,3]).  
  - **EQUAL (B = C):** Unobserved.  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [+1, -1, +1, 0]  
    *Example:* Trajectory H04, step 4 (C=8, D=3 → [8,4,9,3]).  
  - **LOW (C < D):** Unobserved.  
  - **EQUAL (C = D):** Unobserved.  

**Applicability:**  
- All deltas are applied **simultaneously to all four tanks** (A, B, C, D) in the order [A, B, C, D].  
- **Zeroing:** If any tank’s level drops below zero after applying Δ, it is set to zero.  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves are **not observed** in the trajectory.  
- **LOW comparisons for V1** and **LOW/HIGH for V3** remain untested.  

**Key Observations:**  
- The trajectory confirms that **valve actions depend strictly on the comparison of their assigned tanks** (e.g., V2 depends on B vs. C).  
- **Delta vectors are fixed per valve and comparison case**, even if the change affects non-connected tanks (e.g., V1’s HIGH case increases C).  
- **No evidence** supports EQUAL comparisons for any valve, so rules for these cases cannot be inferred.  

**Note:** This skill applies only to the observed trajectory (H04) and does not generalize to untested scenarios.

[reuse skill: valve-delta-application | when: valve action specified | provides: delta vector application]
