<trajectory_skill id="H01">


### Provisional Skill for Instance Q09

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch**  
   - When both red cards are in positions 1–3 and 4–6 (split), pressing **K1** swaps their positions:  
     - The **right red card** moves to **position 1**, and the **left red card** moves to **position 3**.  
   - *Evidence*: Trajectory H01, Step 1: Red cards at positions 2 (R27) and 4 (R61) → After K1, R61 (originally 4) moves to 1, R27 (originally 2) moves to 3.

2. **K2 (Blue) - SPLIT Branch**  
   - When both blue cards are split (one in 1–3, one in 4–6), pressing **K2** rotates the **left half** (positions 1–3) by moving the **third element** to position 1 and shifting others right.  
   - *Evidence*: Trajectory H01, Step 2: Blue cards at positions 3 (B81) and 6 (B87) → After K2, left half becomes [R27, R61, G99] (original positions 3, 1, 2).

3. **K3 (Green) - SPLIT Branch**  
   - When both green cards are split (one in 1–3, one in 4–6), pressing **K3** moves the **left green card** to position 4 and the **right green card** to position 6, **swapping their order**.  
   - *Evidence*: Trajectory H01, Step 3: Green cards at positions 3 (G99) and 5 (G39) → After K3, G39 (originally 5) moves to 4, G99 (originally 3) moves to 6.

4. **K3 (Green) - BOTH_RIGHT Branch**  
   - When both green cards are in positions 4–6, pressing **K3** swaps **positions 2 and 4**.  
   - *Evidence*: Trajectory H01, Step 4: Green cards at positions 4 (G39) and 6 (G99) → After K3, position 2 (R61) swaps with position 4 (G39).

**Unresolved Cases:**  
- No evidence for **K1** or **K2** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  
- Only one example for **K3** in **BOTH_RIGHT**; further testing needed to confirm the swap rule.  
- The goal state was not reached, so the full sequence of rules required to achieve it remains unverified.  

**Applicability:**  
Use these rules when the inspection color and branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) match the observed conditions. Avoid assuming rules not explicitly supported by the trajectory.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, press K1 to swap positions 3 and 6.  
  *Evidence*: Step 2 of H02: Before `[G57, R16, R43, B32, B23, G30]` → After `[G57, R16, G30, B32, B23, R43]`.  
- **K2 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), press K2 to move the left blue to position 5 and the right blue to position 4, while shifting G57 to position 1.  
  *Evidence*: Step 1 of H02: Before `[B23, R16, R43, B32, G57, G30]` → After `[G57, R16, R43, B32, B23, G30]`.  
- **K3 (G) - SPLIT**: When green cards are split, press K3 to swap positions 3 ↔ 4 and 5 ↔ 6.  
  *Evidence*: Final step of H02: Before `[B32, G57, B23, R43, G30, R16]` → After `[B32, G57, R43, G30, R16, B23]`.

**Unresolved Cases:**  
- **K1 (R) - SPLIT**: The rearrangement rule for K1 when red cards are split (e.g., one in 1–3 and one in 4–6) is not fully determined.  
- **K3 (G) - BOTH_LEFT/RIGHT**: No observations test K3 when both greens are in the same half.  

**Applicability:**  
Use the supported rules for confirmed branches. For unresolved cases, avoid assumptions and test via additional steps.  

**Trajectory Reference:** H02 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (Red):** When both red cards are in the **RIGHT** half (positions 4–6), the new queue becomes `[original[2], original[3], original[4], original[5], original[6], original[1]]`.  
  *(Observed in H03 step 1: transformed [B70, G69, G87, R42, B21, R99] → [G69, G87, R42, B21, R99, B70].)*

- **K2 (Blue):** When both blue cards are in the **RIGHT** half (positions 4–6), the left half (positions 1–3) is **rotated right by one**, and the right half remains unchanged.  
  *(Observed in H03 steps 3–4: transformed [R99, G69, G87, R42, B21, B70] → [G87, R99, G69, R42, B21, B70] and then to [G69, G87, R99, R42, B21, B70].)*

