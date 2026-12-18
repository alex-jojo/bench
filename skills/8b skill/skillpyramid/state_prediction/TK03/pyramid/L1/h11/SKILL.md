---
name: state-prediction-tk03-h11
description: |
  Skill: Valve Rule Inference from Trajectory H11 with delta vector reuse
---

### Skill: Valve Rule Inference from Trajectory H11

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** [reuse skill: valve-delta-vector-application | when: V1 LOW]  
    *Example:* Step 4 (before [2,5,4,8] → after [2,6,4,7]).  
  - *Unresolved:* No data for HIGH (A > B) or EQUAL (A = B).  

- **V2 (B-C):**  
  - **EQUAL (B = C):** [reuse skill: valve-delta-vector-application | when: V2 EQUAL]  
    *Example:* Step 1 (before [4,4,4,7] → after [3,4,3,7]).  
  - **HIGH (B > C):** [reuse skill: valve-delta-vector-application | when: V2 HIGH]  
    *Example:* Step 2 (before [3,4,3,7] → after [3,4,3,8]).  
  - *Unresolved:* No data for LOW (B < C).  

- **V3 (C-D):**  
  - **LOW (C < D):** [reuse skill: valve-delta-vector-application | when: V3 LOW]  
    *Example:* Step 3 (before [3,4,3,8] → after [2,5,4,8]).  
  - *Unresolved:* No data for HIGH (C > D) or EQUAL (C = D).  

**Key Observations:**  
- Rules are derived from observed cases in trajectory H11.  
- **Untested Possibilities:**  
  - V1's HIGH/EQUAL cases.  
  - V2's LOW case.  
  - V3's HIGH/EQUAL cases.  
- **Rules Ruled Out:**  
  - No evidence supports alternative delta patterns for these cases.  
- **Note:** The episode failed (reward 0), but individual steps may still contain valid rule applications.  

**Applicability:**  
Use these rules for comparison cases explicitly observed in the trajectory. For untested cases, predictions require further experimentation.
