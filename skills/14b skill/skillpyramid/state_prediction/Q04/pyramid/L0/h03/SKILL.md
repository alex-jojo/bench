---
name: state-prediction-q04-h03
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K1 (R):** When both R cards are in the left half (positions 1–3), pressing K1 swaps **positions 4 and 5**.  
  *(Observed in trajectory H03: Initial state [R27, G75, R67, G19, B83, B81] → after K1: [R27, G75, R67, B83, B81, G19].)*

- **K2 (G):** When G cards are split (one in left half, one in right half), pressing K2 swaps **positions 3 and 4** and **positions 5 and 6**.  
  *(Observed in trajectory H03: Multiple steps where G cards were split, e.g., [R27, G75, R67, B83, B81, G19] → [R27, G75, B83, B81, G19, R67].)*

**Applicability:**
- These rules apply **only when the branch condition (BOTH_LEFT/SPLIT) matches** the observed state.  
- **K3 (B)** rules are **untested** in this trajectory.  
- The rules are **not guaranteed** to hold in all cases (e.g., K1 with R cards in other branches or K3 actions).

**Unresolved Cases:**
- No evidence for K1 with R cards in the right half or split.  
- No evidence for K3’s behavior.  
- The trajectory’s failure to reach the goal within the budget does not invalidate the rules, as intermediate steps may have been correct.

**Citations:**
- Trajectory H03 steps confirm the rules for K1 and K2 under specific branches.  
- Terminal reward 0 indicates the budget was exhausted without reaching the goal, but individual steps align with the derived rules.
