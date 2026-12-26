<trajectory_skill id="H01">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B - Blue):**
   - **BOTH_LEFT (both B cards in positions 1–3):** Rearrange using source positions `[4, 1, 2, 3, 5, 6]` (e.g., step H01-1).
   - **SPLIT (one B in 1–3, one in 4–6):** Rearrange using `[1, 2, 4, 5, 6, 3]` (e.g., step H01-4).
   - **BOTH_RIGHT (both B in 4–6):** Rearrange using `[1, 4, 3, 2, 5, 6]` (e.g., step H01-5).

2. **K2 (R - Red):**
   - **BOTH_LEFT (both R in 1–3):** Rearrange using `[5, 2, 3, 4, 1, 6]` (e.g., steps H01-6, H01-8).
   - **BOTH_RIGHT (both R in 4–6):** Rearrange using `[1, 3, 4, 5, 6, 2]` (e.g., step H01-3).

3. **K3 (G - Green):**
   - **SPLIT (one G in 1–3, one in 4–6):** Rearrange using `[1, 2, 6, 4, 5, 3]` (e.g., step H01-2).
   - **BOTH_RIGHT (both G in 4–6):** No change observed (step H01-7), but this case remains unresolved.

**Unresolved Cases:**
- **K3 (G)** when both cards are in the left (BOTH_LEFT) or when both are in the right (BOTH_RIGHT) in other contexts. The latter (BOTH_RIGHT) shows no change in one instance, but this may not generalize.

**Applicability:**
- Use the above rules for the observed branches. For unresolved cases (e.g., K3-BOTH_RIGHT), avoid assumptions and treat as untested.

**Citations:**
- Trajectory H01: Steps 1–8 confirm the rules for K1 (BOTH_LEFT/SPLIT/BOTH_RIGHT), K2 (BOTH_LEFT/BOTH_RIGHT), and K3 (SPLIT). Step H01-7 highlights uncertainty for K3-BOTH_RIGHT.
</trajectory_skill>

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

<trajectory_skill id="H04">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two blue cards are split (one in positions 1–3, one in 4–6), rotate positions 3–4–5–6 **left by one**.
- **K2 (R)**: When the two red cards are in the right half (positions 4–6), swap positions **2 and 6**.
- **K3 (G)**: When the two green cards are split (one in positions 1–3, one in 4–6), swap positions **3 and 6**.

**Applicability:**
- These rules are confirmed by the trajectory **H04**, which includes all observed cases for K1 (split), K2 (BOTH_RIGHT), and K3 (split). The rules align with transitions in steps 2–7 of the trajectory.

**Unresolved Cases:**
- **K1 (BOTH_LEFT/RIGHT)**: Not tested in the trajectory.
- **K2 (SPLIT/BOTH_LEFT)**: Not tested in the trajectory.
- **K3 (BOTH_LEFT/RIGHT)**: Not tested in the trajectory.

**Observations:**
- The terminal reward of 1 confirms the goal was reached using these rules. Intermediate steps (e.g., step 3 and 7 for K3) directly validate the swap between positions 3 and 6 when green cards are split. Similarly, K1’s rotation and K2’s swap are consistent with observed transitions.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (Blue inspection):**  
  - **When branch is SPLIT** (one blue in first half, one in second):  
    Rearrange the queue using the order `[1, 2, 4, 5, 6, 3]`.  
    *Observed in step H05-2 (before: [G40, G72, B75, B87, R22, R81] → after: [G40, G72, B87, R22, R81, B75]).*

- **K2 (Red inspection):**  
  - **When branch is BOTH_RIGHT** (both reds in second half):  
    Rearrange using `[1, 3, 4, 5, 6, 2]`.  
    *Observed in step H05-3 (before: [G40, G72, B87, R22, R81, B75] → after: [G40, B87, R22, R81, B75, G72]).*  
  - **When branch is SPLIT** (one red in first half, one in second):  
    Rearrange using `[5, 1, 2, 3, 4, 6]`.  
    *Observed in step H05-4 (before: [G40, B87, R22, R81, B75, G72] → after: [B75, G40, B87, R22, R81, G72]).*

- **K3 (Green inspection):**  
  - **When branch is BOTH_LEFT** (both greens in first half):  
    Rearrange using `[2, 3, 4, 5, 6, 1]`.  
    *Observed in step H05-1 (before: [R81, G40, G72, B75, B87, R22] → after: [G40, G72, B75, B87, R22, R81]).*

