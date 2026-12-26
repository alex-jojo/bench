---
name: state-prediction-q11-h06
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**
- **K1 (R):** When both red cards are in the **right half** (positions 4–6), pressing K1 **moves one red card to the left half** (e.g., step 1: R80/R40 in positions 4/5 → R40 moves to position 2).
- **K3 (B):** When blue cards are **split** (one in left, one in right), pressing K3 **moves the left blue card to the right half** (e.g., step 4: B55 in position 2, B51 in 6 → both in right half after press).

**Applicability:**
- Use **K1** to shift red cards from the right half to the left when both are in the right.
- Use **K3** to consolidate blue cards into the right half when they are split.

**Unresolved Cases:**
- **K3 (B):** Inconsistent behavior when blue cards are split (step 2: split → split vs. step 4: split → both right). The rule for K3/SPLIT is not fully confirmed.
- **K2 (G):** No clear pattern from the trajectory (e.g., step 3: G cards split, but no change in their positions).

**Evidence:**
- Trajectory H06 confirms K1's effect on R cards (step 1) and K3's effect on B cards (step 4).  
- Step 2 (K3/SPLIT → SPLIT) and step 4 (K3/SPLIT → BOTH_RIGHT) suggest variability in K3's behavior, but the latter aligns with the goal.  

**Note:** This skill assumes the observed behavior generalizes, but further testing is needed to resolve ambiguities in K3/SPLIT and K2 rules.
