---
name: state-prediction-tk01-h06
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory establishes the following rules for valve changes based on comparison cases:

1. **V1 (A/B):**  
   - **EQUAL** (A = B): Delta `[0, +1, 0, 0]` (B increases by 1).  
     - Observed in step 3 (before [3,3,4,5] → after [3,4,4,5]).  
   - **LOW** (A < B): Delta `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).  
     - Observed in step 5 (before [3,4,5,5] → after [2,5,4,5]).  

2. **V2 (B/C):**  
   - **EQUAL** (B = C): Delta `[0, 0, +1, 0]` (C increases by 1).  
     - Observed in steps 1 and 4 (before [3,3,3,4] → [3,3,4,4]; [3,4,4,5] → [3,4,5,5]).  

3. **V3 (C/D):**  
   - **EQUAL** (C = D): Delta `[0, 0, 0, +1]` (D increases by 1).  
     - Observed in step 2 (before [3,3,4,4] → after [3,3,4,5]).  
   - **LOW** (C < D): Delta `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).  
     - Observed in step 6 (before [2,5,4,5] → after [1,5,3,6]).  

**Unresolved Cases:**  
- **V1 (HIGH):** No observed data.  
- **V2 (HIGH/LOW):** No observed data.  
- **V3 (HIGH):** No observed data.  

These rules apply to the tested cases in the trajectory. Unresolved scenarios (e.g., HIGH comparisons) cannot be determined from the given evidence.
