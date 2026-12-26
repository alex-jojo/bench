---
name: state-prediction-q02-h06
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Key Rules and Observations:**

1. **K1 (B - Blue) Behavior:**
   - **SPLIT (One B in Left, One in Right):**  
     When the two B cards are split (e.g., positions 3 and 5), pressing K1 swaps the first element of the second half (position 4) to the front, followed by the first two elements of the original first half.  
     *Example (H06 Step 1):*  
     `["G7", "R83", "B12", "G37", "B21", "R16"]` → `["G37", "G7", "R83", "B12", "B21", "R16"]`  
     (G37 from position 4 moves to front, G7 and R83 shift to positions 2–3).

   - **BOTH_RIGHT (Both B in Right Half):**  
     Swaps the first B (position 4) with position 3, and moves the last card (position 6) to the end.  
     *Example (H06 Step 2):*  
     `["G37", "G7", "R83", "B12", "B21", "R16"]` → `["G37", "G7", "B12", "B21", "R16", "R83"]`  
     (B12 moves to position 3, R83 to position 6).

2. **K2 (G - Green) Behavior:**  
   - **BOTH_LEFT (Both G in Left Half):**  
     Swaps the second G (position 2) with the third position, and moves the second G to the end.  
     *Example (H06 Step 3):*  
     `["G37", "G7", "B12", "B21", "R16", "R83"]` → `["G37", "B12", "B21", "R16", "R83", "G7"]`  
     (G7 moves to position 6, B12 to position 2).

3. **K3 (R - Red) Behavior:**  
   - **BOTH_RIGHT (Both R in Right Half):**  
     Moves the first R (position 4) to the front, and shifts the rest of the queue right.  
     *Example (H06 Step 4):*  
     `["G37", "B12", "B21", "R16", "R83", "G7"]` → `["R16", "B12", "B21", "G37", "R83", "G7"]`  
     (R16 moves to position 1, G37 to position 4).

   - **BOTH_LEFT (Both R in Left Half):**  
     Moves the first non-R card (position 3) to the front, and shifts the R cards right.  
     *Example (H06 Step 6):*  
     `["R16", "R83", "B21", "G37", "B12", "G7"]` → `["B21", "R16", "R83", "G37", "B12", "G7"]`  
     (B21 moves to front, R16 and R83 shift to positions 2–3).

**Unresolved Cases:**  
- No observed cases for K1 (B) when both B cards are in the left half (BOTH_LEFT).  
- No observed cases for K3 (R) when R cards are split (one in left, one in right).  

**Application:**  
Use the above rules for the corresponding key and branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the inspected color. Unobserved cases should be tested in future attempts.  

**Trajectory Evidence:**  
- H06 Steps 1–6 demonstrate the rules for K1, K2, and K3 in various branches.  
- Terminal reward 0 indicates the goal was not reached within the budget, but intermediate steps align with the inferred rules.
