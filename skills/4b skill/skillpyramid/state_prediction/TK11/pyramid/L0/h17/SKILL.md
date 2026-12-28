---
name: state-prediction-tk11-h17
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for valve actions and comparison cases are derived from trajectory H17. Here are the established rules:

1. **V1 (A/B):**
   - **LOW (A < B):** Delta `[1, -1, 0, 0]` (e.g., step 4: [5,7,3,5] → [6,6,3,6]).
   - **EQUAL (A = B):** Delta `[-1, +1, 0, 0]` (e.g., step 5: [6,6,3,6] → [5,7,3,6]).

2. **V2 (B/C):**
   - **HIGH (B > C):** Delta `[0, 0, 0, -1]` (e.g., step 2: [5,6,3,6] → [5,6,3,5]).

3. **V3 (C/D):**
   - **LOW (C < D):** Delta `[0, +1, 0, 0]` (e.g., steps 1 and 3: [5,5,3,6] → [5,6,3,6]; [5,6,3,5] → [5,7,3,5]).

**Unresolved Cases:**  
- **V1 (A/B):** No data for **HIGH (A > B)**.  
- **V3 (C/D):** No data for **EQUAL (C = D)** or **HIGH (C > D)**.  
- **V2 (B/C):** No data for **LOW (B < C)** or **EQUAL (B = C)**.  

**Evidence:**  
- Trajectory H17 confirms the rules for V1 (LOW/EQUAL), V2 (HIGH), and V3 (LOW).  
- The path taken (steps 1–5) does not reach the goal `[6,6,3,5]` (reward 0), but the rules are validated for the observed cases.  

**Note:** Untested scenarios (e.g., V1 HIGH, V3 EQUAL/HIGH, V2 LOW/EQUAL) require further data to infer.
