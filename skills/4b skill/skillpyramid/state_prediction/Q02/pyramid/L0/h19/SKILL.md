---
name: state-prediction-q02-h19
description: |
  Provisional Skill: Key-Color Rearrangement Rules
---

```markdown
### Provisional Skill: Key-Color Rearrangement Rules

**Rules Supported by Trajectory H19:**
1. **K1 (B):** When both B cards are in the **left half** (positions 1–3), swap the **first B card** with the **fifth element** of the queue.  
   - *Example:* In step 3, B47 (position 2) swapped with B47 (position 5) to reach [R21, R28, B93, G74, B47, G31].

2. **K2 (G):** When G cards are **split** (one in each half), move the **first G card** to the **end** of the queue.  
   - *Example:* In step 2, G31 (position 3) moved to position 6, while G74 (position 4) remained.

3. **K3 (R):**  
   - **Both in right half (positions 4–6):** Swap the **first R card** with the **first element**.  
     - *Example:* Step 1: R21 (position 4) swapped with G74 (position 1).  
   - **Both in left half (positions 1–3):** Swap the **first R card** with the **third element**.  
     - *Example:* Step 4: R21 (position 1) swapped with B93 (position 3).

**Terminal Outcome:**  
The final queue after four key presses matches the goal state **["B93","R21","R28","G74","B47","G31"]**, achieving the terminal reward of 1.

**Unresolved Cases:**  
- The rule for K3 (R) when cards are **split** is not tested in this trajectory.  
- Whether the same rearrangement rules apply to other color pairs (e.g., B/G/R) in different configurations remains unverified.  
- The exact mechanics of "split" handling for K1/K2 are not fully generalized beyond the observed steps.  
```
