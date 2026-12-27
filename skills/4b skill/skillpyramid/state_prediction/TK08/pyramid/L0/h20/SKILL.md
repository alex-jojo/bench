---
name: state-prediction-tk08-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory demonstrates the following rules for valve actions when the comparison case is **HIGH** (left tank > right tank):  

1. **V1 (A/B):**  
   - **Comparison_case:** HIGH (B > A).  
   - **Delta:** [0, -1, 0, 0].  
   - **Applicability:** Activated when B > A (e.g., [7,10,4,6] → [7,9,4,6]).  

2. **V2 (B/C):**  
   - **Comparison_case:** HIGH (B > C).  
   - **Delta:** [0, +1, -1, 0].  
   - **Applicability:** Activated when B > C (e.g., [9,8,6,5] → [8,9,5,5]).  

3. **V3 (C/D):**  
   - **Comparison_case:** HIGH (D > C).  
   - **Delta:** [0, 0, -1, +1].  
   - **Applicability:** Activated when D > C (e.g., [7,8,4,7] → [6,8,3,8]).  

**Unresolved Cases:**  
- Rules for **EQUAL** or **LOW** comparison cases are not tested in this trajectory.  
- No evidence exists for how valves behave when the left tank is equal to or less than the right tank.  

**Evidence Cited:**  
- Trajectory ID: `H20`.  
- All steps use **HIGH** comparison cases, confirming the above rules.  
- No contradictions in the observed deltas for the tested cases.  

**Notes:**  
- The rules apply only to the **HIGH** comparison case as observed.  
- Other cases (EQUAL/LOW) require additional data to infer.