**Unresolved Cases:**  
- **K1:** No evidence for `BOTH_LEFT` or `BOTH_RIGHT` branches.  
- **K2:** No evidence for `BOTH_LEFT` branch.  
- **K3:** No evidence for `SPLIT` or `BOTH_RIGHT` branches.  

**Applicability:**  
These rules apply only to the observed branches in trajectory H05. Other cases require further testing.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q07

**Supported Rules:**

- **K3 (G) - SPLIT:** When both G cards are in different halves, they are swapped between the first and second half.  
  *Evidence:* Trajectory H06, Step 1: G22 (pos 3) and G77 (pos 6) swapped to positions 6 and 3, respectively.

- **K1 (B) - SPLIT:** When both B cards are split, positions 3 and 4 are swapped, and positions 5 and 6 are swapped.  
  *Evidence:* Trajectory H06, Step 2: B57 (pos 4) moved to pos 3, and G77 (pos 3) moved to pos 6; R30 (pos 5) moved to pos 4, and G22 (pos 6) moved to pos 5.

**Unresolved Cases:**

- **K2 (R) - SPLIT:** The observed behavior (Trajectory H06, Steps 3–4) suggests that pressing K2 when R cards are split may involve shifting R cards between positions (e.g., R77 from pos 2 → 3, R30 from pos 5 → 1). However, the exact rearrangement rule is **not confirmed** due to limited data. Further steps are needed to validate this pattern.

**Applicability:**  
Use the confirmed rules for K1 and K3 when their respective colors are split. For K2, apply the observed behavior cautiously, noting that it may require additional testing. Unresolved cases (e.g., K2 with SPLIT) should be prioritized for further exploration.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B) SPLIT**: When both blue cards are split (one in positions 1-3, one in 4-6), swap positions 3 and 4.  
  - *Evidence*: Trajectory H07 Step 1: Blue cards at positions 1 and 4 → after pressing K1, positions 3 and 4 swapped (R62 ↔ B13).

- **K2 (R) SPLIT**: When both red cards are split (one in 1-3, one in 4-6), rotate the first five positions left by one.  
  - *Evidence*: Trajectory H07 Steps 2–3: Red cards at positions 2 and 6 → after pressing K2, positions 1–5 rotated left (e.g., G56 moved to position 1).

- **K2 (R) BOTH_RIGHT**: When both red cards are in positions 4–6, swap positions 5 and 6.  
  - *Evidence*: Trajectory H07 Step 4: Red cards at positions 4 and 6 → after pressing K2, positions 5 and 6 swapped (B13 ↔ R62).

**Unresolved Cases:**
- **K1 (B) BOTH_LEFT** and **K1 (B) BOTH_RIGHT**: Not tested in this trajectory.  
- **K3 (G)**: No actions involving K3 are recorded here.  

**Applicability:**  
- These rules apply to the observed branches for K1 and K2. Other branches (e.g., K1 BOTH_LEFT) or keys (K3) require further testing.  

**Citations:**  
- Trajectory H07 Steps 1–4 confirm the rules for K1 (SPLIT) and K2 (SPLIT, BOTH_RIGHT).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**
  - **BOTH_RIGHT:** Move the left B card to position 2 (e.g., step H08-2: B31 from pos4 → pos2).
  - **SPLIT:** Move the right B card to position 4 (e.g., step H08-3: B42 from pos5 → pos4; step H08-6: B31 from pos5 → pos4).

- **K2 (R):**
  - **BOTH_RIGHT:** Move both R cards up by one position, and the card before them (pos3) to the end (e.g., step H08-4: R19/R16 from pos5/6 → pos4/5; B42 from pos3 → pos6).

- **K3 (G):**
  - **BOTH_LEFT:** Swap the two G cards and move the second one to the end (e.g., step H08-1: G34/G82 from pos2/3 → pos1/2; step H08-5: G34/G82 from pos1/2 → G82 at pos1, G34 at pos6).

**Unresolved Cases:**
- **K3 (G):** The rule for **BOTH_LEFT** appears inconsistent (e.g., step H08-1 vs. H08-5). Further data is needed to confirm if this is a deterministic pattern or a one-time anomaly.

**Evidence:**
- Trajectory H08 confirms the above rules for K1 (BOTH_RIGHT/SPLIT), K2 (BOTH_RIGHT), and K3 (BOTH_LEFT) in specific contexts.
- Failed attempts (e.g., not reaching the goal) do not contradict these rules, as intermediate steps align with the observed behavior.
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

