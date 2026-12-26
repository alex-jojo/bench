<trajectory_skill id="H01">


### Skill for Instance Q03

**Supported Rules:**

- **K1 (inspects G):**
  - **BOTH_LEFT** (both G cards in positions 1–3): Swap positions **1 ↔ 5** (observed in step 6, trajectory H01).
  - **SPLIT** (one G in left, one in right): Swap positions **1 ↔ 3** (observed in step 4, trajectory H01).

- **K2 (inspects R):**
  - **BOTH_LEFT** (both R cards in positions 1–3): Swap positions **1 ↔ 6** (observed in steps 1–2, trajectory H01).
  - **BOTH_RIGHT** (both R cards in positions 4–6): Swap positions **2 ↔ 6** (observed in step 5, trajectory H01).

- **K3 (inspects B):**
  - **BOTH_LEFT** (both B cards in positions 1–3): Swap positions **3 ↔ 5** (observed in step 3, trajectory H01).
  - **SPLIT** (one B in left, one in right): **Unconfirmed**. Observed conflicting outcomes: 
    - Swap **1 ↔ 6** (step 7, trajectory H01).
    - No change (step 8, trajectory H01). 

**Unresolved Cases:**
- **K1**: **BOTH_RIGHT** (both G cards in positions 4–6) is untested.
- **K2**: **SPLIT** (one R in left, one in right) is untested.
- **K3**: **BOTH_RIGHT** (both B cards in positions 4–6) and **SPLIT** (specific configurations) are untested or inconsistent. 

**Conclusion:** Apply the confirmed rules for K1, K2, and K3 based on their branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT). For untested cases, avoid assumptions and treat as unresolved.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q03

**Supported Rules:**
- **K3 (B)**: When both blue cards are in the **BOTH_LEFT** (positions 1-3), swap **positions 3 and 5**.  
  *Evidence*: Trajectory H02, step 1: `[B80, G19, B76, R52, G92, R67]` → `[B80, G19, G92, R52, B76, R67]` (swapped positions 3 and 5).

- **K2 (R)**: When both red cards are in the **BOTH_RIGHT** (positions 4-6), swap **positions 2 and 6**.  
  *Evidence*: Trajectory H02, step 4: `[G19, B80, B76, G92, R52, R67]` → `[G19, R67, B76, G92, R52, B80]` (swapped positions 2 and 6).

- **K1 (G)**: When green cards are **SPLIT** (one in positions 1-3, one in 4-6), swap **positions 1 and 3**.  
  *Evidence*: Trajectory H02, step 3: `[B76, B80, G19, G92, R52, R67]` → `[G19, B80, B76, G92, R52, R67]` (swapped positions 1 and 3).

**Unresolved Case:**  
- **K1 (G)** when green cards are in **BOTH_LEFT** (positions 1-3). Trajectory H02, step 2 shows an action that does not align with known rules (e.g., `[B80, G19, G92, R52, B76, R67]` → `[B76, B80, G19, G92, R52, R67]`), but the exact rearrangement rule remains unverified due to ambiguity in the observed state changes.

**Applicability:**  
Apply the above rules to the current state, prioritizing branch-specific actions. Unresolved cases (e.g., K1 with BOTH_LEFT) should be tested in future steps. The trajectory did not reach the goal, suggesting the current rules may not yet suffice for full resolution.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for instance Q03:**

- **K1 (G):**
  - **BOTH_RIGHT:** Rotate positions 2–6 left by one (observed in H03 step 2: `["R88","B71","R54","G8","B77","G77"]` → `["R88","R54","G8","B77","G77","B71"]`).
  - **SPLIT:** Swap positions 1 and 3 (observed in H03 step 3: `["R88","R54","G8","B77","G77","B71"]` → `["G8","R54","R88","B77","G77","B71"]`).
  - *Unresolved:* No data on K1 when both green are in the left (BOTH_LEFT).