- **K3 (Green):** When both green cards are in the **LEFT** half (positions 1–3), the new queue becomes `[original[5], original[1], original[2], original[3], original[4], original[6]]`.  
  *(Observed in H03 step 2: transformed [G69, G87, R42, B21, R99, B70] → [R99, G69, G87, R42, B21, B70].)*

**Unresolved Cases:**
- Rules for **SPLIT** branches (one card in each half) for any key are untested in this trajectory.
- Rules for **K1** and **K3** when their target colors are in the **LEFT** or **SPLIT** positions are not established here.

**Applicability:**  
Use the above rules for the observed branches in future tasks. Avoid assumptions about untested scenarios (e.g., SPLIT or alternate branches).  

**Evidence:**  
- Trajectory H03 steps 1–4 confirm the rules for K1 (BOTH_RIGHT), K2 (BOTH_RIGHT), and K3 (BOTH_LEFT).  
- No conflicting observations in this trajectory.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q09

**Supported Rules:**

- **K3 (G):**
  - **SPLIT**: When one G is in positions 1–3 and the other in 4–6, move the left G to position 5 and the right G to position 6.  
    *Observed in H04 step 1: G64 (pos 3) → pos 5, G86 (pos 6) → pos 6.*
  - **BOTH_RIGHT**: When both Gs are in positions 4–6, move them to positions 2 and 4.  
    *Observed in H04 step 3: G86 (pos 4), G64 (pos 5) → pos 2 and 4.*
  - **BOTH_LEFT**: When both Gs are in positions 1–3, move them to positions 3 and 4.  
    *Observed in H04 step 6: G64 (pos 2), G86 (pos 3) → pos 3 and 4.*

- **K2 (B):**
  - **BOTH_LEFT**: When both Bs are in positions 1–3, move the second B to position 6.  
    *Observed in H04 step 2: B42 (pos 2) → pos 6.*
  - **SPLIT**: When one B is in positions 1–3 and the other in 4–6, move the left B to position 5.  
    *Observed in H04 step 4: B90 (pos 1) → pos 5.*

**Unresolved Cases:**
- **K2 (BOTH_RIGHT)**: No consistent rule established. In H04 step 5, pressing K2 with Bs in positions 5–6 resulted in swapping elements 1–2 with positions 3–4 (G64, G86 → R69, G64), but Bs remained in positions 5–6. This suggests a possible rule for K2 (BOTH_RIGHT) is to swap the first two elements with positions 3–4, but further evidence is needed to confirm.

**Applicability:**  
Apply the supported rules for K3 and K2 (BOTH_LEFT/SPLIT) based on the positions of their respective colors. For K2 (BOTH_RIGHT), avoid assuming a rule until more data is available.  

**Evidence:**  
- H04 steps 1, 3, 6 (K3 rules).  
- H04 steps 2, 4 (K2 rules).  
- H04 step 5 (K2 unresolved case).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**  
  - **SPLIT** (one red in positions 1–3, one in 4–6): Rearrange using source positions **[4, 1, 2, 3, 5, 6]**.  
  *(Observed in step 3 of trajectory H05.)*

- **K2 (Blue):**  
  - **SPLIT** (one blue in positions 1–3, one in 4–6): Rearrange using source positions **[5, 2, 3, 4, 1, 6]**.  
  - **BOTH_RIGHT** (both blues in positions 4–6): Rearrange using source positions **[3, 1, 2, 4, 5, 6]**.  
  *(Observed in steps 2 and 4 of trajectory H05.)*

- **K3 (Green):**  
  - **BOTH_LEFT** (both greens in positions 1–3): Rearrange using source positions **[5, 1, 2, 3, 4, 6]**.  
  *(Observed in step 1 of trajectory H05.)*

**Unresolved Cases:**  
- **K1** with **BOTH_LEFT** or **BOTH_RIGHT** (no observed data).  
- **K2** with **BOTH_LEFT** (no observed data).  
- **K3** with **SPLIT** or **BOTH_RIGHT** (no observed data).  

**Trajectory Evidence:**  
- **H05** confirms the above rules. Other possibilities remain untested and cannot be ruled out.  

**Application:**  
Use the above rules for applicable branches. Avoid assuming behavior for unobserved cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q09

**Key Rules Established:**

1. **K1 (Red):**
   - **Split (cards in both halves):** Swap positions 1 ↔ 4 and 2 ↔ 3.  
     *Observed in steps 2, 4, 5 (trajectory H06).*  

