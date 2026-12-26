<trajectory_skill id="H01">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B) - BOTH_LEFT**: Swap positions 2 and 5.  
  *(Observed in H01 step 1: B cards in positions 1 and 3 → G79 (pos 2) and G68 (pos 5) swapped.)*

- **K2 (G) - SPLIT**: Swap positions 3 and 6.  
  *(Observed in H01 steps 2 and 5: G cards in positions 2 and 5 (step 2) or 2 and 6 (step 5) → positions 3 and 6 swapped.)*

- **K3 (R) - SPLIT**: Rotate positions 4 → 5 → 6 clockwise.  
  *(Observed in H01 steps 3 and 4: R cards in positions 3 and 4 (step 3) or 3 and 6 (step 4) → positions 4, 5, 6 cycled.)*

**Unresolved Cases:**  
- No evidence for K1 (B) with BOTH_RIGHT or SPLIT.  
- No evidence for K2 (G) with BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 (R) with BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
Apply the above rules when the corresponding key is pressed and the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed card positions. Unresolved cases should be treated as unknown until further evidence is available.  

**Trajectory Evidence:**  
- H01 steps 1–5 confirm the rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q02

**Supported Rules:**

- **K1 (B):**
  - **BOTH_LEFT**: Swap positions 2 and 5 (e.g., H02 step2: B89 at pos2 → pos5, R26 at pos5 → pos2).
  - **SPLIT**: Swap positions 3 and 4 (e.g., H02 step3: B24 at pos3 → pos4, R43 at pos4 → pos1; note: this step also involves a rotation of the first three positions, but the key swap is between pos3 and pos4).
  - **BOTH_RIGHT**: Swap positions 3 and 6 (e.g., H02 step5: G50 at pos3 → pos6, R26 at pos6 → pos5).

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 2 and 6 (e.g., H02 step1: G50 at pos2 → pos6, R26 at pos5 → pos2).
  - **SPLIT**: Swap positions 3 and 6 (e.g., H02 step4: G50 at pos6 → pos3, R26 at pos3 → pos6).

- **K3 (R):**
  - **SPLIT**: Swap positions 4 and 5 (e.g., H02 step6: R26 at pos5 → pos4, B89 at pos4 → pos5).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) is determined by the positions of the two inspected cards (B, G, or R) in the queue.
- The rules are consistent with all transitions in trajectory H02, which successfully reached the goal.

**Unresolved Cases:**
- **K1 (B) SPLIT**: The observed step (H02 step3) involves a rotation of the first three positions in addition to the pos3 ↔ pos4 swap. This may indicate a more complex rule or a secondary effect not fully captured by the current observations. Further evidence is needed to confirm or refine this behavior.

**Citations:**
- H02 step2: K1 (BOTH_LEFT) swaps pos2 ↔ pos5.
- H02 step3: K1 (SPLIT) swaps pos3 ↔ pos4 (with additional rotation).
- H02 step5: K1 (BOTH_RIGHT) swaps pos3 ↔ pos6.
- H02 step1: K2 (BOTH_LEFT) swaps pos2 ↔ pos6.
- H02 step4: K2 (SPLIT) swaps pos3 ↔ pos6.
- H02 step6: K3 (SPLIT) swaps pos4 ↔ pos5.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q02

**Supported Rules:**
- **K3 (R):** When both red cards are in the left half (positions 1-3), pressing K3 swaps them and moves them to the front. For example, in trajectory H03, pressing K3 with reds at positions 1 and 3 (R84, R30) results in R30 and R84 moving to positions 1 and 2, respectively. A subsequent press with reds in positions 1 and 2 (R30, R84) shifts them to positions 2 and 3, with the third position card (G64) moving to position 1. This suggests a left-half rotation rule for K3 when both reds are in the left half.
  
- **K1 (B):** When both blue cards are in the right half (positions 4-6), pressing K1 moves them to positions 3 and 5. For instance, in trajectory H03, pressing K1 with blues at positions 4 (B65) and 6 (B96) results in B65 moving to position 3 and B96 to position 5. When blues are split (e.g., positions 3 and 5), pressing K1 moves them to positions 4 and 5, respectively.

- **K2 (G):** When both green cards are in the left half (positions 1-3), pressing K2 moves the second green card to the end (position 6). In trajectory H03, pressing K2 with greens at positions 1 (G98) and 2 (G64) results in G64 moving to position 6, while G98 remains at position 1.