- **K2 (R):**
  - **BOTH_LEFT:** Swap positions 1–6 and 2–3 (observed in H03 step 4: `["G8","R54","R88","B77","G77","B71"]` → `["B71","G8","R54","R88","B77","G77"]`).
  - *Unresolved:* No data on K2 when red are split or both in the right.

- **K3 (B):**
  - **BOTH_LEFT:** Swap positions 3 and 5 (observed in H03 step 1: `["R88","B71","B77","G8","R54","G77"]` → `["R88","B71","R54","G8","B77","G77"]`).
  - *Unresolved:* No data on K3 when blue are split or both in the right.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G) with SPLIT**: Reverse the first three positions.  
  *Evidence*: Trajectory H04, Step 2: Before `[G47, B59, R13, ...]` → After `[R13, B59, G47, ...]`.
- **K2 (R) with SPLIT**: Rotate the first three positions left by two (positions 3 → 1, 1 → 2, 2 → 3).  
  *Evidence*: Trajectory H04, Step 4: Before `[B59, G47, R14, ...]` → After `[R14, B59, G47, ...]`.
- **K3 (B) with SPLIT**: Set first three positions to `[original[2], original[3], original[4]]` and last three to `[original[5], original[6], original[1]]`.  
  *Evidence*: Trajectory H04, Steps 1 and 3.

**Applicability:**  
These rules apply when the two cards of the inspected color are split between the first and second halves of the queue (positions 1–3 vs. 4–6). 

**Unresolved Cases:**  
- No evidence for `BOTH_LEFT` or `BOTH_RIGHT` branches for any key.  
- No evidence for non-SPLIT cases in this trajectory.  

**Note:** A single example does not confirm universal rules. These observations are specific to the SPLIT branch in this instance.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance Q03:**

- **K1 (G):**  
  - *When branch is SPLIT (one G in positions 1–3, one in 4–6):* Swap positions 1 and 3.  
  - *Evidence:* Trajectory H05, steps 2 and 4.  

- **K3 (B):**  
  - *When branch is SPLIT (one B in positions 1–3, one in 4–6):* Move the left B (in positions 1–3) to the end of the queue.  
  - *Evidence:* Trajectory H05, step 3.  

- **K2 (R):**  
  - *Unresolved:* Only observed in step 1 (BOTH_LEFT branch). The action caused position 1 to swap with position 6 (R76 → G22), but this is not confirmed as a general rule due to limited data.  

**Unresolved Cases:**  
- K2’s behavior for other branches (e.g., BOTH_RIGHT) or under different configurations is untested.  
- No evidence for K2’s rule beyond the single observed step.  

**Applicability:**  
Use the confirmed rules for K1 and K3 when their respective colors are SPLIT. Avoid assuming K2’s behavior unless further evidence is available.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Q03 Key Press Rearrangement Rules

**Supported Rules:**

- **K1 (G):**
  - **BOTH_LEFT**: When both green cards are in positions 1–3, the new state is `[5,1,2,3,4,6]` (observed in **H06 Step 3**).
  - **SPLIT**: When green cards are split between left and right halves, the new state is `[3,2,1,4,5,6]` (observed in **H06 Step 5**).

- **K2 (R):**
  - **SPLIT**: When red cards are split, the new state is `[3,1,2,4,5,6]` (observed in **H06 Step 2**).
  - **BOTH_LEFT**: When both red cards are in positions 1–3, the new state is `[6,1,2,3,4,5]` (observed in **H06 Step 6**).

- **K3 (B):**
  - **SPLIT**: When blue cards are split, the new state is `[2,3,4,5,6,1]` (observed in **H06 Step 1**).
  - **BOTH_RIGHT**: When both blue cards are in positions 4–6, the new state is `[1,4,2,3,5,6]` (observed in **H06 Step 4**).

**Unresolved Cases:**
- **K1 (G):** No evidence for **BOTH_RIGHT** or **SPLIT** (other than tested).
- **K2 (R):** No evidence for **BOTH_RIGHT** or **SPLIT** (other than tested).
- **K3 (B):** No evidence for **BOTH_LEFT** or **SPLIT** (other than tested).

