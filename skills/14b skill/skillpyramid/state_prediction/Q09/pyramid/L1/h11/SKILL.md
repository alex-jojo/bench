---
name: state-prediction-q09-h11
description: |
  Skill for Instance Q09 with repositioning delegation
---

### Skill for Instance Q09

**Observed Rules:**
- When **K2 (B)** is pressed and the two **blue** cards are **SPLIT** (one in positions 1–3, one in 4–6), the card in the **second half** is moved to the **front** of the queue.  
  - Example: In trajectory **H11**, before step 2, blue cards were at positions 2 (B70) and 5 (B21). After pressing **K2**, **B21** (position 5) moved to position 1, while **B70** shifted to position 2.  
  - [reuse skill: swap-cards-across-halves-based-on-color-position | when: K2 pressed and blue cards are SPLIT | provides: reposition card from second half to front]

**Unresolved Cases:**
- The behavior of **K1 (R)** and **K3 (G)** when their colors are **SPLIT** remains **untested** in this trajectory.  
  - For **K1**, the action in step 1 (moving **G87** to front) does not align with a clear rule tied to **R** cards.  
  - For **K3**, the action in step 3 (moving **G69** to position 4 and **G87** to 6) lacks a consistent pattern.  

**Applicability:**
- The **K2 (B)** rule applies **only when blue cards are SPLIT** (now delegated to shared operation). Other cases (BOTH_LEFT, BOTH_RIGHT) are **untested**.  
- No rules for **K1** or **K3** are confirmed due to insufficient evidence.  

**Caveats:**
- The trajectory **did not reach the goal**, but individual steps may still follow correct rules (e.g., K2’s action in step 2).  
- A single example cannot establish an **always** or **never** rule for **K1** or **K3**.  

**Trajectory ID:** H11  
**Observations:** K2’s SPLIT behavior confirmed; K1/K3 rules untested.
