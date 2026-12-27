---
name: state-prediction-tk08-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H01 establishes the following rules for valve changes:  
- **V1 (A/B):**  
  - **LOW (A < B):** Δ = [0, -1, 0, +1] (e.g., [3,4,4,5] → [3,3,4,6]).  
  - **EQUAL (A = B):** Δ = [ +1, -1, -1, 0 ] (e.g., [3,3,4,6] → [4,2,3,6]).  
- **V2 (B/C):**  
  - **HIGH (B > C):** Δ = [0, +1, -1, 0] (e.g., [3,3,2,7] → [2,4,1,7]).  
- **V3 (C/D):**  
  - **LOW (C < D):** Δ = [0, 0, -1, +1] (e.g., [4,2,3,6] → [3,3,2,7]).  

**Applicability:**  
- These rules are derived from the trajectory's steps, where each valve's action and comparison case directly determine the delta vector.  
- **Unresolved cases:**  
  - V1's **HIGH (A > B)** case is not tested in the trajectory.  
  - V2's **LOW (B < C)** and **EQUAL (B = C)** cases are untested.  
  - V3's **HIGH (C > D)** case is untested.  

**Evidence:**  
- The trajectory confirms the rules for V1 (LOW, EQUAL), V2 (HIGH), and V3 (LOW).  
- No contradictions in the steps, but untested scenarios (e.g., V1 HIGH) remain possible.  

**Conclusion:**  
The rules are supported by the trajectory's steps, but other comparison cases for valves are not validated. Future steps with untested scenarios may refine or contradict these rules.
