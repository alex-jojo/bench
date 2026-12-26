---
name: state-prediction-q07-h11
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When both blue cards are in **BOTH_RIGHT**, apply the permutation `[1, 4, 3, 2, 5, 6]`.  
  *Evidence*: Trajectory H11, Step 1: Initial state `["R68","R35","G83","B36","G46","B99"]` → After K1: `["R68","B36","G83","R35","G46","B99"]`.

- **K2 (R)**:  
  - **BOTH_LEFT**: Apply `[5, 2, 3, 4, 1, 6]`.  
    *Evidence*: Trajectory H11, Step 4: Before `["R35","G46","R68","B36","G83","B99"]` → After K2: `["G83","G46","R68","B36","R35","B99"]`.  
  - **SPLIT**: Apply `[5, 1, 2, 3, 4, 6]`.  
    *Evidence*: Trajectory H11, Steps 5–6: Multiple transitions confirm this rule when red cards are split between left and right halves.

**Unresolved Cases:**
- **K1 (B)**: No observations for **BOTH_LEFT** or **SPLIT** branches.  
- **K2 (R)**: No evidence for **BOTH_RIGHT** (both red cards in positions 4–6).  
- **K3 (G)**: No key presses recorded in the trajectory.  

**Application**: Use the supported rules for K1 and K2 when their respective color pairs are in the observed branches. Avoid assumptions for unresolved cases.
