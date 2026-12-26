<trajectory_skill id="H05">


### Skill for Instance Q02

**Supported Rules:**
1. **K1 (B inspection) - SPLIT (one B in positions 1–3, one in 4–6):**  
   - Rearrange the first three positions as `[position4, position1, position2]`, move the left B to position4, and leave positions5–6 unchanged.  
   - *Evidence:* Step 1 (H05) and Step 4 (H05).

2. **K3 (R inspection) - BOTH_LEFT (both R in positions 1–3):**  
   - Rearrange the first three positions as `[position3, position1, position2]`.  
   - *Evidence:* Step 2 (H05).

3. **K2 (G inspection) - SPLIT (one G in positions 1–3, one in 4–6):**  
   - Swap positions3 and 6.  
   - *Evidence:* Step 3 (H05) and Step 6 (H05).

**Unresolved Cases:**  
- No evidence for K1 with BOTH_LEFT/BOTH_RIGHT, K3 with SPLIT/BOTH_RIGHT, or K2 with BOTH_LEFT/BOTH_RIGHT. These remain untested.  

**Observations from Trajectory H05:**  
- K1 SPLIT actions consistently apply the `[4,1,2]` rule for the first three positions.  
- K3 BOTH_LEFT swaps the first three positions to `[3,1,2]`.  
- K2 SPLIT swaps positions3 and 6.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps followed the derived rules.  

**Note:** Always verify branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) before applying rules. Unobserved cases should not be assumed.
</trajectory_skill>

<trajectory_skill id="H06">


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
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q02

**Observed Rules for Key Actions:**

1. **K1 (B color):**
   - **SPLIT** (B cards in positions 1-3 and 4-6):  
     Rearrange the queue by taking the first element of the second half (position 4) to the front, followed by the first half (positions 1-3), then the remaining elements of the second half (positions 5-6).  
     *Example:* In trajectory H09, pressing K1 with SPLIT (B cards at positions 2 and 4) transformed `[R20, B60, R53, B58, G44, G65]` → `[B58, R20, B60, R53, G44, G65]` (source order: [4, 1, 2, 3, 5, 6]).
   - **BOTH_LEFT** (B cards in positions 1-3):  
     Swap positions 2 and 5.  
     *Example:* In trajectory H09, pressing K1 with BOTH_LEFT (B cards at positions 1 and 3) transformed `[B58, R20, B60, G44, G65, R53]` → `[B58, G65, B60, G44, R20, R53]` (source order: [1, 5, 3, 4, 2, 6]).

2. **K2 (G color):**
   - **SPLIT** (G cards in positions 1-3 and 4-6):  
     Swap positions 3 and 6.  
     *Example:* In trajectory H09, pressing K2 with SPLIT (G cards at positions 3 and 5) transformed `[R20, B60, G65, B58, G44, R53]` → `[R20, B60, R53, B58, G44, G65]` (source order: [1, 2, 6, 4, 5, 3]).

3. **K3 (R color):**
   - **SPLIT** (R cards in positions 1-3 and 4-6):  
     Move the R card from position 4 to position 6, shifting the second half elements up (positions 5 and 6 move to 4 and 5).  
     *Example:* In trajectory H09, pressing K3 with SPLIT (R cards at positions 2 and 4) transformed `[B58, R20, B60, R53, G44, G65]` → `[B58, R20, B60, G44, G65, R53]` (source order: [1, 2, 3, 5, 6, 4]).

**Applicability & Unresolved Cases:**
- These rules are derived from the single trajectory H09 and apply to the observed branches (SPLIT, BOTH_LEFT).  
- **Unresolved:** No evidence for other branches (e.g., K1 with BOTH_RIGHT) or alternative rules. A single example does not confirm these as universal.  
- **Untested Possibilities:** The effect of K1 on BOTH_RIGHT, K2 on BOTH_LEFT/BOTH_RIGHT, and K3 on BOTH_LEFT/BOTH_RIGHT remain unverified.  

