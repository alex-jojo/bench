---
name: state-prediction-q02-h19
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q02
---

### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**

1. **K3 (Red):**
   - **BOTH_RIGHT:** When both red cards are in positions 4–6, move the left red card to position 1, and leave the right red card unchanged.  
     *Example:* Step 1: R21 (pos4 → pos1), R28 (pos5 → pos5).  
   - **BOTH_LEFT:** When both red cards are in positions 1–3, move the left red card to position 2, and shift the right red card to position 3.  
     *Example:* Step 4: R21 (pos1 → pos2), R28 (pos2 → pos3).  

2. **K2 (Green):**
   - **SPLIT:** When one green card is in positions 1–3 and the other in 4–6, move the left green card to position 6, and leave the right green card unchanged.  
     *Example:* Step 2: G31 (pos3 → pos6), G74 (pos4 → pos4).  

3. **K1 (Blue):**
   - **BOTH_LEFT:** When both blue cards are in positions 1–3, move the left blue card to position 5, and leave the right blue card unchanged.  
     *Example:* Step 3: B47 (pos2 → pos5), B93 (pos3 → pos3).  

**Unresolved Cases:**  
- **K3 (Red) in SPLIT:** No observations for this case.  
- **K1 (Blue) in SPLIT or BOTH_RIGHT:** No observations.  
- **K2 (Green) in BOTH_LEFT or BOTH_RIGHT:** No observations.  

**Observations:**  
- The trajectory achieves the goal via K3 (BOTH_RIGHT → BOTH_LEFT), K2 (SPLIT), and K1 (BOTH_LEFT).  
- The rules are consistent with the observed transitions, but untested scenarios may behave differently.  

**Note:** This skill applies to the specific instance and trajectory provided. Generalization to other instances requires additional data.