**Applicability:**  
Use the above rules when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the current state of the inspected color. Unresolved cases require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q03

**Supported Rules:**

- **K1 (G):**
  - **BOTH_LEFT:** Swap positions 1 ↔ 5.  
    *Evidence:* Trajectory H07, Step 4: Green cards at positions 2-3 (BOTH_LEFT) → swapped position 1 (R69) with 5 (B40).
  - **BOTH_RIGHT:** Swap positions 2 ↔ 6.  
    *Evidence:* Trajectory H07, Step 1: Green cards at positions 4-5 (BOTH_RIGHT) → swapped position 2 (R69) with 6 (R69 moved to 6, B40 to 2).

- **K2 (R):**
  - **BOTH_RIGHT:** Swap positions 2 ↔ 6.  
    *Evidence:* Trajectory H07, Step 2: Red cards at positions 5-6 (BOTH_RIGHT) → swapped position 2 (B40) with 6 (R69).
  - **SPLIT:** Swap positions 1 ↔ 3.  
    *Evidence:* Trajectory H07, Step 6: Red cards at positions 2 and 5 (SPLIT) → swapped position 1 (G20) with 3 (B40).

- **K3 (B):**
  - **SPLIT:** Rotate left by 1 (move position 1 to 6, shift others left).  
    *Evidence:* Trajectory H07, Step 3: Blue cards at positions 1 and 6 (SPLIT) → rotated left, moving B65 to 6 and B40 to 5.

**Unresolved Cases:**
- **K1 (G):** No observed cases for **SPLIT** (green cards in different halves).  
- **K2 (R):** No observed cases for **BOTH_LEFT** (red cards in positions 1-3).  
- **K3 (B):** Only **SPLIT** tested; **BOTH_LEFT** and **BOTH_RIGHT** for blue cards are untested.

**Applicability:**  
Apply the above rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the color assigned to the key. Use observed transitions to guide actions; untested cases remain uncertain.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (Green):**
  - **BOTH_LEFT** (both green cards in positions 1–3): Swap positions **1 ↔ 5**.  
    *Observed in step 4 (trajectory H08).*  
  - **SPLIT** (green cards in left and right halves): Swap positions **1 ↔ 3**.  
    *Observed in steps 2 and 6 (trajectory H08).*  
- **K2 (Red):**
  - **BOTH_RIGHT** (both red cards in positions 4–6): Swap positions **2 ↔ 6**.  
    *Observed in step 3 (trajectory H08).*  
- **K3 (Blue):**
  - **BOTH_LEFT** (both blue cards in positions 1–3): Swap positions **3 ↔ 5**.  
    *Observed in step 1 (trajectory H08).*  
  - **SPLIT** (blue cards in left and right halves): No change.  
    *Observed in step 5 (trajectory H08).*  

**Unresolved Cases:**
- **K3 (Blue):** Behavior for **BOTH_RIGHT** (both blue cards in positions 4–6) is untested.  
- **K1 (Green):** Behavior for **BOTH_RIGHT** (both green cards in positions 4–6) is untested.  

**Application:**  
Use these rules to rearrange the queue by selecting the key corresponding to the inspected color (K1: Green, K2: Red, K3: Blue). Apply the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on the positions of the inspected color's cards. Prioritize tested rules; untested cases require further exploration.  

**Trajectory Evidence:**  
- **H08** confirms the above rules for K1 (steps 2, 4, 6), K2 (step 3), and K3 (steps 1, 5).  
- The terminal reward of **1** in H08 confirms successful application of these rules to reach the goal.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q03

**Observed Rules:**

1. **K1 (G) - BOTH_LEFT**  
   - When both G cards are in positions 1–3 (BOTH_LEFT), the first B card (B68 in trajectory H09) is moved to the front, followed by the rest of the queue (excluding the last B card, which is moved to the end).  
   - *Example*: Step 1 of H09: `["R12","G96","G95","R35","B68","B46"]` → `["B68","R12","G96","G95","R35","B46"]`.