**Applicability:**
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key based on the positions of the inspected color's cards. For example, K1's rule for BOTH_RIGHT (blues in positions 4-6) and SPLIT (blues in positions 3 and 5) is supported by trajectory H03.

**Unresolved Cases:**
- The exact behavior of K3 when both reds are in the left half but not in positions 1 and 3 (e.g., positions 2 and 3) is not tested in the provided trajectory. Similarly, K2's behavior when greens are in the right half or split is not observed here. These cases require further data to confirm or refute the rules.

**Evidence:**
- Trajectory H03 demonstrates the above rules through steps involving K1, K2, and K3. For example, K3's left-half rotation and K1's right-to-middle movement of blues are directly observed. The terminal reward of 1 confirms that these rules contributed to achieving the goal.
</trajectory_skill>

<trajectory_skill id="H04">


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
</trajectory_skill>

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

<trajectory_skill id="H07">


### Skill for Instance Q02

**Supported Rules:**

- **K1 (B) - SPLIT**: When the two blue cards are in different halves (one in positions 1-3, the other in 4-6), the blue card from the right half moves to position 1, and the blue card from the left half moves to position 2. The rest of the queue shifts right.  
  *Observed in H07 step 1: Initial blues at positions 1 and 4 → after K1, blues at 1 and 2.*

- **K2 (G) - BOTH_RIGHT**: When both green cards are in the right half (positions 4-6), they swap positions, with the green card in position 5 moving to the front (position 1), and the green card in position 4 moving to position 5.  
  *Observed in H07 step 2: Initial greens at positions 4 and 5 → after K2, greens at 1 and 5.*

- **K2 (G) - SPLIT**: When one green is in the left half (positions 1-3) and the other in the right (positions 4-6), the green card from the right half moves to position 3.  
  *Observed in H07 step 4: Initial greens at positions 1 and 6 → after K2, green at position 3.*

- **K2 (G) - BOTH_LEFT**: When both green cards are in the left half (positions 1-3), pressing K2 has no effect.  
  *Observed in H07 step 5: Initial greens at positions 1 and 3 → after K2, queue unchanged.*

**Unresolved Cases:**
- **K1 (B) - BOTH_LEFT**: Only one observed case (H07 step 3) where the blue card from position 2 moved to position 5. No further data to confirm if this is a general rule or a one-time effect.
- **K1 (B) - BOTH_RIGHT**: Not observed in the trajectory; behavior unknown.

**Applicability:**  
Use the above rules for K1 and K2 based on the color distribution in the queue. For K1, prioritize checking if the two blue cards are split or both in the left half. For K2, check if greens are split, both in the right, or both in the left. Apply the corresponding rearrangement. Unresolved cases (K1-BOTH_RIGHT, K1-BOTH_LEFT beyond one example) should be treated cautiously or avoided unless further data is available.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q02

**Observed Rules:**

- **K1 (Blue):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 5 (observed in step 5 of H08).
  - **SPLIT**: Swap positions 1 ↔ 4 and 2 ↔ 3 (observed in steps 3, 4, and 6 of H08).

- **K2 (Green):**
  - **SPLIT**: Swap positions 3 ↔ 6 (observed in step 1 of H08).

- **K3 (Red):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (observed in step 2 of H08).

**Applicability:**
- These rules apply to the observed branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) for each key based on the trajectory H08. The rules are derived from transitions where the key press directly altered the queue structure.

**Unresolved Cases:**
- **K2** has no observed data for **BOTH_LEFT** or **BOTH_RIGHT** branches.
- **K3** has no observed data for **SPLIT** or **BOTH_LEFT** branches.
- **K1**'s **BOTH_RIGHT** branch is untested (no instance where blue cards are both in positions 4–6).

**Caveats:**
- Single examples (e.g., K2’s SPLIT rule) do not confirm universal behavior; further testing is needed for unobserved branches.
- The trajectory H08 failed to reach the goal, but individual steps align with the derived rules.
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

<trajectory_skill id="H10">


### Skill for Instance Q02

**Supported Rules:**
- **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 swaps positions **1 ↔ 4**.  
  *Evidence*: In trajectory H10, initial queue had R98 (pos 4) and R93 (pos 6). After K3, R98 moved to pos 1, and B13 (originally pos 1) moved to pos 4.  

- **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 swaps **pos 1 ↔ 4** and **pos 2 ↔ 3**.  
  *Evidence*: In H10, after K3, B64 (pos 3) and B13 (pos 4) were split. Pressing K1 swapped pos 1 (R98) ↔ 4 (B13) and pos 2 (G23) ↔ 3 (B64).  

