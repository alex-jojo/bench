---
name: state-prediction-q09-h01
description: |
  Provisional Skill for Instance Q09
---

### Provisional Skill for Instance Q09

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch**  
   - When both red cards are in positions 1–3 and 4–6 (split), pressing **K1** swaps their positions:  
     - The **right red card** moves to **position 1**, and the **left red card** moves to **position 3**.  
   - *Evidence*: Trajectory H01, Step 1: Red cards at positions 2 (R27) and 4 (R61) → After K1, R61 (originally 4) moves to 1, R27 (originally 2) moves to 3.

2. **K2 (Blue) - SPLIT Branch**  
   - When both blue cards are split (one in 1–3, one in 4–6), pressing **K2** rotates the **left half** (positions 1–3) by moving the **third element** to position 1 and shifting others right.  
   - *Evidence*: Trajectory H01, Step 2: Blue cards at positions 3 (B81) and 6 (B87) → After K2, left half becomes [R27, R61, G99] (original positions 3, 1, 2).

3. **K3 (Green) - SPLIT Branch**  
   - [reuse skill: k3-green-split-rearrangement | when: K3 pressed and green cards are split | provides: move left green to 4, right green to 6]
   - *Evidence*: Trajectory H01, Step 3: Green cards at positions 3 (G99) and 5 (G39) → After K3, G39 (originally 5) moves to 4, G99 (originally 3) moves to 6.

4. **K3 (Green) - BOTH_RIGHT Branch**  
   - When both green cards are in positions 4–6, pressing **K3** swaps **positions 2 and 4**.  
   - *Evidence*: Trajectory H01, Step 4: Green cards at positions 4 (G39) and 6 (G99) → After K3, position 2 (R61) swaps with position 4 (G39).

**Unresolved Cases:**  
- No evidence for **K1** or **K2** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  
- Only one example for **K3** in **BOTH_RIGHT**; further testing needed to confirm the swap rule.  
- The goal state was not reached, so the full sequence of rules required to achieve it remains unverified.  

**Applicability:**  
Use these rules when the inspection color and branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) match the observed conditions. Avoid assuming rules not explicitly supported by the trajectory.
