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

<trajectory_skill id="H11">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When both blue cards are in **BOTH_RIGHT**, apply the permutation `[1, 4, 3, 2, 5, 6]`.  
  *Evidence*: Trajectory H11, Step 1: Initial state `["R68","R35","G83","B36","G46","B99"]` → After K1: `["R68","B36","G83","R35","G46","B99"]`.

- **K2 (R)**:  
  - **BOTH_LEFT**: Apply `[5, 2, 3, 4, 1, 6]`.  
    *Evidence*: Trajectory H11, Step 4: Before `["R35","G46","R68","B36","G83","B99"]` → After K2: `["G83","G46","R68","B36","R35","B99"]`.  
  - **SPLIT**: Apply `[5, 1, 2, 3, 4, 6]`.  
    *Evidence*: Trajectory H11, Steps 5–6: Multiple transitions confirm this rule when red cards are split between left and right halves.

**Unresolved Cases:**
- **K1 (B)**: No observations for **BOTH_LEFT** or **SPLIT** branches.  
- **K2 (R)**: No evidence for **BOTH_RIGHT** (both red cards in positions 4–6).  
- **K3 (G)**: No key presses recorded in the trajectory.  

**Application**: Use the supported rules for K1 and K2 when their respective color pairs are in the observed branches. Avoid assumptions for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance Q07**  
For each key press, apply the following rules based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's two cards:  

- **K1 (B)**:  
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 and 2 ↔ 3.  
  - **SPLIT**: Swap positions 3 ↔ 6.  
  - *Unobserved*: BOTH_RIGHT (no evidence in this trajectory).  

- **K2 (R)**:  
  - **BOTH_LEFT**: Swap positions 1 ↔ 5.  
  - **BOTH_RIGHT**: Swap positions 5 ↔ 4 and 6 ↔ 5 (left-shift R cards in the right half).  
  - *Unobserved*: SPLIT (no evidence in this trajectory).  

- **K3 (G)**:  
  - **SPLIT**: Swap positions 3 ↔ 6.  
  - **BOTH_LEFT**: Swap positions 2 ↔ 1 and 3 ↔ 2 (left-shift G cards in the left half).  
  - *Unobserved*: BOTH_RIGHT (no evidence in this trajectory).  

**Evidence**:  
- Observed in H15: K2 (BOTH_LEFT → 1↔5), K1 (BOTH_LEFT → 1↔4, 2↔3), K3 (SPLIT → 3↔6), K2 (BOTH_RIGHT → 5↔4, 6↔5), K1 (SPLIT → 3↔6).  
- Unresolved: No data for K3/BOTH_RIGHT or K2/SPLIT.  

**Applicability**: Use these rules to predict the next state for any key press in this instance.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two B cards are *SPLIT* (one in positions 1–3, one in 4–6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
  - Observed in **H16** steps 1 and 4.  
- **K2 (R)**:  
  - **BOTH_LEFT** (both R cards in positions 1–3): Rule `[5, 2, 3, 4, 1, 6]` (observed in H16 step 2).  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Rule `[5, 1, 2, 3, 4, 6]` (observed in H16 step 3).  

**Unresolved Cases:**  
- No evidence for **K1** with **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** with **BOTH_RIGHT**.  

**Observations:**  
- The trajectory confirms the rules for K1 (SPLIT) and K2 (BOTH_LEFT/SPLIT).  
- Failed to reach the goal within the budget, but individual steps align with the derived rules.  

**Action Plan:**  
Use the above rules for K1 and K2 in future tasks. Test unobserved branches (e.g., K1 with BOTH_LEFT) to refine the skill.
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