<trajectory_skill id="H10">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3):  
    Move the first card of the right half (position 4) to the front, then shift the original first three cards to positions 2–4.  
    *Observed in steps 2 and 3 of trajectory H10.*  

  - **BOTH_RIGHT** (both blue cards in positions 4–6):  
    Swap positions 2 and 4.  
    *Observed in step 5 of trajectory H10 (unconfirmed due to limited data).*  

- **K2 (R):**  
  - **SPLIT** (one red card in 1–3, one in 4–6):  
    Move the first card of the second half (position 5) to the front, then shift the original first three cards to positions 2–4.  
    *Observed in steps 1 and 6 of trajectory H10.*  

**Unresolved Cases:**  
- **K3 (G):** No consistent rule identified for **SPLIT** (green cards split between halves). The single example (step 4 of H10) swapped positions 3 and 6, but this may not generalize.  
- **K1 (B):** **BOTH_RIGHT** rule is unconfirmed (only one example).  

**Applicability:**  
- Rules for **K1 (BOTH_LEFT)** and **K2 (SPLIT)** are strongly supported by multiple observations.  
- **K3 (SPLIT)** and **K1 (BOTH_RIGHT)** require further testing.  

**Trajectory Evidence:**  
- H10 steps 1–6 demonstrate the above patterns, but incomplete data limits certainty for K3 and K1 (BOTH_RIGHT).  

**Note:** Avoid assuming always/never rules for unresolved cases.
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

<trajectory_skill id="H12">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B):** When both B cards are in the left half (positions 1–3), **swap positions 1 and 4**.  
  *Evidence:* Trajectory H12, Step 1: `["B65","R50","B13","R62","G52","G56"]` → `["R62","B65","R50","B13","G52","G56"]`.

- **K2 (R):**  
  - When both R cards are in the left half (positions 1–3), **swap positions 1 and 5**.  
    *Evidence:* Trajectory H12, Step 3: `["R62","B65","R50","G52","G56","B13"]` → `["G56","B65","R50","G52","R62","B13"]`.  
  - When R cards are split (one in left, one in right), **move the left R to position 2 and the right R to position 5**.  
    *Evidence:* Trajectory H12, Steps 4–5:  
      - Step 4: `["G56","B65","R50","G52","R62","B13"]` → `["R62","G56","B65","R50","G52","B13"]`.  
      - Step 5: `["R62","G56","B65","R50","G52","B13"]` → `["G52","R62","G56","B65","R50","B13"]`.

- **K3 (G):** When both G cards are in the right half (positions 4–6), **move the fourth card to position 6, and the fifth and sixth cards to positions 4 and 5**.  
  *Evidence:* Trajectory H12, Step 2: `["R62","B65","R50","B13","G52","G56"]` → `["R62","B65","R50","G52","G56","B13"]`.

**Unresolved Cases:**  
- No evidence for K1 when B cards are split or both in the right.  
- No evidence for K3 when G cards are split or both in the left.  
- No evidence for K2 when both R cards are in the right.  

**Applicability:**  
Use the above rules for the observed branches (BOTH_LEFT, SPLIT, BOTH_RIGHT) and keys. Avoid assumptions about untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Q07 Key Press Rearrangement Rules

**Supported Rules:**
1. **K3 (G)**: When both G cards are in the right half (positions 4-6), the rearrangement rule is `[1,2,3,5,6,4]`.  
   - *Evidence*: Trajectory **H13** steps 1–2 (K3 pressed with G cards in positions 4–6 → moved to 5–6 then 4–5).  
2. **K2 (R)**: When R cards are split (one in left half, one in right half), the rearrangement rule is `[5,1,2,3,4,6]`.  
   - *Evidence*: Trajectory **H13** steps 3–4 (K2 pressed with R cards at positions 2–6 and 3–6 → swapped G22 to front and shifted R cards).

**Applicability:**  
- These rules apply to the observed branches (K3: BOTH_RIGHT, K2: SPLIT).  
- Other branches (e.g., K3 with BOTH_LEFT or SPLIT, K1 for B) are **untested** in this trajectory.  

