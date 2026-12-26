---
name: state-prediction-q01-h14
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**

1. **K1 (Red)**  
   - **When SPLIT**: Move the red card in the second half to the front, and the red card in the first half to the end of the first half.  
   - *Evidence*: Trajectory H14 steps 3 and 5. In step 3, R92 (position 4) moved to front, and R91 (position 3) moved to position 4. In step 5, R91 (position 4) moved to front, and R92 (position 1) moved to position 2.  

2. **K2 (Blue)**  
   - **When SPLIT**: Swap the two blue cards.  
   - *Evidence*: Trajectory H14 steps 2 and 4. In both cases, blue cards (B38 and B67) swapped positions when split.  

3. **K3 (Green)**  
   - **When SPLIT**: Swap the second green card (in the second half) with the card immediately following it.  
   - *Evidence*: Trajectory H14 step 1. G43 (position 4) swapped with R92 (position 5).  

**Unresolved Cases:**  
- K3's rule (swap second green card with next card) is based on a single observation and untested in other scenarios.  
- No evidence for K1/K2 rules when cards are in **BOTH_LEFT** or **BOTH_RIGHT** branches.  

**Applicability:**  
- Apply the above rules when the inspected color’s cards are **SPLIT** (one in first half, one in second).  
- Actions for **BOTH_LEFT** or **BOTH_RIGHT** remain untested and require further observation.  

**Trajectory Cited**: H14 (steps 1–5).