2. **K2 (Blue):**
   - **BOTH_RIGHT (cards in positions 4–6):** Rotate first three positions: 1→2, 2→3, 3→1.  
     *Observed in step 3 (trajectory H06).*  
   - **BOTH_LEFT (cards in positions 1–3):** Move the second card (position 2) to position 6, shifting positions 3–5 left by one.  
     *Observed in step 7 (trajectory H06).*  

3. **K3 (Green):**
   - **BOTH_RIGHT (cards in positions 4–6):** Swap position 4 ↔ 2.  
     *Observed in step 1 (trajectory H06).*  

**Unresolved Cases:**  
- K1’s behavior for **BOTH_LEFT** or **BOTH_RIGHT** (no observed steps).  
- K3’s behavior for **BOTH_LEFT** or **SPLIT** (no observed steps).  

**Evidence:**  
- Trajectory H06 confirms the rules for K1 (split), K2 (BOTH_LEFT and BOTH_RIGHT), and K3 (BOTH_RIGHT).  
- No contradictions in the tested cases.  

**Application:**  
Use the above rules for the tested branches. For unresolved cases, assume alternative rearrangements until further evidence is available.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**  
  When both red cards are in the *left half* (positions 1–3), **swap positions 1 and 2**.  
  *Evidence:* Step 3 (before: [R6, R73, ...] → after: [R73, R6, ...]).

- **K2 (Blue):**  
  When blue cards are *split* (one in positions 1–3, one in 4–6), **swap positions 1 and 5**.  
  *Evidence:* Steps 1 and 5 (e.g., before: [G59, ..., B53] → after: [R6, ..., G59, B53]; before: [R73, ..., B53] → after: [B53, ..., R73]).

- **K3 (Green):**  
  - *BOTH_RIGHT* (both green cards in positions 4–6): **swap positions 2 and 4**.  
    *Evidence:* Step 2 (before: [R73, ..., G97] → after: [R6, G97, ..., R73]).  
  - *SPLIT* (one green in 1–3, one in 4–6): **move left green (position 3) to 4, right green (position 5) to 6**.  
    *Evidence:* Step 4 (before: [G97, ..., G59] → after: [G97, ..., G59 moved to 4, G97 to 6]).

**Unresolved Cases:**  
- K3 behavior when green cards are *BOTH_LEFT* (positions 1–3) is untested.  
- K2 behavior when blue cards are *BOTH_LEFT* or *BOTH_RIGHT* is untested.  

**Applicability:**  
Use the above rules to guide key presses based on the current positions of the inspected color’s cards. Prioritize tested cases (e.g., K2 split, K3 split/BOTH_RIGHT).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill: Key Press Rearrangement Rules for Instance Q09**

- **K2 (B inspection)**  
  - **BOTH_LEFT**: When both B cards are in positions 1–3, rotate the left half **right** by one (e.g., positions 1→2→3→1) and the right half **left** by one (positions 4→5→6→4). *Observed in H08 step 1: [B68, B93, R14] → [B68, R14, G54] (left half rotated right), [G54, R93, G22] → [R93, G22, G54] (right half rotated left).*  
  - **SPLIT**: When B cards are split (one in 1–3, one in 4–6), swap the left B (position 1) with the right B (position 6), and shift the middle cards accordingly. *Observed in H08 step 2: B68 (pos 1) ↔ B93 (pos 6).*  
  - **BOTH_RIGHT**: When both B cards are in 4–6, rotate the **right half left** by one. *Observed in H08 step 3: [R93, B68, B93] → [R93, B68, B93] (no change, but left half [G22, R14, G54] rotated left to [G54, G22, R14].)*  

- **K3 (G inspection)**  
  - **BOTH_LEFT**: When both G cards are in 1–3, move the first non-G card (e.g., R14) to the end of the queue. *Observed in H08 step 4: [G54, G22, R14] → [B68, G54, G22] (R14 moved to position 6).*  

