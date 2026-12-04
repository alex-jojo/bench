---
name: state-prediction-q06-h08
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Key Behavior Rules (Based on Trajectory H08):**

1. **K1 (Inspects G):**
   - **BOTH_LEFT** (G cards in positions 1–3):  
     Swap the second G (position 2) with position 3, and the third card (position 3) with position 4.  
     *Example:* Step 1: G7 (1), G32 (2) → G7 (1), R83 (2), B30 (3), ...  
   - **SPLIT** (G cards in both halves):  
     Move the right G (position 6) to position 4.  
     *Example:* Step 4: G7 (1), G32 (6) → G7 (1), ..., G32 (6) → G7 (1), ..., G32 (4).

2. **K3 (Inspects R):**
   - **SPLIT** (R cards in both halves):  
     Move the left R (position 2) to position 3, and the right R (position 5) to position 6.  
     *Example:* Step 2: R83 (2), R5 (5) → R83 (3), R5 (6).  
   - **BOTH_LEFT** (R cards in positions 1–3):  
     Swap the first card in the left half (position 1) with the first card in the right half (position 4).  
     *Example:* Step 5: G32 (1), R5 (2), R83 (3) → B87 (1), R5 (2), R83 (3), ... (B87 was at position 5).

3. **K2 (Inspects B):**
   - **BOTH_RIGHT** (B cards in positions 4–6):  
     Swap positions 2 and 6.  
     *Example:* Step 3: B30 (4), B87 (5) → G7 (2) ↔ R5 (6).

**Unresolved Cases:**  
- K1's behavior for **BOTH_RIGHT** (G cards in positions 4–6) and **SPLIT** (G cards split differently) is untested.  
- K3's behavior for **BOTH_RIGHT** (R cards in positions 4–6) is untested.  
- K2's behavior for **SPLIT** (B cards split between halves) is untested.  

**Observations from H08:**  
- The rules above are consistent with the transitions in the trajectory.  
- The terminal reward of 0 suggests the goal was not reached, but intermediate steps align with the derived rules.  

**Note:** This skill applies only to the observed configurations and may require refinement with additional data.
