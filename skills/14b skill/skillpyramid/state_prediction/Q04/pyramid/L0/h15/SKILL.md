---
name: state-prediction-q04-h15
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

- **K2 (G) - SPLIT**: When both G cards are in different halves (one in positions 1-3, one in 4-6), swap **positions 3 and 4**.  
  *Evidence*: Trajectory H15, step 1: G cards at positions 2 and 4 → swapped R55 (pos 3) and G7 (pos 4).

- **K3 (B) - SPLIT**: When both B cards are in different halves, swap **positions 4 and 6**.  
  *Evidence*: Trajectory H15, steps 2 and 4: B cards at positions 1 and 4 (step 2), then 1 and 6 (step 4) → swapped R55 (pos 4) and B24 (pos 6) in both cases.

- **K1 (R) - BOTH_RIGHT**: When both R cards are in positions 4-6, swap **positions 1 and 6**.  
  *Evidence*: Trajectory H15, steps 3 and 5: R cards in positions 4-5 (step 3) and 5-6 (step 5) → swapped B4 (pos 1) and B24 (pos 6) in both cases.

**Unresolved Cases:**
- **K1 (R) - BOTH_RIGHT** may involve additional swaps (e.g., positions 3 and 5) in some cases, but this is unconfirmed due to limited data. The observed behavior is inconsistent, suggesting further testing is needed.

**Applicability:**
- Apply the above rules based on the color inspected by the key and the positions of its two cards. Use `BOTH_LEFT`, `BOTH_RIGHT`, or `SPLIT` to determine the branch.

**Untested Possibilities:**
- Whether **K1 (R) - BOTH_RIGHT** consistently swaps positions 1 and 6 only, or includes other swaps depending on R card positions.  
- Whether **K1 (R) - BOTH_LEFT** or **K2 (G) - BOTH_LEFT/BOTH_RIGHT** have defined rules (no evidence in this trajectory).  

**Caveats:**
- The trajectory ends with an unchanged queue (step 6), which costs an action but provides no new rule insights.  
- The terminal reward is 0, indicating the goal was not reached, but individual steps may still follow the established rules.  

**Summary:**  
Use the confirmed rules for K2 (SPLIT), K3 (SPLIT), and K1 (BOTH_RIGHT) to guide key presses. Avoid assuming untested rules (e.g., K1’s potential additional swaps).
