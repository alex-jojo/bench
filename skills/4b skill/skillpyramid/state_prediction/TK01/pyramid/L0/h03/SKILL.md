---
name: state-prediction-tk01-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory, the following rules are supported for valve operations:  

1. **V1 (A/B):**  
   - **EQUAL** (A = B): Delta [0, +1, 0, 0] (e.g., step 3: [6,6,8,3] → [6,7,8,3]).  
   - **HIGH** (A > B): Delta [+1, 0, 0, 0] (e.g., step 5: [7,6,10,2] → [8,6,11,2]).  

2. **V2 (B/C):**  
   - **EQUAL** (B = C): Delta [0, 0, +1, 0] (e.g., step 1: [5,6,6,3] → [5,6,7,3]).  
   - **LOW** (B < C): Delta [0, -1, +1, 0] (e.g., step 4: [6,7,8,3] → [6,6,9,2]).  

3. **V3 (C/D):**  
   - **HIGH** (C > D): Delta [0, 0, +1, 0] (e.g., step 2: [5,6,7,3] → [6,6,8,3]; step 5: [6,6,9,2] → [7,6,10,2]).  

**Unresolved Cases:**  
- **V2** and **V3** have no observed data for **EQUAL** or **LOW** comparisons (e.g., V2 in EQUAL may not trigger the same delta as V2 in LOW).  
- **V3** lacks data for **EQUAL** or **LOW** comparisons.  

**Evidence:**  
- Trajectory ID: H03.  
- Supported rules are derived from steps 1–5.  
- No rule guarantees outcomes outside observed cases (e.g., V3 in EQUAL or LOW).  

**Note:** The terminal reward of 0 indicates the goal [10,5,12,2] was not achieved, but this does not invalidate the derived rules.
