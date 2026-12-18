---
name: state-prediction-q06-h19
description: |
  Skill: Rearrangement Rules for Keys Based on Card Positions
---

### Skill: Rearrangement Rules for Keys Based on Card Positions

**Supported Rules:**

1. **Key K2 (Blue):**
   - **Case: SPLIT** (one card in positions 1–3, the other in 4–6)  
     - **Rule:** Move both cards **left by one position**.  
     - **Evidence:**  
       - Step 1: B53 (pos 3) → pos 2; B51 (pos 5) → pos 4.  
       - Step 2: B53 (pos 2) → pos 1; B51 (pos 4) → pos 3.  
     - **Unresolved:** Behavior when both cards are in **BOTH_LEFT** (positions 1–3) or **BOTH_RIGHT** (positions 4–6) is not observed.

2. **Key K3 (Red):**
   - **Case: BOTH_RIGHT** (both cards in positions 4–6)  
     - **Rule:** Swap the positions of the two cards.  
     - **Evidence:**  
       - Step 4: R26 (pos 4) and R17 (pos 6) → swapped to pos 4 and 5.  
     - **Unresolved:** Behavior for other cases (e.g., SPLIT or BOTH_LEFT) is not observed.

3. **Key K1 (Green):**
   - **Case: BOTH_RIGHT** (both cards in positions 4–6)  
     - **Rule:** No change to card positions.  
     - **Evidence:**  
       - Step 3: G4 (pos 4) and G5 (pos 6) remain in the same positions.  
     - **Unresolved:** Behavior for other cases (e.g., SPLIT or BOTH_LEFT) is not observed.

---

**Observations and Limitations:**
- The rules are derived from the **SPLIT** case for K2 and the **BOTH_RIGHT** case for K3 and K1.  
- **Untested scenarios:**  
  - K2 in **BOTH_LEFT** or **BOTH_RIGHT**.  
  - K3 in **SPLIT** or **BOTH_LEFT**.  
  - K1 in **SPLIT** or **BOTH_LEFT**.  
- The terminal reward (0) indicates the goal was not reached within the budget, but this does not invalidate the inferred rules.  

**Citation:** Trajectory `H19` provides the basis for these rules.