**Unresolved Cases:**
- **K1 (B) - BOTH_LEFT**: No observed behavior. The trajectory only tested K1 with split B cards.  
- **K1 (B) - BOTH_RIGHT**: Not tested.  
- **K2 (G)**: No steps involved K2 in this trajectory.  

**Applicability:**  
Use the above rules for the tested conditions. For untested scenarios (e.g., K1 with both B cards in the same half or K2), no conclusions can be drawn from this data.  

**Trajectory Reference:**  
- *H10* confirms the rules for K3 (BOTH_RIGHT) and K1 (SPLIT).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q02

**Supported Rules:**
1. **K3 (Red inspection) - BOTH_LEFT**:  
   When both red cards are in positions 1–3 (BOTH_LEFT), rotate the first three positions **right by one**.  
   - Example: In trajectory H11, pressing K3 on `[R17, R88, B38, ...]` → `[B38, R17, R88, ...]`.  
   - Confirmed by steps 2 and 3 of H11.

2. **K1 (Blue inspection) - BOTH_RIGHT**:  
   When both blue cards are in positions 4–6 (BOTH_RIGHT), **swap positions 3 ↔ 4** and **positions 5 ↔ 6**.  
   - Example: In H11, pressing K1 on `[..., G26, B38, G76, B10]` → `[..., B38, G76, B10, G26]`.  
   - Confirmed by step 1 of H11.

**Unresolved Cases:**  
- **K2 (Green inspection)**: Only one instance observed (step 4 of H11) where both green cards were in the right half (BOTH_RIGHT). The action moved `B10` (position 5) to the front, but the exact rearrangement rule is **untested** due to insufficient data. The observed effect may not generalize without further examples.

**Terminal Outcome:**  
The trajectory failed to reach the goal within the budget (reward = 0), but intermediate steps confirm the rules for K1 and K3. K2’s behavior remains uncertain.  

**Cited Trajectory:**  
- H11: Steps 1 (K1), 2–3 (K3), and 4 (K2).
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

<trajectory_skill id="H13">


### Skill for Instance Q02

**Supported Rules:**

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions **2 ↔ 6** when both G cards are in positions 1–3.  
    *Evidence: Trajectory H13, steps 3 and 5.*  
  - **SPLIT**: Swap positions **3 ↔ 6** when one G is in positions 1–3 and the other in 4–6.  
    *Evidence: Trajectory H13, step 3.*  

- **K3 (R):**
  - **SPLIT**: Move the rightmost R card to position **6**, and the card immediately before it (position 4 or 5) moves to the previous position of the R.  
    *Evidence: Trajectory H13, steps 1, 2, and 6.*  

**Unresolved Cases:**
- **K3 (R):** No observed behavior for **BOTH_LEFT** or **BOTH_RIGHT** branches (both R cards in the same half).  
- **K1 (B):** No evidence provided for its rearrangement rules.  

**Applicability:**  
- Apply the above rules for K2 and K3 based on the branch determined by the positions of their assigned colors (G for K2, R for K3).  
- Avoid assuming rules for untested branches (e.g., K3’s BOTH_LEFT/BOTH_RIGHT).  

**Cited Trajectory:**  
- H13: Observed transitions confirm the rules for K2 and K3 in SPLIT and BOTH_LEFT cases.  

**Note:** The trajectory does not test all possible branches for K3 or K1, so their full behavior remains uncertain.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q02

**Supported Rules:**

- **K1 (inspects B):**
  - **SPLIT** (B cards in positions 3 and 5): Rotate the first four positions **left by one** (positions 1→2→3→4→1).  
    *Evidence*: Trajectory H14, step 2: `[G58, R63, B52, R79, B99, G43]` → `[R79, G58, R63, B52, B99, G43]`.
  - **BOTH_RIGHT** (B cards in positions 4 and 5): Swap positions 3 and 4, and move the card from position 6 to position 5.  
    *Evidence*: Trajectory H14, step 3: `[R79, G58, R63, B52, B99, G43]` → `[R79, G58, B52, B99, G43, R63]`.

- **K2 (inspects G):**
  - **BOTH_RIGHT** (G cards in positions 5 and 6): Move the leftmost G to position 1, shifting the first four cards right.  
    *Evidence*: Trajectory H14, step 1: `[R63, B52, R79, B99, G58, G43]` → `[G58, R63, B52, R79, B99, G43]`.
  - **SPLIT** (G cards in positions 2 and 5): Swap positions 3 and 6.  
    *Evidence*: Trajectory H14, step 4: `[R79, G58, B52, B99, G43, R63]` → `[R79, G58, R63, B99, G43, B52]`.