- **K1 (R inspection)**  
  - **BOTH_RIGHT**: When both R cards are in 4–6, rotate the **left half left** by one and the **right half right** by one. *Observed in H08 step 5: [B68, G54, G22] → [G54, G22, R14] (left rotated left), [R14, R93, B93] → [R93, B93, B68] (right rotated right).*  
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), move the left R to the front and the right R to the middle. *Observed in H08 step 6: R93 (pos 4) moved to front, R14 (pos 3) moved to pos 4.*  

**Unresolved Cases**:  
- The exact mechanism for K3's **BOTH_LEFT** and K2's **BOTH_RIGHT** (e.g., why the left half rotates in H08 step 3) remains ambiguous.  
- No evidence for **SPLIT** cases for K1 or K3.  

**Citations**:  
- Trajectory H08 steps 1–6 demonstrate the above rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (Red):** When both red cards are in the **right half** (positions 4–6), apply the permutation `[2, 3, 4, 5, 6, 1]` (rotating the first element to the end).  
- **K2 (Blue):**  
  - If both blue cards are in the **left half** (positions 1–3), apply `[1, 3, 4, 5, 6, 2]` (moving the second blue card to the end).  
  - If blue cards are **split** (one in left, one in right), apply `[5, 2, 3, 4, 1, 6]` (moving the left blue card to position 5).  
- **K3 (Green):**  
  - If both green cards are in the **left half** (positions 1–3), apply `[5, 1, 2, 3, 4, 6]` (moving the first green card to position 2).  
  - If green cards are **split** (one in left, one in right), apply `[1, 2, 4, 5, 6, 3]` (moving the right green card to position 3).  

**Applicability:**  
These rules are confirmed by trajectory **H09**, which applies the above permutations for each key and branch. For example, pressing **K2** on split blue cards (step 3) uses `[5, 2, 3, 4, 1, 6]`, and **K3** on split green cards (step 5) uses `[1, 2, 4, 5, 6, 3]`.  

**Unresolved Cases:**  
- **K1** has no observed behavior for **BOTH_LEFT** or **SPLIT** green/red cases.  
- **K2** and **K3** may have other untested scenarios (e.g., K2 on BOTH_RIGHT, K3 on BOTH_RIGHT).  

**Note:** The trajectory failed to reach the goal, but the rules are valid based on the evidence. Future attempts should apply these rules while exploring untested branches.  

Cite: Trajectory H09 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_RIGHT**: Left-rotate the queue by 1 (positions `[2,3,4,5,6,1]`).  
    *Evidence: Step 1 of H10 (before: [G31,B16,B48,R32,R47,G88] → after: [B16,B48,R32,R47,G88,G31]).*
  - **BOTH_LEFT**: Swap positions 3 and 6.  
    *Evidence: Step 3 of H10 (before: [B16,R47,R32,B48,G88,G31] → after: [B16,R47,G31,B48,G88,R32]).*
  - **SPLIT**: Unobserved; rule unknown.

- **K2 (Blue):**
  - **SPLIT**: Swap positions 1 and 5.  
    *Evidence: Step 4 of H10 (before: [B16,R47,G31,B48,G88,R32] → after: [G88,R47,G31,B48,B16,R32]).*
  - **BOTH_LEFT/BOTH_RIGHT**: Unobserved; rule unknown.

- **K3 (Green):**
  - **BOTH_RIGHT**: Swap positions 2 and 4.  
    *Evidence: Step 2 of H10 (before: [B16,B48,R32,R47,G88,G31] → after: [B16,R47,R32,B48,G88,G31]).*
  - **BOTH_LEFT/SPLIT**: Unobserved; rule unknown.

**Unresolved Cases:**  
No evidence exists for K1's SPLIT, K2's BOTH_LEFT/BOTH_RIGHT, or K3's BOTH_LEFT/SPLIT. These remain untested and could vary.  

**Applicability:**  
Use the above rules for their respective branches. If a key's branch is untested, avoid assuming its effect.  

**Trajectory Context:**  
Trajectory H10 confirms the rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_RIGHT). The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q09

**Supported Rules:**

1. **K2 (Blue) - Split Case (one blue card in left 1-3, one in right 4-6):**  
   - Swap **positions 1 and 5**.  
   - *Evidence:* Trajectory H11, step 2: Blue cards were at positions 2 (left) and 5 (right). After pressing K2, the card at position 1 (G87) moved to 5, and the card at 5 (B21) moved to 1.

