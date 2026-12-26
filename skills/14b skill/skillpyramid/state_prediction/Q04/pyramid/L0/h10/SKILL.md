---
name: state-prediction-q04-h10
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K2 (Green):**
  - **BOTH_LEFT:** When both green cards are in positions 1–3, the rule swaps them with positions 2 and 4 (e.g., step 1: G10 and G20 move to positions 4 and 3).
  - **BOTH_RIGHT:** When both green cards are in positions 4–6, the rule moves the first green to position 1 and the second to position 6 (e.g., step 6: G10 and G20 move to positions 6 and 1, respectively).

- **K3 (Blue):**
  - **SPLIT:** When blue cards are split (e.g., positions 1 and 5), the rule swaps positions 4 and 6 (e.g., step 2: G10 and R95 swap).
  - **BOTH_LEFT:** When both blue cards are in positions 1–3, the rule swaps positions 1 and 2, and positions 2 and 3 (e.g., step 7: B76 and B67 move to positions 3 and 1).

- **K1 (Red):**
  - **SPLIT:** When red cards are split (e.g., positions 2 and 4), the rule moves the right red card to position 3 (e.g., step 3: R95 moves to position 3).
  - **BOTH_LEFT:** When both red cards are in positions 1–3, the rule swaps positions 4 and 6 (e.g., step 4: B76 and G10 swap).

**Applicability:**  
These rules apply based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards. The same key and branch always use the same rearrangement rule.

**Unresolved Cases:**  
- K2's **BOTH_RIGHT** rule is observed in step 6 but lacks a second example to confirm consistency.  
- K3's **BOTH_LEFT** rule is inferred from step 7 but requires further validation.  
- K1's **BOTH_LEFT** rule is observed in step 4 but lacks additional evidence for generalization.

**Trajectory Evidence:**  
- **H10** confirms the above rules for K2 (steps 1, 5, 6), K3 (steps 2, 7), and K1 (steps 3, 4).  
- The terminal reward of 0 indicates the goal was not reached within the budget, but intermediate steps align with the inferred rules.
