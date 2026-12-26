---
name: state-prediction-q02-h04
description: |
  Skill: Rearrangement Rules for Key Presses in Q02
---

### Skill: Rearrangement Rules for Key Presses in Q02

**Observed Rules:**
- **K1 (Blue):**
  - **SPLIT** (one blue in left, one in right): Move the left blue card to position 4 (e.g., step 3: B60 from pos 3 → pos 4).
  - **BOTH_RIGHT** (both blues in positions 4–6): Swap the leftmost blue (pos 4) with the card in pos 3 (e.g., step 4: B60 from pos 4 → pos 3; B58 from pos 6 → pos 5).

- **K2 (Green):**
  - **BOTH_RIGHT** (greens in positions 4–6): Move the rightmost green to front (e.g., step 1: G44 from pos 5 → pos 1; G65 from pos 4 → pos 5).

- **K3 (Red):**
  - **SPLIT** (one red in left, one in right): Move the right red to position 5 (e.g., step 2: R53 from pos 6 → pos 5; B58 from pos 3 → pos 6). 
  - **BOTH_RIGHT** (reds in positions 4–6): Move the leftmost red to front (e.g., step 5: R53 from pos 4 → pos 1; G65 from pos 3 → pos 4).

**Applicability:**
- These rules apply to the observed branches in trajectory **H04**. For example, K2’s **BOTH_RIGHT** rule was tested in step 1, and K3’s **SPLIT** rule was tested in step 2. 

**Unresolved Cases:**
- No evidence for **K1 (BOTH_LEFT)** or **K2 (SPLIT)**. These cases remain untested and could have different rules. 
- **K3 (BOTH_LEFT)** is also untested.

**Citations:**
- Trajectory **H04** steps 1–6 confirm the above rules. For example, step 4 demonstrates K1’s **BOTH_RIGHT** rule, and step 6 shows K3’s **SPLIT** rule.