2. **K3 (Green) - Split Case (one green card in left 1-3, one in right 4-6):**  
   - Swap **positions 3 and 4**, and **positions 5 and 6**.  
   - *Evidence:* Trajectory H11, step 3: Green cards were at positions 3 (left) and 5 (right). After pressing K3, the card at 3 (G69) moved to 4, and the card at 4 (R42) moved to 3. Similarly, the card at 5 (G87) moved to 6, and the card at 6 (R99) moved to 5.

3. **K2 (Blue) - Both Left Case (both blue cards in positions 1-3):**  
   - Move the **right blue card (position 2)** to position 6, and move the card at position 3 to position 2.  
   - *Evidence:* Trajectory H11, step 4: Blue cards were at positions 1 and 2 (both left). After pressing K2, the card at 2 (B70) moved to 6, and the card at 3 (R42) moved to 2.

**Unresolved Cases:**
- **K1 (Red) behavior** is not fully determined from the given trajectory. The observed steps for K1 (step 1) involve swapping the left red card (position 3) with position 4 and moving the card at position 4 (G87) to position 1, but this pattern is not repeated in other steps, leaving the rule ambiguous. Further data would be needed to confirm or refine this rule.

**Applicability:**
- The above rules apply when the inspection_colors map is {"K1": "R", "K2": "B", "K3": "G"} and the queue contains six distinct cards with each color appearing twice.  
- The rules are specific to the observed branch conditions (SPLIT, BOTH_LEFT, etc.) and should be applied accordingly.  

**Citations:**
- Trajectory H11, steps 2, 3, and 4.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q09

**Supported Rules:**  
1. **K1 (Red) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K1 swaps the second red card (position 3) with the blue card in position 4.  
   - *Evidence*: Trajectory H12, Step 1:  
     - **Before**: `["G99","R27","R61","B81","G39","B87"]`  
     - **After**: `["G99","R27","B87","B81","G39","R61"]`  
     - Red cards (R27, R61) in positions 2–3 → R61 (position 3) swapped with B81 (position 4).  

2. **K3 (Green) - SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K3 swaps the right green card with the card in position 5.  
   - *Evidence*: Trajectory H12, Step 2:  
     - **Before**: `["G99","R27","B87","B81","G39","R61"]`  
     - **After**: `["G99","R27","B81","G39","R61","B87"]`  
     - Green cards (G99 in 1, G39 in 5) → G39 (position 5) swapped with B81 (position 4).  

3. **K3 (Green) - BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 moves the second green card (position 3) to position 4 and shifts others left.  
   - *Evidence*: Trajectory H12, Step 4:  
     - **Before**: `["G99","R27","G39","R61","B87","B81"]`  
     - **After**: `["B87","G99","R27","G39","R61","B81"]`  
     - Green cards (G99 in 1, G39 in 3) → G39 (position 3) moves to position 4.  

**Applicability**:  
- Use K1 to resolve red card positions when both are in the left half.  
- Use K3 iteratively to adjust green cards based on their split/clustered state.  

**Unresolved Cases**:  
- No evidence for **K3 - BOTH_RIGHT** or **K2 (Blue)** rules in this trajectory.  
- No observed failure cases to rule out alternative permutations for K3 branches.  

**Trajectory ID**: H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (Red inspection):**  
  - When **BOTH_RIGHT** (both red cards in positions 4–6), the first card moves to the end, and the rest shift left.  
  - *Evidence:* Trajectory H13, Step 1: `["G23","B47","B8","R48","R68","G89"]` → `["B47","B8","R48","R68","G89","G23"]`.

- **K2 (Blue inspection):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3): Move the second blue card (position 2) to the end.  
    *Evidence:* H13, Step 2: `["B47","B8","R48","R68","G89","G23"]` → `["B47","R48","R68","G89","G23","B8"]`.  
  - **SPLIT** (one blue in left, one in right): Swap the left blue (position 1) with the fifth element.  
    *Evidence:* H13, Step 4: `["B47","G89","R68","R48","G23","B8"]` → `["G23","G89","R68","R48","B47","B8"]`.  
  - **BOTH_RIGHT** (both blue cards in positions 5–6): Swap positions 1 and 3.  
    *Evidence:* H13, Step 5: `["G23","G89","R68","R48","B47","B8"]` → `["R68","G23","G89","R48","B47","B8"]`.