2. **K3 (B) - SPLIT**  
   - When the two B cards are split (one in positions 1–3, one in 4–6), they are moved to the end, swapping their positions.  
   - *Example*: Step 2 of H09: `["B68","R12","G96","G95","R35","B46"]` → `["R12","G96","G95","R35","B46","B68"]`.

3. **K2 (R) - BOTH_LEFT**  
   - When both R cards are in positions 1–3 (BOTH_LEFT), the last B card (B68 or B46) is moved to the front, and the first B card is shifted to the second position.  
   - *Examples*:  
     - Step 4 of H09: `["R12","R35","G95","G96","B46","B68"]` → `["B68","R12","R35","G95","G96","B46"]`.  
     - Step 5 of H09: `["B68","R12","R35","G95","G96","B46"]` → `["B46","B68","R12","R35","G95","G96"]`.

**Unresolved Cases:**  
- **K1 (G)**: Effects for SPLIT or BOTH_RIGHT cases are untested.  
- **K3 (B)**: Effects for BOTH_LEFT or BOTH_RIGHT (other than step 3) are untested.  
- **K2 (R)**: Effects for SPLIT or BOTH_RIGHT cases are untested.  

**Note:** The rules apply only to the tested scenarios. Unobserved cases (e.g., K1 in SPLIT) remain ambiguous and require further evidence.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q03

**Supported Rules:**
- **K1 with SPLIT (G cards in left and right halves):** Swap positions **1 ↔ 3**.  
  *Evidence:* In trajectory H10, pressing K1 when G cards were at positions 1 and 4 resulted in swapping positions 1 and 3.

- **K2 with SPLIT (R cards in left and right halves):** Rotate positions **1 → 2 → 3 → 1** (clockwise).  
  *Evidence:* In trajectory H10, pressing K2 with R cards at positions 1 and 5 (step 3) and later at positions 2 and 5 (step 4) both resulted in rotating the first three positions clockwise.

- **K3 with BOTH_RIGHT (B cards in positions 4–6):** Swap positions **2 ↔ 4**.  
  *Evidence:* In trajectory H10, pressing K3 when B cards were at positions 4 and 6 caused a swap between positions 2 and 4.

**Unresolved Cases:**
- No evidence for K1 with BOTH_LEFT or K3 with SPLIT.
- No evidence for K2 with BOTH_LEFT or BOTH_RIGHT.

**Trajectory Context:**  
Trajectory H10 confirmed the rules for K1 (SPLIT), K2 (SPLIT), and K3 (BOTH_RIGHT). The K2 rule was validated across two distinct SPLIT scenarios, confirming its consistency. Other branches remain untested.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**
- **K1 (G):** When both G cards are split (positions 1-3 and 4-6), swap positions 1 and 3. *Observed in H11 steps 1 and 3.*
- **K3 (B):** When both B cards are in the right half (positions 4-6), swap positions 2 and 4. *Observed in H11 step 2.* If split, rotate the entire queue left by one (observed once in H11 step 6).
- **K2 (R):** When both R cards are split (positions 1-3 and 4-6), swap positions 1 and 3. *Observed in H11 step 5.* The **BOTH_LEFT** case (both R cards in positions 1-3) is untested beyond H11 step 4, where position 6 moved to position 1, but this is not confirmed as a general rule.

**Unresolved:** K2's BOTH_LEFT behavior is untested beyond one example. K3's SPLIT rotation is based on one observation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G):** When the two G cards are **SPLIT** (one in positions 1–3, one in 4–6), swap positions **1 ↔ 3**.
- **K2 (R):** When the two R cards are **SPLIT**, swap positions **1 ↔ 3**.
- **K3 (B):** When the two B cards are in the **BOTH_RIGHT** (positions 4–6), swap positions **2 ↔ 4**.

**Applicability:**
- These rules are derived from the trajectory H12, where:
  - K1 (SPLIT) and K2 (SPLIT) both swapped positions 1 and 3.
  - K3 (BOTH_RIGHT) swapped positions 2 and 4.
