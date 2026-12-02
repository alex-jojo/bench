---
name: state-prediction-q01-h18
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
1. **K1 (Red):**  
   - **BOTH_RIGHT Case:** Swaps the two red cards in positions 4–6.  
     *Example:* In step 2, pressing K1 on ["R66", "R28"] (positions 4–5) swapped them to ["R28", "R66"].  

2. **K2 (Blue):**  
   - **BOTH_LEFT Case:** Moves the right blue card to the end of the queue.  
     *Example:* In step 3, pressing K2 on ["B65", "B89"] (positions 1–2) moved "B89" to position 6.  
   - **SPLIT Case:** Swaps the two blue cards (one in left, one in right).  
     *Example:* In step 4, pressing K2 on ["B65", "B89"] (positions 1 and 6) swapped them to ["B89", "B65"].  

3. **K3 (Green):**  
   - **SPLIT Case:** Moves the right green card to the end of the queue.  
     *Example:* In step 1, pressing K3 on ["G37", "G8"] (positions 3 and 5) moved "G8" to position 6.  
     *Example:* In step 5, pressing K3 on ["G37", "G8"] (positions 2 and 4) moved "G8" to position 6.  

**Unresolved Cases:**  
- **K2 (Blue):**  
  - **BOTH_RIGHT Case:** Untested.  
  - **BOTH_LEFT Case:** Only tested once (step 3).  
- **K3 (Green):**  
  - **BOTH_LEFT Case:** Untested.  
  - **BOTH_RIGHT Case:** Untested.  
- **K1 (Red):**  
  - **SPLIT Case:** Untested.  

**Observations:**  
- The rules are consistent with the observed transitions in the trajectory.  
- The terminal reward of 0 indicates the goal state was not achieved within the budget, but this does not invalidate the rules derived from the steps.  
- The same key and case always apply the same rearrangement rule (e.g., K3 in SPLIT always moves the right green card to the end).  

**Caveats:**  
- Rules for untested cases (e.g., K2 in BOTH_RIGHT) may differ.  
- The skill applies only to the cases explicitly observed in the trajectory.  

**Trajectory IDs:** H18 (steps 1–5).