- **K3 (inspects R):**
  - **BOTH_LEFT** (R cards in positions 1 and 3): Swap positions 1 and 2.  
    *Evidence*: Trajectory H14, step 5: `[R79, G58, R63, B99, G43, B52]` → `[R63, R79, G58, B99, G43, B52]`.

**Unresolved Cases:**  
- No evidence for K1 on BOTH_LEFT or K2 on BOTH_LEFT.  
- K1's rule for BOTH_RIGHT may involve more than just swapping positions 3 and 4 (e.g., position 6 movement).  
- K2's SPLIT rule (swap 3 and 6) assumes the G cards are in positions 2 and 5; untested for other SPLIT configurations.  

**Action Plan:**  
Apply the above rules for the inspected color and branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the current queue. Unresolved cases should be treated as unknown and may require further testing.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q02

**Supported Rules:**
- **K1 (B inspection)**: When both B cards are in positions 1–3 (**BOTH_LEFT**), swap positions 2 and 5.  
  - Observed in steps:  
    - Before: `["B13","R93","B64","G99","G23","R98"]` → After: `["B13","G99","B64","R98","R93","G23"]` (Trajectory H15, step 5).  
    - Confirmed in earlier step: `["B13","G23","B64","G99","R93","R98"]` → `["B13","R93","B64","G99","G23","R98"]` (Trajectory H15, step 3).  

- **K2 (G inspection)**: When G cards are split (one in 1–3, one in 4–6), swap positions 3 and 6.  
  - Observed in step:  
    - Before: `["B13","G23","R98","B64","G99","R93"]` → After: `["B13","G23","B64","G99","R93","R98"]` (Trajectory H15, step 2).  

- **K3 (R inspection)**: When R cards are split (one in 1–3, one in 4–6), swap positions 4 and 5.  
  - Observed in step:  
    - Before: `["B13","G23","R98","B64","G99","R93"]` → After: `["B13","G23","R98","G99","R93","B64"]` (Trajectory H15, step 1).  

**Unresolved Case:**  
- **K3 (R inspection)**: The second observed split (R cards in positions 2 and 5) does not align with the above rule (Trajectory H15, step 4). This may indicate either:  
  - A different rule for K3 when R cards are in positions 2 and 5 (not yet observed), or  
  - A misclassification of the branch (e.g., "SPLIT" might require stricter criteria).  

**Applicability:**  
- Use the confirmed rules for K1 and K2. For K3, apply the swap of positions 4 and 5 when R cards are split (as observed in step 1), but note the discrepancy in step 4 requires further validation.  

**Citations:**  
- Trajectory H15, steps 1–6.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When the two B cards are **SPLIT** (one in positions 1–3, one in 4–6), the rearrangement is `[4, 1, 2, 3, 5, 6]` (moves the left B to position 1, swaps the first three cards, and leaves the right B in position 6). Observed in steps 3 and 6 of trajectory **H16**.
- **K2 (G)**: When the two G cards are **BOTH_LEFT** (positions 1–3), the rearrangement is `[1, 3, 4, 5, 6, 2]` (swaps the two G cards and moves the second to the end). Observed in step 1 of **H16**.
- **K3 (R)**: 
  - **SPLIT** (one R in 1–3, one in 4–6): Rearrangement is `[1, 2, 3, 5, 6, 4]` (moves the right R to position 6). Observed in steps 2 and 5 of **H16**.
  - **BOTH_RIGHT** (both R in 4–6): Rearrangement is `[4, 2, 3, 1, 5, 6]` (moves the first R in the right half to position 1). Observed in step 4 of **H16**.

**Unresolved Cases:**
- **K1 (B)**: No observed cases for **BOTH_LEFT** or **BOTH_RIGHT** branches. These remain untested.
- **K2 (G)**: Only **BOTH_LEFT** is observed; **SPLIT** and **BOTH_RIGHT** are untested.
- **K3 (R)**: No other branches or additional examples to confirm consistency beyond **SPLIT** and **BOTH_RIGHT**.

**Trajectory Evidence:**
- **H16** confirms the rules for K1 (SPLIT), K2 (BOTH_LEFT), and K3 (SPLIT and BOTH_RIGHT). The terminal reward of 1 validates the rules led to the goal.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When the two B cards are **split** (one in positions 1–3, one in 4–6), the **right B** moves to **position 1**, and the **left B** moves to **(original position + 1)**.  
  *Observed in steps 1 and 3 (H17).*