- No evidence exists for other branches (e.g., K1/BOTH_LEFT, K3/SPLIT).

**Unresolved Cases:**
- Rules for K1/BOTH_LEFT, K1/BOTH_RIGHT, K3/SPLIT, and K3/BOTH_LEFT are untested and remain unknown.

**Observations from H12:**
- Pressing K2 (R) with SPLIT consistently swaps 1 ↔ 3.
- Pressing K3 (B) with BOTH_RIGHT swaps 2 ↔ 4.
- Pressing K1 (G) with SPLIT swaps 1 ↔ 3.

**Note:** The trajectory did not reach the goal, but individual steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Key Press Rearrangement Rules for Q03

**Observed Rules:**
- **K1 (G):**
  - **SPLIT** (green cards in positions 1 and 6): Swap positions 1 ↔ 3 (e.g., step 2: `["G66","B87","B84",...]` → `["B84","B87","G66",...]`).
  - **BOTH_RIGHT** (green cards in positions 5 and 6): Swap positions 4 ↔ 6, shifting green cards left (e.g., step 4: `["R26","G66","G75"]` → `["G66","G75","B87"]`).

- **K2 (R):**
  - **BOTH_RIGHT** (red cards in positions 4 and 5): Swap positions 2 ↔ 6 (e.g., step 1: `["G75",...]` → `["B87",...]`).
  - **BOTH_LEFT** (red cards in positions 2 and 3): Swap positions 1 ↔ 6 (e.g., step 5: `["B84",...]` → `["B87",...]`).

- **K3 (B):**
  - **BOTH_LEFT** (blue cards in positions 1 and 2): Swap positions 3 ↔ 5 (e.g., step 3: `["G66",...]` → `["R95",...]`).

**Unresolved Cases:**
- K1's behavior when green cards are **BOTH_LEFT** (positions 1–3) or **SPLIT** (e.g., positions 2 and 5) is untested.
- K3's behavior when blue cards are **BOTH_RIGHT** (positions 4–6) is untested.
- No evidence for K1 or K3 when the inspected color is **SPLIT** (e.g., K2 with red cards split across halves).

**Trajectory Evidence:**
- H13 confirms the above rules for K1 (steps 2, 4), K2 (steps 1, 5), and K3 (step 3).
- The reward of 0 indicates the goal was not reached, but intermediate steps are valid.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G) with BOTH_LEFT**: Swap positions 1 and 5.
- **K2 (R) with BOTH_RIGHT**: Swap positions 2 and 6.
- **K3 (B) with BOTH_RIGHT**: Swap positions 2 and 4.
- **K3 (B) with SPLIT**: Move left B to position 1, right B to position 5, and original position 1 to 6.

**Applicability:**
- These rules apply when the two cards of the inspected color are in the specified branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT). For example, pressing **K3** when both B cards are in positions 4–6 (BOTH_RIGHT) swaps positions 2 and 4. When split (one B in positions 1–3, one in 4–6), the left B moves to position 1, the right B to position 5, and the original front card (position 1) moves to position 6.

**Unresolved Cases:**
- No evidence exists for **K1** or **K2** when the inspected color cards are split or both in the right/left (other than the tested cases). These remain untested possibilities.

**Trajectory Evidence:**
- **H14** confirms the rules for K2 (BOTH_RIGHT), K1 (BOTH_LEFT), and K3 (BOTH_RIGHT and SPLIT). The final state matches the goal, validating the rules' correctness in this context.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G):**
  - **SPLIT:** When both G cards are in different halves, apply order `[3, 2, 1, 4, 5, 6]` (e.g., step 2 of H15).
  - **BOTH_RIGHT:** When both G cards are in positions 4–6, apply order `[1, 3, 4, 5, 6, 2]` (steps 5–6 of H15).
- **K2 (R):**
  - **BOTH_RIGHT:** When both R cards are in positions 4–6, apply order `[1, 6, 3, 4, 5, 2]` (step 3 of H15).
  - **SPLIT:** When R cards are in different halves, apply order `[3, 1, 2, 4, 5, 6]` (step 4 of H15).