**Unresolved Cases:**  
- No other instances of K1 or K2 in this trajectory confirm the rules for **BOTH_LEFT** or **SPLIT** for K1.  
- The **K3 (Green inspection)** action is not tested in this trajectory (no recorded steps for K3).

**Applicability:**  
Apply the above rules for K1 and K2 based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the inspected color. Use trajectory H13 as a reference for observed behavior.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q09

**Supported Rules:**

1. **K1 (R) - BOTH_RIGHT**:  
   When both R cards are in positions 4-6, rotate the first three positions right (e.g., [A, B, C] → [C, A, B]) and the last three left (e.g., [D, E, F] → [E, F, D]).  
   - **Evidence**: Steps 2 and 6 of trajectory H14.  
   - **Example**: In step 2, before: [G94, B72, G5, R22, B39, R63] → after: [B72, G5, R22, B39, R63, G94].

2. **K2 (B) - SPLIT**:  
   When one B card is in positions 1-3 and the other in 4-6, move the left B card (in 1-3) to position 6.  
   - **Evidence**: Steps 3 and 5 of trajectory H14.  
   - **Example**: In step 3, before: [B72, G5, R22, B39, R63, G94] → after: [R63, G5, R22, B39, B72, G94].

3. **K3 (G) - SPLIT**:  
   When one G card is in positions 1-3 and the other in 4-6, move the right G card to the middle of its half:  
   - If in positions 4-6, move to position 5.  
   - If in positions 1-3, move to position 3.  
   - **Evidence**: Steps 1 and 4 of trajectory H14.  
   - **Example**: In step 1, before: [G94, B72, R63, G5, R22, B39] → after: [G94, B72, G5, R22, B39, R63] (G5 moved from position 4 → 3).

**Unresolved Cases**:  
- **K3 (G) - BOTH_LEFT or BOTH_RIGHT**: No observations in H14.  
- **K1 (R) - SPLIT or BOTH_LEFT**: No observations in H14.  
- **K2 (B) - BOTH_LEFT or BOTH_RIGHT**: No observations in H14.  

**Trajectory**: H14 (ID: H14) confirms these rules for the observed branches.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Q09

**Supported Rules:**
- **K1 (Red):**  
  - **BOTH_LEFT**: When both red cards are in positions 1–3, the second red card (position 3) is moved to position 6, and the rest of the queue shifts left.  
  - *Evidence*: Step 5 of H15 (before: [R16, B23, R43, ...] → after: [R16, G30, G57, ...]).

- **K2 (Blue):**  
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, the second blue card (position 2 or 3) is moved to position 6, and the rest of the queue shifts left.  
  - *Evidence*: Steps 1–2 of H15 (before: [B23, R16, B32, ...] → after: [B23, B32, R43, ...]; then [B23, R43, G57, ...]).

- **K3 (Green):**  
  - **SPLIT**: When green cards are split (one in positions 1–3, one in 4–6), the green card in the second half (position 4) moves to position 3, and the green card in the first half (position 3) moves to position 6.  
  - *Evidence*: Step 3 of H15 (before: [B23, R43, G57, G30, ...] → after: [B23, R43, G30, R16, ...]).  
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, the first green card (position 4) moves to position 2, and the rest shift left.  
  - *Evidence*: Step 4 of H15 (before: [B23, R43, G30, R16, ...] → after: [B23, G30, R43, ...]).

**Unresolved Cases:**  
- K1 with **SPLIT** or **BOTH_RIGHT** (no observed steps).  
- K3 with **BOTH_LEFT** (no observed steps).  

**Application:**  
Use the above rules for the respective keys and branches. If a branch is untested (e.g., K1 with SPLIT), avoid assuming its behavior.  

**Trajectory Reference:**  
- *H15* (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red)**  
  - **BOTH_LEFT**: Swap positions 3 and 6.  
    *(Observed in step 7: G14 and G16 swapped positions 3 and 6.)*  
  - **SPLIT**: Move the left Red card (positions 1–3) to position 3.  
    *(Observed in step 2: R89 moved from position 2 to 3.)*  
  - **BOTH_RIGHT**: Move Red cards from positions 4 and 6 to positions 3 and 5.  
    *(Observed in step 4: R46 and R89 moved from positions 4 and 6 to 3 and 5.)*  

