---
name: state-prediction-tk03-h11
description: |
  Skill: Valve Action Effects Based on Trajectory H11
---

### Skill: Valve Action Effects Based on Trajectory H11

**Observed Rules:**
- **V2 (B-C comparison):**  
  - **EQUAL (B=C):** Delta `[-1, 0, -1, 0]` (A-1, B=0, C-1, D=0).  
  - **HIGH (B>C):** Delta `[0, 0, 0, +1]` (D+1, others unchanged).  

- **V3 (C-D comparison):**  
  - **LOW (C<D):** Delta `[-1, +1, +1, 0]` (A-1, B+1, C+1, D=0).  

- **V1 (A-B comparison):**  
  - **LOW (A<B):** Delta `[0, +1, 0, -1]` (B+1, D-1, others unchanged).  

**Evidence:**  
- Trajectory H11 confirms these deltas for the specified comparison cases.  
- For example, when V2 was opened with B=C (EQUAL), A and C decreased by 1 (step 1). When V2 was opened with B>C (HIGH), D increased by 1 (step 2).  

**Unresolved Cases:**  
- **V1 (HIGH, EQUAL):** No observed data.  
- **V2 (LOW):** No observed data.  
- **V3 (HIGH, EQUAL):** No observed data.  

**Conclusion:**  
These rules apply to the observed conditions in H11. Other scenarios (e.g., V1 with A>B, V2 with C>B) remain untested and could have different outcomes.