**Unresolved Cases:**  
- No evidence for K1 (B) or other branches of K2/K3.  
- Cannot confirm if rules are universal (e.g., K3's rule might vary for other branches).  

**Goal Achievement:**  
- Trajectory **H13** reached the target queue by applying these rules, confirming their validity for the tested scenarios.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q07

**Supported Rules:**
- **K2 (Red):** When both red cards are in positions 1–3 (`BOTH_LEFT`), pressing K2 swaps positions 1 and 5.  
  - *Evidence:* Step 1: Initial queue `[G16, R1, R73, ...]` → After K2: `[B80, R1, R73, ...]` (G16 ↔ B80 at positions 1 and 5).

- **K1 (Blue):** When both blue cards are in positions 1–3 (`BOTH_LEFT`), pressing K1 swaps positions 1 and 4.  
  - *Evidence:* Step 7: Initial queue `[B80, R1, B91, G16, ...]` → After K1: `[G16, B80, R1, B91, ...]` (B80 ↔ G16 at positions 1 and 4).

- **K1 (Blue):** When blue cards are split (one in 1–3, one in 4–6), pressing K1 moves the right blue card to position 3 or 5 depending on its initial location.  
  - *Evidence:* Step 2 (split at 1 and 6): B91 moved to position 5. Step 5 (split at 1 and 4): B91 moved to position 3.

**Unresolved Cases:**
- **K3 (Green):** When both green cards are in the right half (`BOTH_RIGHT`), the exact rearrangement is inconsistent.  
  - *Observations:* In Step 4 (positions 4 and 6), green cards moved to 5 and 6 (G16 ↔ B91 at 4 and 5). In Step 6 (positions 4 and 5), green cards swapped to 4 and 6 (G12 ↔ R73 at 5 and 6). No clear pattern yet.

**Applicability:**
- Use the supported rules for `BOTH_LEFT` and `SPLIT` cases. For `BOTH_RIGHT` (K3), avoid assumptions and test further.

**Trajectory IDs:** H14 (Steps 1–7)  
**Observations:** Confirmed K2/K1 behavior in `BOTH_LEFT` and K1 in `SPLIT`. K3's `BOTH_RIGHT` rule remains uncertain.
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

<trajectory_skill id="H17">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (inspects B):**
   - **BOTH_LEFT**: Move blue cards to positions 2 and 4. The red card at position 1 moves to position 2 (observed in step 5 of H17).
   - **BOTH_RIGHT**: Swap red cards at positions 2 and 4 (observed in step 1 of H17).
   - **SPLIT**: Move blue cards to positions 1 and 3, and swap red cards at positions 4 and 6 (observed in step 4 of H17).

2. **K2 (inspects R):**
   - **BOTH_LEFT**: Move the left red card (position 1) to position 5 (observed in step 3 of H17).
   - **SPLIT**: Move the left red card (position 1) to position 2 (observed in step 6 of H17).

3. **K3 (inspects G):**
   - **BOTH_LEFT**: Move the first green card (position 1) to the end (position 6), and the second green card (position 3) to position 2 (observed in step 2 of H17).

**Applicability:**  
Each rule applies when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the positions of the inspected color's cards. The rules are derived from the observed transitions in trajectory H17.

**Unresolved Cases:**  
No untested branches for any key in this instance. All branches for K1, K2, and K3 were observed in H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (inspects B):**
  - **SPLIT** (B cards in positions 3 and 5): Swap positions 3 and 6.
  - **BOTH_RIGHT** (B cards in positions 4 and 6): Swap positions 2 and 4.

- **K3 (inspects G):**
  - **SPLIT** (G cards in positions 1 and 4): Swap positions 3 and 6.
  - **BOTH_LEFT** (G cards in positions 1 and 2): Rotate left by 1 (new order: [2,3,4,5,6,1]).

- **K2 (inspects R):**
  - **BOTH_RIGHT** (R cards in positions 4 and 5): Swap positions 3 and 4.

**Unresolved Cases:**
- K1 with **BOTH_LEFT** (e.g., B cards in positions 1-3).
- K2 with **BOTH_LEFT** or **SPLIT** (e.g., R cards in positions 1-3 or split across halves).
- K3 with **BOTH_RIGHT** (e.g., G cards in positions 4-6).

**Observations from Trajectory H18:**
- K1's **SPLIT** rule swaps positions 3 ↔ 6 (step 2).
- K1's **BOTH_RIGHT** rule swaps positions 2 ↔ 4 (step 3).
- K3's **SPLIT** rule swaps positions 3 ↔ 6 (step 1).
- K3's **BOTH_LEFT** rule rotates left by 1 (step 5).
- K2's **BOTH_RIGHT** rule swaps positions 3 ↔ 4 (step 4).

**Note:** These rules are derived from observed transitions in H18. Other branches (e.g., K2 with SPLIT, K1 with BOTH_LEFT) remain untested and cannot be generalized from this trajectory alone.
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