- **K2 (Blue)**  
  - **SPLIT**: Move the left Blue card (positions 1–3) to position 5.  
    *(Observed in step 5: B82 moved from position 1 to 5.)*  
  - **BOTH_RIGHT**: Swap positions 1 and 2.  
    *(Observed in step 6: R89 and R46 swapped positions 1 and 2.)*  
    *(Note: Step 8 contradicts this, suggesting possible variability or missing data.)*  

- **K3 (Green)**  
  - **BOTH_LEFT**: Swap positions 1 and 5, and move Green cards to positions 3 and 4.  
    *(Observed in step 1: B82 moved to position 1, G14 and G16 moved to 3 and 4.)*  
  - **SPLIT**: Move the right Green card (positions 4–6) to position 3, and swap the third element with the sixth.  
    *(Observed in step 3: G14 moved to position 3, R89 moved to position 6.)*  

**Unresolved Cases:**  
- The effect of **K2 (Blue)** with **BOTH_RIGHT** is inconsistent (step 6 vs. step 8). Further data is needed to confirm the rule.  
- **K3 (Green)** with **BOTH_RIGHT** is not observed in this trajectory.  

**Trajectory Evidence:**  
- Trajectory H16 confirms the above rules for K1, K2 (SPLIT), and K3 (BOTH_LEFT/SPLIT).  
- The terminal reward of 0 indicates the goal was not reached, but individual steps align with the inferred rules.  

**Application:**  
Use the above rules to predict queue rearrangements for future tasks in this instance. Verify **K2 (BOTH_RIGHT)** with additional observations.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q09

**Supported Rules:**

1. **K1 (R) - Split (positions 3 and 5):**  
   - Move the **left R card (position 3)** to **position 4**.  
   - The **right R card (position 5)** remains in place.  
   - *Observed in step 5 of trajectory H17.*

2. **K2 (B) - Split (positions 3 and 5):**  
   - Move the **right B card (position 5)** to **position 1**.  
   - The **left B card (position 3)** remains in place.  
   - *Observed in step 2 of trajectory H17.*

3. **K3 (G) - Split (positions 3 and 5):**  
   - Move the **left G card (position 3)** to **position 4**.  
   - Move the **right G card (position 5)** to **position 6**.  
   - *Observed in step 1 of trajectory H17.*

---

**Unresolved Cases:**

- **K2 (B) - BOTH_LEFT (positions 1 and 3 or 1 and 2):**  
  - In step 3 of H17, pressing K2 with B cards at positions 1 and 3 moved the second B (position 3) to position 2.  
  - In step 4 of H17, pressing K2 with B cards at positions 1 and 2 moved the second B (position 2) to position 6.  
  - **Contradiction:** The same key/branch yields inconsistent results. Further evidence is needed to resolve this ambiguity.

- **K1 (R) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

- **K2 (B) - BOTH_RIGHT:**  
  - Not tested in this trajectory.

- **K3 (G) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

---

**Action Plan:**  
- Prioritize **K1 (R)** and **K3 (G)** actions when cards are **split** (SPLIT branch).  
- For **K2 (B)**, use with caution when cards are **BOTH_LEFT** (inconsistent outcomes observed).  
- Avoid assuming rules for untested branches (e.g., K2 BOTH_RIGHT, K1/BOTH_LEFT).  

**Trajectory Evidence:**  
- Trajectory H17 (steps 1–5) confirms rules for K1/SPLIT, K2/SPLIT, K3/SPLIT.  
- Contradictory outcomes in K2/BOTH_LEFT (steps 3–4) indicate unresolved behavior.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q09

**Supported Rules:**

1. **K1 (Red) - BOTH_LEFT**  
   - When both red cards are in positions 1–3, swap **position 3** (second red) with **position 6** (last card).  
   - *Evidence*: Trajectory H18, Step 1: R85 (pos 3) ↔ B17 (pos 6).

