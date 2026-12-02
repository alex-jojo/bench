---
name: state-prediction-q01-h18
description: |
  **Skill:**
---

**Skill:**  
The key presses rearrange the queue based on the color and positions of the two cards of that color. For **K1 (R)**:  
- If both R cards are in the **same half** (BOTH_LEFT or BOTH_RIGHT), they are **swapped**.  
- If split (one in each half), the **second R (in the second half)** is moved to the end.  

For **K2 (B)**:  
- If both B cards are in the **same half** (BOTH_LEFT), the **second B (in the first half)** is moved to the end.  
- If split, **no action** is taken.  

For **K3 (G)**:  
- If both G cards are in the **same half** (BOTH_LEFT or BOTH_RIGHT), they are **swapped**.  
- If split, the **second G (in the second half)** is moved to the end.  

**Observed Rules:**  
- **K1 (R)** swaps R cards in same halves, moves second R in split.  
- **K2 (B)** moves second B to end in BOTH_LEFT, no action in split.  
- **K3 (G)** swaps G cards in same halves, moves second G in split.  

**Unresolved Cases:**  
- **K2 (B)** in **BOTH_RIGHT** (untested).  
- **K3 (G)** in **BOTH_RIGHT** (untested).  

**Terminal Reward (0):**  
The goal state was not reached within the budget, indicating the current rules do not guarantee success.  

**Evidence:**  
Trajectories H18 steps confirm the above rules for all tested cases. Split cases (e.g., K3 in H18 step 5) follow the "move second card to end" rule. Unresolved cases (e.g., K2 in BOTH_RIGHT) require further testing.
