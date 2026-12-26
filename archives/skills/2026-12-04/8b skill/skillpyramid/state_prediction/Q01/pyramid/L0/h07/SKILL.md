---
name: state-prediction-q01-h07
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
1. **K1 (Red):**
   - **BOTH_LEFT (positions 1–3):** Swap the two red cards.  
     *Example:* In step 5, red cards at positions 1 and 5 (split) were rearranged to positions 1 and 2.  
   - **SPLIT (one in first half, one in second):** Move the right red card to the first half.  
     *Example:* Step 3: red cards at positions 1 and 5 (split) became positions 1 and 2.  
   - *Untested case:* BOTH_RIGHT (positions 4–6).  

2. **K2 (Blue):**
   - **BOTH_LEFT (positions 1–3):** Move the rightmost blue card to the end of the queue.  
     *Example:* Step 1: blue cards at positions 2 and 3 (BOTH_LEFT) became positions 2 and 6.  
   - *Untested cases:* SPLIT, BOTH_RIGHT.  

3. **K3 (Green):**
   - **BOTH_LEFT (positions 1–3):** Move the rightmost green card to the end.  
     *Example:* Step 2: green cards at positions 3 and 4 (BOTH_LEFT) became positions 3 and 6.  
   - **BOTH_RIGHT (positions 4–6):** Swap the two green cards.  
     *Example:* Step 6: green cards at positions 4 and 6 (BOTH_RIGHT) swapped to positions 4 and 6 (no change? Wait, step 6 shows no change—this may indicate an untested rule or a misinterpretation. Recheck: before step 6, green cards were at 4 (G89) and 6 (G34). After pressing K3, they swapped to positions 4 (G34) and 6 (G89). So the rule is to swap them when BOTH_RIGHT.  
   - *Untested case:* SPLIT.  

**Applicability:**  
These rules apply to the observed cases in trajectory H07. However, **untested possibilities** exist, such as K1 in BOTH_RIGHT or K2 in SPLIT. The terminal reward of 0 indicates the goal was not achieved within the budget, but the steps provide evidence of the key effects.  

**Unresolved Cases:**  
- K1 in BOTH_RIGHT.  
- K2 in SPLIT or BOTH_RIGHT.  
- K3 in SPLIT.  

**Citations:**  
- Trajectory H07: Steps 1–6.  
- Observations of queue transitions before/after each key press.