- **K3 (B):**
  - **SPLIT:** When B cards are in different halves, apply order `[2, 3, 4, 5, 6, 1]` (step 1 of H15).

**Unresolved Cases:**
- **BOTH_LEFT** for any key (no observed examples in H15).
- **BOTH_LEFT** or **SPLIT** for K1/K2/K3 may have different rules in untested scenarios.

**Observations:**
- Trajectory H15 confirms the above rules for K1 (G), K2 (R), and K3 (B) under SPLIT and BOTH_RIGHT branches.
- The goal was not reached, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q03

**Supported Rules:**

- **K1 (G):**
  - **BOTH_RIGHT:** When both green cards are in positions 4–6, apply the permutation `[1, 3, 4, 5, 6, 2]` (e.g., step3: `["B43", "R76", "R33", "G97", "G22", "B5"]`).
  - **SPLIT:** When green cards are split (one in positions 1–3, one in 4–6), apply `[3, 2, 1, 4, 5, 6]` (e.g., step5: `["G97", "R33", "R76", "G22", "B5", "B43"]`).

- **K2 (R):**
  - **SPLIT:** When red cards are split (one in positions 1–3, one in 4–6), apply `[3, 1, 2, 4, 5, 6]` (e.g., steps1–2: `[B5, R76, B43, R33, G97, G22]`).

- **K3 (B):**
  - **SPLIT:** When blue cards are split (one in positions 1–3, one in 4–6), apply `[2, 3, 4, 5, 6, 1]` (e.g., step4: `[R76, R33, G97, G22, B5, B43]`).
  - **BOTH_RIGHT:** When both blue cards are in positions 4–6, apply `[1, 4, 3, 2, 5, 6]` (e.g., step6: `[G97, G22, R76, R33, B5, B43]`).

**Unresolved Cases:**  
Other branches (e.g., K1/BOTH_LEFT, K2/BOTH_LEFT, K2/BOTH_RIGHT, K3/BOTH_LEFT) are untested in this trajectory. No evidence supports or rules out their behavior.  

**Trajectory Evidence:**  
- **H16:** Steps 1–6 confirm the above rules for K1 (BOTH_RIGHT/SPLIT), K2 (SPLIT), and K3 (SPLIT/BOTH_RIGHT).  
- **Failed Goal:** The trajectory did not reach the target state within the budget, but intermediate steps validate the key-specific rearrangement rules.  

**Action Plan:**  
Apply the above permutations for the tested branches. Avoid assumptions about untested cases.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q03

**Supported Rules:**

- **K2 (Red):**  
  - *When both red cards are in the right half (positions 4–6):* Swap the cards in **positions 2 and 6**.  
  - *Evidence:* Trajectory **H17, step 1** (initial queue: `["G80","G56","B34","R24","B70","R7"]` → after K2: `["G80","R7","B34","R24","B70","G56"]`). Positions 2 (G56) and 6 (R7) swapped.

- **K3 (Blue):**  
  - *When both blue cards are in the left half (positions 1–3):* Move the blue card in **position 3 to position 5**.  
    - *Evidence:* Trajectory **H17, step 4** (before: `["B34","R24","B70","G56","G80","R7"]` → after K3: `["B34","R24","G80","G56","B70","R7"]`). Blue card in position 3 (B70) moved to 5.  
  - *When blue cards are split (one in left, one in right):* Move each blue card **left by one position**. If moving left would go beyond position 1, move to **position 6**.  
    - *Evidence:*  
      - **H17, step 2:** Blue cards in positions 3 (B34) and 5 (B70) → moved to 2 and 4.  
      - **H17, step 5:** Blue card in position 1 (B34) → moved to 6 (invalid left move → position 6). Blue card in position 5 (B70) → moved to 4.

**Unresolved Cases:**  
- **K1 (Green):** No observations in the trajectory.  
- **K3 (Blue):** No evidence for the *BOTH_RIGHT* branch (both blue cards in positions 4–6).  