2. **K1 (Red) - SPLIT**  
   - When one red is in positions 1–3 and the other in 4–6, rotate the first three positions left (pos 4→1, pos 1→2, pos 2→3) and move the left red (pos 3) to **position 4**.  
   - *Evidence*: Trajectory H18, Step 4: [B78, B17, R49, G21, R85, G44] → [G21, B78, B17, R49, R85, G44].

3. **K3 (Green) - BOTH_RIGHT**  
   - When both green cards are in positions 4–6, swap **position 2** (first non-green in left) with **position 4** (first green in right).  
   - *Evidence*: Trajectory H18, Step 2: R49 (pos 2) ↔ G44 (pos 4).

4. **K2 (Blue) - BOTH_LEFT**  
   - When both blue cards are in positions 1–3, swap **position 2** (non-blue) with **position 3** (second blue), and move **position 4** (non-blue) to **position 3**.  
   - *Evidence*: Trajectory H18, Step 3: G44 (pos 2) ↔ B17 (pos 3), R49 (pos 4) → pos 3.

**Unresolved Cases:**  
- No observations for K1 (BOTH_RIGHT), K2 (SPLIT), or K3 (SPLIT). These cases remain untested and require further exploration.  

**Applicability:**  
- The above rules apply to the observed conditions in trajectory H18. Use them to guide key presses in similar states, but avoid assuming their validity in untested scenarios.  

**Cited Trajectory:**  
- H18: Steps 1–4 demonstrate the rules for K1 (BOTH_LEFT/SPLIT), K3 (BOTH_RIGHT), and K2 (BOTH_LEFT).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q09

**Supported Rules:**
- **K2 (B):**
  - **BOTH_RIGHT:** Rotate the first three positions left by one (e.g., `1→2→3→1`).
    - Observed in step 1: `["G28","R37","R79",...]` → `["R79","G28","R37",...]`.
  - **SPLIT:** Swap positions 1 and 5 (e.g., `B49` and `B79` in step 4).

- **K1 (R):**
  - **BOTH_LEFT:** Swap positions 3 and 6 (e.g., `R37` and `G49` in step 2).
  - **BOTH_RIGHT:** Rotate the first three positions left by one and swap positions 4 and 5 (e.g., step 7: `["G49","B49","G28",...]` → `["B49","G28","B79","R37",...]`).

- **K3 (G):**
  - **SPLIT:** Rotate positions 3–6 left by one (e.g., step 6: `["R79","G28","G49",...]` → `["G28","B79","R37","R79",...]`).

**Unresolved Cases:**
- **K1 (R):** The **SPLIT** case (step 5) shows inconsistent behavior. The first three positions shift (`["B49","R79","G28",...]` → `["G49","B49","R79",...]`), but the exact rule (e.g., rotation or swap) is not fully confirmed. Further data would clarify this.

**Applicability:**
- These rules apply to the observed trajectory `H19`, where the goal was reached via these actions. Unconfirmed rules (e.g., K1 SPLIT) require additional testing.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (R):** When the two red cards are **SPLIT** (one in left half, one in right), **swap positions 1 and 4**.  
  - *Evidence:* Trajectory H20 steps 3 and 4 (K1 pressed with SPLIT, swapping positions 1 and 4).

- **K2 (B):** When the two blue cards are **BOTH_RIGHT** (both in positions 4–6), **rotate the first three positions left by two steps** (e.g., [A,B,C] → [C,A,B]).  
  - *Evidence:* Trajectory H20 steps 1 and 2 (K2 pressed with BOTH_RIGHT, rotating first three positions).

- **K3 (G):** When the two green cards are **SPLIT** (one in left half, one in right), **rotate positions 3–6 left by one step** (e.g., [A,B,C,D] → [B,C,D,A]).  
  - *Evidence:* Trajectory H20 step 5 (K3 pressed with SPLIT, rotating positions 3–6).

**Unresolved Cases:**  
- No evidence for K1 with **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for K2 with **SPLIT** or **BOTH_LEFT**.  
- No evidence for K3 with **BOTH_LEFT** or **BOTH_RIGHT**.  

**Applicability:**  
Use the above rules when the observed card positions match the branch conditions. Unobserved branches (e.g., K2 with SPLIT) remain undefined by this trajectory.
</trajectory_skill>