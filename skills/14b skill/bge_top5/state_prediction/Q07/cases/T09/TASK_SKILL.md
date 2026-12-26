<trajectory_skill id="H02">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (inspects B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Apply the permutation `[4,1,2,3,5,6]` (i.e., new positions: `original[4], original[1], original[2], original[3], original[5], original[6]`).  
    *Evidence from step 3 and step 5 of trajectory H02.*

- **K2 (inspects R):**  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Apply the permutation `[5,1,2,3,4,6]` (i.e., new positions: `original[5], original[1], original[2], original[3], original[4], original[6]`).  
    *Evidence from step 1 of trajectory H02.*

- **K3 (inspects G):**  
  - **SPLIT** (G cards in positions 1–3 and 4–6): Swap positions 3 and 6.  
    *Evidence from step 2 and step 6 of trajectory H02.*

**Unresolved Cases:**  
- **K1** has only one observed SPLIT case (step 4 of H02), which may involve moving the right B card to position 3. No data for **BOTH_RIGHT**.  
- **K2** has no observed **BOTH_LEFT** or **BOTH_RIGHT** cases.  
- **K3** has no observed **BOTH_LEFT** or **BOTH_RIGHT** cases.  

**Trajectory Cited:** H02.  
**Observation:** The rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT) are supported by the trajectory. Other branches remain untested.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B) - SPLIT:**  
   When both B cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps the left B (position 3) with position 5 and the right B (position 6) with position 6 (no change).  
   - *Evidence:* Trajectory H03, step 1: B24 (pos 3) → pos 6; B8 (pos 6) → pos 5.  

2. **K3 (G) - BOTH_LEFT:**  
   When both G cards are in positions 1–3, pressing K3 moves the second G (pos 2) to position 6 and swaps the first G (pos 1) with the second G (pos 2).  
   - *Evidence:* Trajectory H03, step 2: G59 (pos 1) → pos 6; G79 (pos 2) → pos 1.  

3. **K2 (R) - BOTH_LEFT:**  
   When both R cards are in positions 1–3, pressing K2 swaps the first card (pos 1) with the fifth card (pos 5).  
   - *Evidence:* Trajectory H03, step 3: G79 (pos 1) → pos 5; B24 (pos 5) → pos 1.  

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT, K1/BOTH_RIGHT, K2/BOTH_RIGHT, or K3/BOTH_RIGHT.  
- No data on how keys behave when their inspected color is not in the queue (though the problem states each color occurs twice).  

**Applicability:**  
These rules apply to the observed branches in H03. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**
  - **SPLIT** (one B in positions 1-3, one in 4-6): Rotate positions 3 → 4 → 5 → 6 → 3 (observed in step 2 of H09).
  - **BOTH_RIGHT** (both B in 4-6): Swap positions 2 and 4 (observed in step 4 of H09).

- **K2 (R):**
  - **SPLIT** (one R in 1-3, one in 4-6): Move the R in the first half to position 2 and the R in the second half to position 5 (observed in steps 3 and 5 of H09).

- **K3 (G):**
  - **SPLIT** (one G in 1-3, one in 4-6): Swap positions 3 and 6 (observed in step 1 of H09).

**Applicability:**
- These rules apply to the specific branches (SPLIT, BOTH_LEFT, BOTH_RIGHT) based on the positions of the inspected color's cards.
- **Unresolved Cases:** No evidence for K1/BOTH_LEFT or K2/BOTH_LEFT rules in this trajectory. No K3/BOTH_LEFT or K3/BOTH_RIGHT scenarios observed.

**Evidence:**
- Trajectory H09 steps 1–5 confirm the above rules for K1 (B), K2 (R), and K3 (G) under SPLIT and BOTH_RIGHT conditions.
- Terminal reward of 1 in H09 validates successful application of these rules to reach the goal.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q07

**Observed Rules:**
- **K3 (G):**
  - **SPLIT (one G in left half, one in right):** Moves the right G to position 3, swapping with the card in position 3 (e.g., H19 Step 1: G28 moves from 6→3, B61 from 3→6).
  - **BOTH_LEFT (both G in positions 1–3):** Swaps the two G cards and moves the second G to position 6 (H19 Step 3: G80 from 1→6, G28 from 2→1).
  - **BOTH_RIGHT (both G in positions 4–6):** Swaps the two G cards with the card in position 4 (H19 Step 5: G28 and G80 move to 4–5, B61 from 4→6).

- **K2 (R):**
  - **BOTH_RIGHT (both R in positions 4–6):** Moves R cards to positions 3–4, swapping with cards in positions 2–3 (H19 Step 2: R82 and R37 move to 3–4, G80 from 1→2).
  - **BOTH_LEFT (both R in positions 1–3):** Swaps positions 1 and 5 (H19 Step 4: B51 from 5→1, G28 from 1→5).

**Applicability:**
- These rules apply when the branch (SPLIT, BOTH_LEFT, BOTH_RIGHT) matches the positions of the inspected color's cards. Use the corresponding rule for the key and branch observed in the current state.

**Unresolved Cases:**
- No evidence yet for **K1 (B)**'s rules. The trajectory does not include K1 actions, so its behavior remains untested.

**Trajectory Evidence:**
- H19 Steps 1–5 confirm the above rules for K2 and K3. The final state matches the goal, validating the rules' correctness in this case.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q07

**Observed Rules from Trajectory H20:**

- **K3 (G):**
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, the fourth card moves to the end (observed in step 1: `["B62","R25","B67","R10","G62","G66"]` → `["B62","R25","B67","G62","G66","R10"]`).
  - **SPLIT**: When G cards are split (one in 1–3, one in 4–6), swap the third and sixth cards (observed in step 3: `["G62","B62","R25","B67","G66","R10"]` → `["G62","B62","R10","B67","G66","R25"]`).
  - **BOTH_LEFT**: When both G cards are in positions 1–3, move the first card to the end (observed in step 5: `["G66","G62","B62","R10","B67","R25"]` → `["G62","B62","R10","B67","R25","G66"]`).

- **K1 (B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3, move the fourth card to the front, followed by positions 1–3 (observed in step 2: `["B62","R25","B67","G62","G66","R10"]` → `["G62","B62","R25","B67","G66","R10"]`).

- **K2 (R):**
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), move the fifth card to the front, followed by positions 1–4 and the sixth card (observed in step 4: `["G62","B62","R10","B67","G66","R25"]` → `["G66","G62","B62","R10","B67","R25"]`).

**Applicability & Unresolved Cases:**
- These rules apply to the specific branches observed in H20. Each rule is derived from a single example and may not generalize without further testing.
- **Unresolved**: No evidence exists for K1 (BOTH_RIGHT/SPLIT) or K2 (BOTH_LEFT/BOTH_RIGHT) in this trajectory. Their rules remain untested.
</trajectory_skill>