---
name: state-prediction-tk03-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H05**, the rules for valve actions are as follows:  

1. **V1 (A/B):**  
   - **Comparison: HIGH** (A > B) → Delta: `[+1, 0, 0, 0]`.  
     - Observed in step 1: A increases by 1 (8→9), B remains (5→5).  

2. **V2 (B/C):**  
   - **Comparison: LOW** (B < C) → Delta: `[-1, +1, 0, 0]`.  
     - Observed in step 2: B decreases by 1 (5→4), C increases by 1 (10→11).  

3. **V3 (C/D):**  
   - **Comparison: HIGH** (C > D) → Delta: `[0, 0, -1, 0]`.  
     - Observed in steps 3 and 4: C decreases by 1 (11→10, 10→9), D remains (3→3).  

**Unresolved Cases:**  
- **V1** (EQUAL/LOW): No evidence in the trajectory.  
- **V2** (EQUAL/HIGH): No evidence in the trajectory.  
- **V3** (EQUAL/LOW): No evidence in the trajectory.  

**Notes:**  
- The trajectory successfully reaches the goal `[8,4,9,3]` with a budget of 4.  
- All deltas are applied simultaneously, with zeroing for negative values.  
- No rules for untested comparison cases can be inferred from this data.  

**Trajectory ID:** H05  
**Observations:** Steps 1–4 confirm the deltas for the tested cases.