**Terminal Outcome:** The trajectory failed to reach the goal, but the observed steps align with the above rules. Further testing is needed to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q02

**Supported Rules:**  
- **K1 (B):**  
  - *BOTH_LEFT:* Swap positions 2 ↔ 5.  
    *(Observed in step 5: B cards at positions 1 and 3.)*  
  - *SPLIT:* Swap positions 1 ↔ 4 and 2 ↔ 3.  
    *(Observed in step 2: B cards at positions 3 and 5.)*  
  - *BOTH_RIGHT:* Swap positions 3 ↔ 4 and 5 ↔ 6.  
    *(Observed in step 3: B cards at positions 4 and 5.)*  

- **K2 (G):**  
  - *SPLIT:* Swap positions 3 ↔ 6.  
    *(Observed in step 1: G cards at positions 1 and 4.)*  
  - *BOTH_RIGHT:* Swap positions 1 ↔ 5 and 2 ↔ 3.  
    *(Observed in step 6: G cards at positions 4 and 5.)*  

- **K3 (R):**  
  - *BOTH_RIGHT:* Swap positions 1 ↔ 4.  
    *(Observed in step 4: R cards at positions 5 and 6.)*  
  - *SPLIT:* Swap positions 4 ↔ 6.  
    *(Observed in step 7: R cards at positions 3 and 6.)*  

**Applicability:**  
- These rules apply to the observed branches in the trajectory (H12).  
- **Unresolved Cases:**  
  - *K2 (G) with BOTH_LEFT:* Not tested in this trajectory.  
  - *K3 (R) with BOTH_LEFT:* Not tested in this trajectory.  

**Evidence:**  
- All tested transitions in H12 align with the above rules.  
- Failed episodes (if any) would provide further constraints, but this trajectory successfully reached the goal.  

**Action Plan:**  
For future tasks, use the above rules to predict queue rearrangements based on the current state and chosen key. Unresolved branches (e.g., K2 with BOTH_LEFT) should be tested separately.  

---  
*Trajectory ID: H12*  
*Observations: Confirmed rules for K1, K2, K3 in observed branches.*  
*Unresolved: K2 (BOTH_LEFT), K3 (BOTH_LEFT) remain untested.*
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q02

**Supported Rules:**
- **K1 (B):** When both B cards are in the **right half** (positions 4–6), the queue rearranges as `[1, 2, 4, 5, 6, 3]` (positions 3 and 6 swap, 4 and 5 shift).  
  *Observed in H18 step 1.*  

- **K2 (G):**  
  - **BOTH_RIGHT (positions 4–6):** Rearranges as `[5, 1, 2, 3, 4, 6]` (move G from position 5 to 1, shift others right).  
    *Observed in H18 steps 3–5.*  
  - **SPLIT (one G in left, one in right):** Swaps positions 3 and 6: `[1, 2, 6, 4, 5, 3]`.  
    *Observed in H18 step 6.*  

- **K3 (R):**  
  - **BOTH_LEFT (positions 1–3):** Rearranges as `[3, 1, 2, 4, 5, 6]` (rotate first three positions).  
    *Observed in H18 steps 2–3.*  
  - **BOTH_RIGHT (positions 4–6):** Rearranges as `[4, 2, 3, 1, 5, 6]` (swap positions 1 and 4).  
    *Observed in H18 step 7.*  

**Unresolved Cases:**  
- **K1 (B):** No evidence for **BOTH_LEFT** or **SPLIT** branches.  
- **K3 (R):** No evidence for **SPLIT** branch.  

**Applicability:**  
Use the above rules for the observed branches. Avoid assuming behavior for untested cases (e.g., K1 with split B cards).  

**Trajectory Evidence:**  
- H18 steps 1–7 confirm the rules for K1 (BOTH_RIGHT), K2 (BOTH_RIGHT/SPLIT), and K3 (BOTH_LEFT/BOTH_RIGHT).  
- Terminal reward = 1 confirms successful application of these rules.
</trajectory_skill>