- **K2 (G)**:  
  - **Split**: The **left G** moves to **position 5**, and the **right G** remains.  
    *Observed in step 5 (H17).*  
  - **BOTH_RIGHT**: The **left G** moves to **position 1**, and the **right G** remains.  
    *Observed in step 7 (H17).*  
- **K3 (R)**: When the two R cards are **split**, the **left R** moves to **position 1**, and the **right R** remains.  
  *Observed in steps 2 and 4 (H17).*

**Applicability:**  
- These rules apply to the specific branch (SPLIT, BOTH_LEFT, or BOTH_RIGHT) determined by the positions of the two cards of the inspected color.  
- The rules are **not tested** for **BOTH_LEFT** scenarios (e.g., both B cards in positions 1–3, or both G/R cards in positions 4–6) in this trajectory.

**Unresolved Cases:**  
- **BOTH_LEFT** for any key (e.g., both B cards in positions 1–3, both G cards in positions 1–3, etc.) are **not observed** in the provided trajectory.  
- No evidence rules out alternative explanations for these untested cases.  

**Example:**  
In step 7 (H17), pressing **K2 (G)** with **BOTH_RIGHT** (G68 at 5, G79 at 6) results in G68 moving to position 1, confirming the rule for K2 BOTH_RIGHT.  

This skill generalizes the observed behavior for the given instance.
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

<trajectory_skill id="H19">


### Skill for Instance Q02

**Supported Rules:**
- **K1 (inspects B):**  
  - When **BOTH_LEFT** (both blue cards in positions 1–3), **swap positions 2 and 5**.  
  - *Evidence:* Step 3 of H19: Before `[R21, B47, B93, G74, R28, G31]` → After `[R21, R28, B93, G74, B47, G31]`.

- **K2 (inspects G):**  
  - When **SPLIT** (one green in 1–3, one in 4–6), **swap positions 3 and 6**.  
  - *Evidence:* Step 2 of H19: Before `[R21, B47, G31, G74, R28, B93]` → After `[R21, B47, B93, G74, R28, G31]`.

- **K3 (inspects R):**  
  - When **BOTH_RIGHT** (both red cards in 4–6), **swap positions 1 and 4**.  
    - *Evidence:* Step 1 of H19: Before `[G74, B47, G31, R21, R28, B93]` → After `[R21, B47, G31, G74, R28, B93]`.  
  - When **BOTH_LEFT** (both red cards in 1–3), **rotate first three positions left** (1→2, 2→3, 3→1).  
    - *Evidence:* Step 4 of H19: Before `[R21, R28, B93, G74, B47, G31]` → After `[B93, R21, R28, G74, B47, G31]`.

**Applicability:**  
- These rules apply to the observed branch cases in H19.  
- Unresolved cases: No evidence for other branches (e.g., K1/BOTH_RIGHT, K2/BOTH_LEFT, K3/SPLIT) in this trajectory.  

**Untested Possibilities:**  
- Rules for other branches (e.g., K1/BOTH_RIGHT) remain unconfirmed.  
- The same key/branch may have different rules in other instances.  

**Cited Trajectory:** H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q02

**Supported Rules:**

1. **K1 (B) - BOTH_RIGHT**  
   When both blue cards are in positions 4–6, pressing K1 moves them left by one position (e.g., from positions 5–6 to 4–5). The card originally in position 3 shifts to position 6.  
   - *Evidence*: Trajectory H20, steps 2 and 3.  

2. **K2 (G) - BOTH_LEFT**  
   When both green cards are in positions 1–3, pressing K2 moves them to the front (positions 1–2). The rest of the queue shifts right, with the card originally in position 2 moving to position 6.  
   - *Evidence*: Trajectory H20, step 1.  

**Unresolved Cases:**  
- **K3 (R)**: No consistent rule is established from the trajectory. The only observed action (step 4) involved swapping position 1 (G81) with position 4 (B33) when both R cards were in the right half, but this may be coincidental or require further data.  
- **K1 (B) - SPLIT** and **K2 (G) - SPLIT**: No observed actions in the trajectory for these branches.  
- **K3 (R) - BOTH_LEFT/SPLIT**: No observed actions for these branches.  

**Applicability:**  
Use the above rules for their respective conditions. Avoid assumptions about K3 until more evidence is available.  

**Trajectory Cited:** H20.
</trajectory_skill>