**Applicability:**  
Use these rules to manipulate the queue via K2 and K3. For K3, prioritize checking the branch (BOTH_LEFT/SPLIT) before applying the corresponding rearrangement.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G):** When both green cards are in the right half (positions 4–6), rotate positions 2–6 **left by one**.  
  *Evidence:* Trajectory H18 Step 1:  
  `["B24","R39","R81","G59","B38","G44"]` → `["B24","R81","G59","B38","G44","R39"]` (positions 2–6 shifted left).

- **K3 (B):** When blue cards are split (one in left, one in right), rotate the **entire queue left by one**.  
  *Evidence:* Trajectory H18 Steps 2–4:  
  `[...]` → `[...]` (each SPLIT press rotates the queue left by one).

**Unresolved Cases:**
- **K2 (R):** Only one SPLIT case observed (Step 5). The left red card (R39) moved to position 1, but insufficient data to confirm a general rule (e.g., rotation, swapping, or other patterns).

**Applicability:**
- Use the confirmed rules for K1 (BOTH_RIGHT) and K3 (SPLIT) to progress toward the goal.  
- Avoid assuming K2 behavior without further evidence; its effect remains untested in this instance.

**Trajectory Reference:**  
- H18: K1 (BOTH_RIGHT), K3 (SPLIT ×3), K2 (SPLIT).  
- Goal not reached due to incomplete testing of K2 and limited K1/K3 scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G) - SPLIT**: When both green cards are in positions 1–3 and 4–6, pressing K1 reverses the first three cards.  
  *Evidence*: In trajectory H19, the initial queue `[B24, R39, G59, R81, B38, G44]` became `[G59, R39, B24, R81, B38, G44]` after K1 (SPLIT), reversing positions 1–3 (`B24, R39, G59` → `G59, R39, B24`).  

- **K3 (B) - SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, pressing K3 moves the left blue to position 2 and the right blue to position 4, shifting others accordingly.  
  *Evidence*: In H19, pressing K3 (SPLIT) on `[G59, R39, B24, R81, B38, G44]` resulted in `[R39, B24, R81, B38, G44, G59]` (B24 moved to position 2, B38 to position 4).  

- **K3 (B) - BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K3 swaps the blue cards with the green cards in positions 3 and 5.  
  *Evidence*: In H19, pressing K3 (BOTH_LEFT) on `[B24, R81, B38, G44, G59, R39]` resulted in `[B24, R81, G59, G44, B38, R39]` (B38 and G59 swapped).  

**Unresolved Cases:**  
- No evidence for **K1 in BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2 (R)** behavior.  
- **K3 in BOTH_RIGHT** is untested.  

**Conclusion:** Use K1 to reverse the first three cards when green is split. Use K3 to move blue cards across halves or swap them when both are left. Avoid assumptions about unobserved branches.  
*Trajectory ID: H19*
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q03

**Supported Rules:**
- **K3 (Blue)**:
  - **BOTH_RIGHT**: Swap positions 2 and 4.
  - **SPLIT**: Rotate the entire queue left by one (positions [2,3,4,5,6,1]).
- **K2 (Red)**:
  - **BOTH_LEFT**: Swap positions 1 and 6.
  - **SPLIT**: Swap positions 1 and 3 (observed in trajectory H20, step 5).
- **K1 (Green)**:
  - **BOTH_RIGHT**: Swap positions 2 and 6.

**Applicability:**
- These rules apply based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the inspected color's cards before the key press.
- The trajectory H20 confirms these rules for K3 (steps 1 and 4), K2 (steps 2 and 5), and K1 (step 3).

**Unresolved Cases:**
- The exact rule for **K2 (Red)** in the **SPLIT** branch may require further testing, as the observed effect in step 5 (H20) involves more than a simple swap of positions 1 and 3. Alternative explanations (e.g., complex permutations) remain possible but are not ruled out by the current data.

**Evidence:**
- Trajectory H20 provides direct observations for all branches of K1, K2, and K3, confirming the above rules. No conflicting transitions were observed in this instance.
</trajectory_skill>