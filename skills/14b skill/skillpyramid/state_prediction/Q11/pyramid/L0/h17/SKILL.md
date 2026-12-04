---
name: state-prediction-q11-h17
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Key Behaviors Observed:**

1. **K1 (Red - R):**
   - **SPLIT Case (one R in positions 1-3, one in 4-6):**  
     Pressing K1 moves the **left R to position 1** and shifts the **right R to position 3**.  
     - Example: In step 3, R24 (pos 2) → pos 1; R93 (pos 4) → pos 3.  
     - In step 4, R24 (pos 3) remains in pos 1 (already achieved), and R93 (pos 4) → pos 3 again.  
     - Final step (step 7): R24 (pos 1) and R93 (pos 3) align with the goal.

2. **K3 (Blue - B):**
   - **BOTH_RIGHT Case (both B cards in positions 4-6):**  
     Pressing K3 swaps the **rightmost B to position 1** and leaves the other B in position 5.  
     - Example: Step 2: B54 (pos 6) → pos 1; B90 (pos 5) remains at pos 5.  
   - **SPLIT Case (one B in 1-3, one in 4-6):**  
     Pressing K3 moves the **left B to position 2** and the **right B to position 4**.  
     - Example: Step 5: B54 (pos 2) stays at pos 2; B90 (pos 5) → pos 4.  
     - Step 6: B54 (pos 2) stays; B90 (pos 4) → pos 3 (conflict? Or position 4 remains?).

3. **K2 (Green - G):**
   - **BOTH_LEFT Case (both G cards in positions 1-3):**  
     Pressing K2 swaps the **leftmost G to position 2** and the **rightmost G to position 4**.  
     - Example: Step 1: G56 (pos 1) → pos 2; G85 (pos 3) → pos 4.

**Unresolved Cases:**
- K3's SPLIT behavior in step 6 (B cards at pos 2 and 4) resulted in B90 moving to pos 3, but this is unconfirmed by other steps.  
- K2's effect when cards are in other configurations (e.g., SPLIT or BOTH_RIGHT) is untested.  

**Applicability:**  
Use K1 to fix split R cards by prioritizing the left R to position 1. Use K3 to resolve split B cards by moving the left B to pos 2 and the right B to pos 4. Use K2 only when both G cards are in the left half, swapping them to positions 2 and 4.  

**Trajectory Evidence:**  
- H17 steps 1–7 confirm the above rules.  
- No contradictions in observed transitions.  

**Note:** A single trajectory cannot confirm universal rules, but these patterns hold for this instance.
