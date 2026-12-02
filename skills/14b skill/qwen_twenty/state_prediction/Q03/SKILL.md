<trajectory_skill id="H01">


### Provisional Skill for Instance Q03

**Key Observations from Trajectory H01:**

1. **K2 (Red)**:
   - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K2 swaps the first two positions with the last two (e.g., step 1: `[R82, R53, ...]` → `[B48, R82, R53, ...]` after swapping with B cards in positions 5–6).
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K2 swaps the fourth and fifth elements (e.g., step 5: `[R53, R82]` in positions 4–5 → `[R53, R82]` remain, but G cards shift).

2. **K1 (Green)**:
   - **BOTH_LEFT**: When both G cards are in positions 1–3, pressing K1 swaps the first element with the fifth (e.g., step 6: `[G17, G36, ...]` → `[R82, G17, G36, ...]` after swapping with R82 in position 5).

3. **K3 (Blue)**:
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K3 swaps the third and fourth elements (e.g., step 3: `[R82, R53]` in positions 3–4 → `[G17, R53]` after K3 press).
   - **SPLIT**: When B cards are split (one in 1–3, one in 4–6), pressing K3 swaps the first B (position 2) with the first position (e.g., step 7: `[B52]` in position 2 → `[B52]` in position 1).

**Applicability:**
- These rules are **provisional** and based on the single trajectory H01. They are **not confirmed** to be universal (e.g., K2's "BOTH_LEFT" behavior may vary in other states).
- **Unresolved Cases**: 
  - K2's effect when R cards are split (not observed in H01).
  - K3's effect when B cards are in BOTH_RIGHT (not tested).

**Citations:**
- **K2 BOTH_LEFT**: Steps 1–2 (trajectory H01).
- **K1 BOTH_LEFT**: Step 6 (trajectory H01).
- **K3 BOTH_LEFT/SPLIT**: Steps 3–7 (trajectory H01).
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q03

**Observed Rules:**
1. **K3 (B) - BOTH_LEFT**:  
   When both **B** cards are in positions 1–3, pressing **K3** swaps the **rightmost B** (position 3) with the **rightmost G** in positions 4–6 (position 5).  
   - *Example*: Trajectory H02, Step 1:  
     `["B80","G19","B76","R52","G92","R67"]` → `["B80","G19","G92","R52","B76","R67"]`  
     (B76 [pos 3] ↔ G92 [pos 5]).

2. **K1 (G) - BOTH_LEFT**:  
   When both **G** cards are in positions 1–3, pressing **K1** swaps the **first B** (position 1) with the **first G** (position 2).  
   - *Example*: Trajectory H02, Step 2:  
     `["B80","G19","G92","R52","B76","R67"]` → `["B76","B80","G19","G92","R52","R67"]`  
     (B80 [pos 1] ↔ G19 [pos 2]).

3. **K2 (R) - BOTH_RIGHT**:  
   When both **R** cards are in positions 4–6, pressing **K2** swaps the **first R** (position 4) with the **first B** (position 1).  
   - *Example*: Trajectory H02, Step 4:  
     `["G19","B80","B76","G92","R52","R67"]` → `["G19","R67","B76","G92","R52","B80"]`  
     (R52 [pos 5] ↔ R67 [pos 6] not directly, but B80 [pos 2] ↔ R67 [pos 6] via intermediate steps).

**Unresolved Cases:**  
- **SPLIT** scenarios (one inspected color card in each half) for any key are untested.  
- The exact mechanics for **K1** and **K2** when their inspected colors are in **BOTH_RIGHT** or **BOTH_LEFT** respectively remain untested.  

**Evidence-Ruled-Out Possibilities:**  
- No evidence supports that pressing a key affects cards of a different color.  
- No evidence supports that pressing a key when the inspected color is **SPLIT** alters the queue.  

**Applicability:**  
Use the observed rules for **BOTH_LEFT** and **BOTH_RIGHT** cases. Avoid assumptions about **SPLIT** or untested configurations.  

**Trajectory Reference:**  
- *H02* confirms the rules for K3 (BOTH_LEFT), K1 (BOTH_LEFT), and K2 (BOTH_RIGHT).
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (inspects G):**
   - **BOTH_LEFT (G cards in positions 1–3):** Swap positions 1 and 3.  
     *(Observed in step 3: G8 in position 3 → moved to 1; R88 in 1 → moved to 3.)*
   - **BOTH_RIGHT (G cards in positions 4–6):** Swap positions 4 and 5, and 6 and 2.  
     *(Observed in step 2: G8 (4) → 3, G77 (6) → 5; B71 (2) → 6, R54 (3) → 2.)*
   - **SPLIT (G cards in both halves):** Swap positions 1 and 3.  
     *(Same as BOTH_LEFT case, but untested for other SPLIT scenarios.)*

2. **K2 (inspects R):**
   - **BOTH_LEFT (R cards in positions 1–3):** Swap positions 2 and 4, and 1 and 6.  
     *(Observed in step 4: R54 (2) → 3, R88 (3) → 4; B71 (6) → 1, G8 (1) → 2.)*
   - **BOTH_RIGHT and SPLIT:** Untested.

3. **K3 (inspects B):**
   - **BOTH_LEFT (B cards in positions 1–3):** Swap positions 3 and 5.  
     *(Observed in step 1: B77 (3) → 5, R54 (5) → 3.)*
   - **BOTH_RIGHT and SPLIT:** Untested.

**Unresolved Cases:**  
- K1's effects for SPLIT cases beyond the observed example (e.g., G in positions 2 and 5) are untested.  
- K2's effects for BOTH_RIGHT or SPLIT scenarios are untested.  
- K3's effects for BOTH_RIGHT or SPLIT scenarios are untested.

**Trajectory Evidence:**  
- **H03** confirms the above rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (BOTH_LEFT).  
- Terminal reward = 1, indicating successful application of these rules to reach the goal.  

**Note:** These rules are provisional and based on a single trajectory. Alternative explanations (e.g., different swap patterns) remain possible for untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q03

**Observed Rules:**
- **K1 (G):** When both G cards are **SPLIT** (one in positions 1-3, one in 4-6), **swap positions 1 and 3**.  
  *Evidence:* Step 2 of H04: `["G47", "B59", "R13", ...]` → `["R13", "B59", "G47", ...]`.

- **K2 (R):** When both R cards are **SPLIT**, **swap positions 1 and 3**.  
  *Evidence:* Step 4 of H04: `["B59", "G47", "R14", ...]` → `["R14", "B59", "G47", ...]`.

- **K3 (B):** When both B cards are **SPLIT**, **rotate the entire queue left by one** (move first element to end).  
  *Evidence:* Steps 1 and 3 of H04:  
  - Step 1: `["G55", "G47", "B59", ...]` → `["G47", "B59", "R13", ...]` (first element `G55` moved to end).  
  - Step 3: `["R13", "B59", "G47", ...]` → `["B59", "G47", "R14", ...]` (first element `R13` moved to end).

**Unresolved Cases:**  
- **BOTH_LEFT** or **BOTH_RIGHT** for any key (no trajectory data tests these scenarios).  
- No evidence of interactions when the same key is pressed with the same split configuration in different states (but problem statement confirms same rule applies).

**Applicability:**  
Use the above rules when the inspected color’s cards are **SPLIT**. For **BOTH_LEFT** or **BOTH_RIGHT**, no action is inferred from this data.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (Green):**  
   - When **green cards are split** (one in positions 1–3, one in 4–6), **swap positions 1 and 3**.  
   - *Evidence:* Trajectory H05, steps 2 and 4. In both cases, pressing K1 with split green cards resulted in swapping the first and third cards (e.g., `[G22, R76, B43, ...]` → `[B43, R76, G22, ...]`).

2. **K3 (Blue):**  
   - When **blue cards are split**, **move the left blue card to the end** (position 6).  
   - *Evidence:* Trajectory H05, step 3. Blue cards were at positions 1 and 5; after pressing K3, the left blue card (B43) moved to position 6.

3. **K2 (Red):**  
   - When **red cards are both in the left half** (positions 1–3), **swap positions 1 and 2, and 3 and 4**.  
   - *Evidence:* Trajectory H05, step 1. Red cards at positions 1 and 3; after pressing K2, they moved to positions 2 and 4, with adjacent cards also shifting.  
   - *Note:* This rule is **provisional** and requires further testing to confirm consistency.

**Unresolved Cases:**  
- The exact effect of **K2 when red cards are split** or both in the right half is **untested**.  
- The **generalization of K1/K3 rules** to other configurations (e.g., K1 with green in both halves) is **not confirmed** by this trajectory alone.

**Applicability:**  
Use the above rules for the observed configurations, but **validate** them with additional trajectories to avoid overfitting.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q03

**Observed Rules:**

- **K3 (B)**  
  - **SPLIT**: When both blue cards are in different halves (e.g., step1: B97 in pos1, B81 in pos5), the left blue card moves to the end (pos6), and the right blue card moves to pos4.  
  - **BOTH_RIGHT**: When both blue cards are in the right half (e.g., step4: B81 in pos5, B97 in pos6), the green cards G4 and G62 swap positions (pos4 ↔ pos2). *This is untested for other cases and may not be a general rule.*

- **K2 (R)**  
  - **SPLIT**: When red cards are split (e.g., step2: R19 in pos1, R36 in pos5), the first non-red card (G62 in pos3) moves to the front (pos1), and R19 moves to pos2.  
  - **BOTH_LEFT**: When both red cards are in the left half (e.g., step6: R19 in pos1, R36 in pos3), the red cards move to positions 2 and 4, and the blue cards B97 and B81 swap (pos6 ↔ pos1). *This may be a coincidence or a secondary effect.*

- **K1 (G)**  
  - **BOTH_LEFT**: When both green cards are in the left half (e.g., step3: G62 in pos1, G4 in pos3), the green cards move to positions 2 and 4. *This may involve swapping with adjacent cards or shifting positions.*

**Unresolved Cases:**  
- K3’s effect on green cards in **BOTH_RIGHT** (step4) lacks a clear pattern and may not be a general rule.  
- K2’s **BOTH_LEFT** action (step6) may involve unintended side effects (e.g., blue card swaps).  
- No evidence for **BOTH_RIGHT** or **SPLIT** rules for K1 or K2 beyond the observed steps.

**Trajectory Evidence:**  
- *H06* steps 1–6 show partial consistency with the above, but no rule is confirmed as universal. Further data is needed to distinguish between plausible explanations.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q03

**Observed Rules from Trajectory H07:**

1. **K1 (G):**
   - **BOTH_RIGHT (G cards in positions 4-6):**  
     Swaps the second element of the left half (position 2) with the third element of the left half (position 3).  
     *Example:* Step 1: `["B65", "R69", "B40", ...]` → `["B65", "B40", "G20", ...]` (R69 ↔ B40).  
   - **SPLIT (G cards in positions 3 and 4):**  
     Swaps the first element (position 1) with the left G card (position 3).  
     *Example:* Step 5: `["B40", "R69", "G20", ...]` → `["G20", "R69", "B40", ...]` (B40 ↔ G20).  

2. **K2 (R):**  
   - **BOTH_RIGHT (R cards in positions 5-6):**  
     Swaps the second element of the left half (position 2) with the sixth element (position 6).  
     *Example:* Step 2: `["B65", "B40", ..., "R99", "R69"]` → `["B65", "R69", ..., "R99", "B40"]` (B40 ↔ R69).  
   - **SPLIT (R cards in positions 2 and 5):**  
     Swaps the second element (position 2) with the third element (position 3).  
     *Example:* Step 6: `["G20", "R69", "B40", ...]` → `["B40", "G20", "R69", ...]` (R69 ↔ B40).  

3. **K3 (B):**  
   - **SPLIT (B cards in positions 1 and 6):**  
     Moves the left B card (position 1) to the end (position 6) and the right B card (position 6) to the fifth position.  
     *Example:* Step 3: `["B65", ..., "B40"]` → `["R69", ..., "B40", "B65"]` (B65 ↔ B40).  

**Applicability:**  
- These rules apply to the observed cases in H07.  
- **Unresolved Cases:**  
  - K1's behavior when G cards are in the left half (BOTH_LEFT) is not tested in H07.  
  - K2's behavior when R cards are in the left half (BOTH_LEFT) is untested.  
  - K3's behavior when B cards are in the left or right halves (BOTH_LEFT/BOTH_RIGHT) is untested.  

**Note:** A single trajectory cannot confirm universal rules. These observations are provisional and subject to refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q03

**Observed Rule (Split Case):**  
When pressing a key associated with a color that is **split** (one card in the left half, one in the right half), **swap the leftmost card of that color with the leftmost non-colored card in the left half**.  

**Evidence from Trajectory H08:**  
- **Step 2 (K1, G split):** G14 (position 3) swaps with B20 (position 1).  
- **Step 6 (K1, G split):** G27 (position 3) swaps with R94 (position 1).  
- **Step 7 (K2, R split):** R94 (position 3) swaps with G27 (position 1).  

**Unresolved Cases:**  
- **BOTH_LEFT and BOTH_RIGHT:** No consistent pattern observed for these cases in this trajectory. For example, K1 (G) in **step 4** (BOTH_LEFT) swaps G14 (position 1) with R94 (position 5), but the rule for this case remains untested.  
- **Other Keys:** Effects of K2 and K3 in BOTH_LEFT/BOTH_RIGHT cases are not determined here.  

**Application:**  
Use the **split-case rule** for K1, K2, K3 when their assigned color is split. For other configurations, further evidence is needed.  

**Trajectory ID:** H08  
**Observations:** Confirmed split-case behavior for G, R, and B.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q03

**Supported Rules:**

- **K1 (G):** When both G cards are in the **left half (positions 1–3)**, the **first card** is swapped with the **first card in the right half** (position 5).  
  - *Evidence:* Trajectory H09, Step 1: G96/G95 in positions 2–3 → R12 (position 1) swapped with B68 (position 5).

- **K3 (B):** When both B cards are **split (one in left, one in right)**, the **left B** moves to the **right half**, and the **right B** moves to the **left half**, with the rest of the queue shifting left.  
  - *Evidence:* Trajectory H09, Step 2: B68 (position 1) and B46 (position 6) → B46 moves to position 5, B68 to position 6; R12/G96/G95/R35 shift left.

- **K2 (R):** When both R cards are in the **left half (positions 1–3)**, the **first and last cards** are swapped.  
  - *Evidence:* Trajectory H09, Step 5: R12 (position 2) and R35 (position 3) → B68 (position 1) and B46 (position 6) swapped.

**Unresolved Cases:**  
- K1 on **BOTH_RIGHT** or **SPLIT** G cards.  
- K3 on **BOTH_LEFT** or **BOTH_RIGHT** B cards (other than Step 3, where B cards were in positions 5–6 and the effect was unclear).  
- K2 on **BOTH_RIGHT** R cards.

**Applicability:**  
These rules apply to the observed configurations in H09. Unconfirmed scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance Q03

**Observed Rules:**  
- **K1 (G):** When green cards are **split** (one in positions 1–3, one in 4–6), swap the **left green card** (position 1) with **position 3**.  
  - *Evidence:* Step 2 of H10 (initial state: G55 in 1, G47 in 4 → swapped to G55 in 3, G47 in 4).  

- **K2 (R):** When red cards are **split** (one in positions 1–3, one in 4–6), swap the **left red card** (position 1 or 2) with **position 3**.  
  - *Evidence:* Step 3 of H10 (R13 in 1, R14 in 5 → swapped to R13 in 2, G55 in 1); Step 4 of H10 (R13 in 2, R14 in 5 → swapped to R13 in 3, B59 in 2).  

- **K3 (B):** When both blue cards are in the **right half** (positions 4–6), swap the **first blue card** (position 4) with **position 2**.  
  - *Evidence:* Step 1 of H10 (B59 in 4, B64 in 6 → swapped to B59 in 2, G47 in 4).  

**Unresolved Cases:**  
- K1 behavior when green cards are **both left** or **both right**.  
- K2 behavior when red cards are **both left** or **both right**.  
- K3 behavior when blue cards are **split** or **both left**.  

**Applicability:**  
These rules apply to the observed scenarios in H10. Other cases remain untested and may have different effects.  

**Terminal Outcome:**  
The trajectory did not reach the goal (reward 0), but the steps align with the derived rules. Further testing is needed to confirm generalization.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q03

**Supported Rules:**

1. **K1 (Green):**  
   - *If both green cards are SPLIT (one in positions 1–3, one in 4–6), swap positions 1 and 3.*  
     - Observed in **H11** steps 1 and 3.  
     - Example: `[R12, G96, R35, G95, B68, B46]` → `[R35, G96, R12, G95, B68, B46]`.

2. **K2 (Red):**  
   - *If both red cards are BOTH_LEFT (positions 1–3), move the first red to position 2 and the third red to position 4.*  
     - Observed in **H11** step 4.  
     - Example: `[R12, G95, R35, G96, B68, B46]` → `[B46, R12, G95, R35, G96, B68]`.  
   - *If red cards are SPLIT (one in 1–3, one in 4–6), move the left red to position 3.*  
     - Observed in **H11** step 5.  
     - Example: `[B46, R12, G95, R35, G96, B68]` → `[G95, B46, R12, R35, G96, B68]`.  
     - **Unconfirmed**: Only one example exists for this case.

3. **K3 (Blue):**  
   - *If both blue cards are BOTH_RIGHT (positions 4–6), swap positions 2 and 4.*  
     - Observed in **H11** step 2.  
     - Example: `[R35, G96, R12, G95, B68, B46]` → `[R35, G95, R12, G96, B68, B46]`.

**Unresolved Cases:**  
- **K2 (Red):** The SPLIT case rule (moving left red to position 3) is untested in other trajectories.  
- **K3 (Blue):** No observations for cases where blue is BOTH_LEFT or SPLIT.  

**Terminal Outcome:**  
The goal state was reached in **H11** using the above rules, confirming their applicability in this instance.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K2 (inspects R):**  
   - **Split Case (R cards in positions 1–3 and 4–6):**  
     Moves the leftmost R to the front (position 1) and swaps the first two elements of the queue.  
     *Evidence:*  
     - Step 1: `["G80","G56","R24",...]` → `["R24","G80","G56",...]` (R24 at position 3 → front; G80 and G56 swapped).  
     - Step 4: `["G56","B34","R24",...]` → `["R24","G56","B34",...]` (R24 at position 3 → front; G56 and B34 swapped).  

   - **Untested Case:**  
     Behavior when R cards are both in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT).  

2. **K3 (inspects B):**  
   - **BOTH_RIGHT Case (B cards in positions 4–6):**  
     Swaps the first B in the right half (position 4) with position 2.  
     *Evidence:*  
     - Step 2: `["R24","G80","G56","B34",...]` → `["R24","B34","G56","G80",...]` (B34 at position 4 → position 2; G80 at position 2 → position 4).  

   - **Untested Case:**  
     Behavior when B cards are split or both in the left half.  

3. **K1 (inspects G):**  
   - **Split Case (G cards in positions 1–3 and 4–6):**  
     Moves the leftmost G to the front (position 1) and swaps the first and third elements.  
     *Evidence:*  
     - Step 3: `["R24","B34","G56","G80",...]` → `["G56","B34","R24","G80",...]` (G56 at position 3 → front; R24 at position 1 → position 3).  

   - **Untested Case:**  
     Behavior when G cards are both in the left or right half.  

**Unresolved Cases:**  
- No evidence for K2 when R cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 when B cards are split or BOTH_LEFT.  
- No evidence for K1 when G cards are BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
These rules apply to the observed conditions in trajectory H12. Other scenarios require further testing.  

**Terminal Outcome:**  
The goal was not reached (reward 0), but intermediate steps align with the provisional rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q03

**Supported Rules:**

- **K1 (Green):**  
  - **SPLIT** (one Green card in left half, one in right half): Swap **positions 1 and 3**.  
    *Observed in step 2 of trajectory H13.*

- **K2 (Red):**  
  - **BOTH_RIGHT** (both Red cards in right half): Swap **positions 2 and 6**.  
    *Observed in step 1 of trajectory H13.*  
  - **BOTH_LEFT** (both Red cards in left half): Swap **positions 1 and 6**, and **positions 2 and 3**.  
    *Observed in step 5 of trajectory H13.*

- **K3 (Blue):**  
  - **BOTH_LEFT** (both Blue cards in left half): Swap **positions 3 and 5**.  
    *Observed in step 3 of trajectory H13.*

**Applicability:**  
These rules apply when the respective key is pressed and the target color cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The same key and case always use the same rearrangement rule.

**Unresolved Cases:**  
- **K1 (Green):** Effects for **BOTH_LEFT** and **BOTH_RIGHT** configurations are untested.  
- **K2 (Red):** Effects for **SPLIT** configuration are untested.  
- **K3 (Blue):** Effects for **BOTH_RIGHT** and **SPLIT** configurations are untested.  

**Note:** A single example cannot establish an "always" or "never" rule. Alternative explanations for untested cases remain possible.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G)**: When both G cards are in the **left half** (positions 1–3), swap **positions 1 and 5**.  
  *Evidence*: Step 2 of trajectory H14: G7 (pos 1) ↔ R50 (pos 5).  

- **K2 (R)**: When both R cards are in the **right half** (positions 4–6), swap **positions 2 and 6**.  
  *Evidence*: Step 1 of H14: B35 (pos 2) ↔ G49 (pos 6).  

- **K3 (B)**: When both B cards are in the **right half** (positions 4–6), swap **positions 2 and 4**.  
  *Evidence*: Step 3 of H14: G7 (pos 2) ↔ B33 (pos 4).  

**Unresolved Cases:**
- **K3 (B)** in **SPLIT** (one B in left, one in right): No consistent rule is established.  
  *Observation*: Step 4 of H14 (B33 in pos 2, B35 in pos 6) triggers a complex rearrangement (pos 1–4 rotation), but the exact rule is **untested** and **not confirmed**.  

**Applicability:**
- Apply the above swaps **only** when the inspected color’s two cards are in the **left** or **right** half.  
- Avoid assuming rules for **SPLIT** cases (e.g., K3 with split B cards) until more data is available.  

**Caveats:**
- A single example (H14) does not confirm **always** or **never** rules.  
- The terminal reward in H14 validates that these swaps can lead to the goal, but other trajectories may reveal exceptions.  

**Trajectory Reference:**  
- H14: Steps 1–4 demonstrate the rules for K1, K2, and K3 in **BOTH_LEFT** and **BOTH_RIGHT** cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q03

**Supported Rules:**
- **K1 (G):** When both G cards are in the right half (positions 4–6), pressing K1 moves each G card **left by one position**.  
  - *Evidence:* Trajectory H15 steps 5 and 6, where G cards shifted from positions 5–6 → 4–5 → 3–4 on consecutive K1 presses.  
- **K2 (R):**  
  - *Both in right half (positions 4–6):* Pressing K2 swaps the two R cards with positions 2 and 4.  
    - *Evidence:* Trajectory H15 step 3: R54 (pos 4), R88 (pos 6) → R88 (pos 2), R54 (pos 4).  
  - *Split (one in left, one in right):* Pressing K2 moves the **left R card to position 3**.  
    - *Evidence:* Trajectory H15 step 4: R88 (pos 2), R54 (pos 4) → R88 (pos 3), R54 (pos 4).  
- **K3 (B):** When split (one in left, one in right), pressing K3 moves the **left B card to position 1** and the **right B card to position 3**.  
  - *Evidence:* Trajectory H15 step 1: B71 (pos 2), B77 (pos 4) → B71 (pos 1), B77 (pos 3).  

**Unresolved Cases:**  
- K1 (G): Effects for *both in left half* or *split* (one in left, one in right) are untested.  
- K2 (R): Effects for *both in left half* are untested.  
- K3 (B): Effects for *both in left half* or *both in right half* are untested.  

**Note:** The same key and case always apply the same rearrangement rule (e.g., K1’s left-shift rule for both-right G cards). Unobserved cases remain hypotheses.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q03

**Supported Rules:**
- **K2 (R) with SPLIT**: When the two red cards are in positions 1–3 and 4–6 (split), pressing K2 rotates the first three cards right by one position.  
  - *Evidence*: In H16, steps 1 and 2 show this pattern:  
    - Step 1: `["R76","B43","B5"]` → `["B5","R76","B43"]` (rotation right).  
    - Step 2: `["B5","R76","B43"]` → `["B43","B5","R76"]` (rotation right).  

- **K1 (G) with BOTH_RIGHT**: When the two green cards are in positions 4–6 (BOTH_RIGHT), pressing K1 moves them to positions 4–5 and shifts the last card of the right half (position 6) to the end.  
  - *Evidence*: In H16, step 3:  
    - Before: `["B43","B5","R76","R33","G97","G22"]` (G cards at 5–6).  
    - After: `["B43","R76","R33","G97","G22","B5"]` (G cards at 4–5; B5 moved to 6).  

**Unresolved Cases:**
- **K1 (G) with BOTH_LEFT**: Not observed in this trajectory.  
- **K1 (G) with SPLIT**: Not observed.  
- **K3 (B) with BOTH_LEFT or BOTH_RIGHT**: Only observed with SPLIT (H16, step 4 and 6), but effects remain ambiguous.  

**Applicability:**  
- Use K2 to rotate the first three cards right when red cards are split.  
- Use K1 to move green cards left when both are in the right half.  
- Avoid assuming rules for untested cases (e.g., K3 with BOTH_LEFT).  

**Cited Trajectory:** H16 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q03

**Supported Rules:**
- **K3 (B) with SPLIT**: When both B cards are split (one in positions 1–3, one in 4–6), pressing **K3** moves the **left B to the front** and the **right B to the end**, rotating the queue left by one. This is supported by steps 3–5 of trajectory **H17**, where repeated K3 presses with SPLIT progressively shifted B cards toward their goal positions.

**Applicability:**
- This rule applies when B cards are split (SPLIT) and K3 is pressed. It explains the transition from `["R7","B34","R24","B70","G56","G80"]` (step 3) to `["B34","R24","G80","G56","B70","R7"]` (step 4), and subsequently to the goal state.

**Unresolved Cases:**
- The initial K3 press in step 2 (before: `["G80","R7","B34","R24","B70","G56"]`) does not align with the SPLIT rule (B34 and B70 are split, but the result doesn't follow the observed pattern). This suggests the rule may require additional conditions (e.g., B card positions relative to the queue midpoint) or that step 2's outcome is an exception.

**Citations:**
- Trajectory **H17**, steps 3–5 confirm the SPLIT rule for K3. Step 2 remains unexplained by this rule.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (G - Green):**  
   - **When:** Both G cards are in the right half (positions 4-6, *BOTH_RIGHT*).  
   - **Effect:** Swaps the two G cards to split them (one moves to position 3, the other to position 5).  
   - **Evidence:** Trajectory H18, Step 1: G59 (pos 4) → pos 3; G44 (pos 6) → pos 5.  

2. **K3 (B - Blue):**  
   - **When:** B cards are split (one in left half, one in right half, *SPLIT*).  
   - **Effect:** Moves the left B to the right half and the right B to the left half, shifting their positions closer to the ends of their respective halves.  
   - **Evidence:** Trajectory H18, Steps 2–4: B24 (pos 1 → 6 → 5 → 4); B38 (pos 4 → 3 → 2 → 1).  

3. **K2 (R - Red):**  
   - **When:** R cards are split (one in left half, one in right half, *SPLIT*).  
   - **Effect:** Moves the left R to position 1 and the right R to position 6.  
   - **Evidence:** Trajectory H18, Step 5: R39 (pos 3 → 1); R81 (pos 5 → 6).  

**Unresolved Cases:**  
- K1’s behavior when G cards are in the left half (*BOTH_LEFT*) or split (*SPLIT*).  
- K3’s behavior when B cards are in the left half (*BOTH_LEFT*) or right half (*BOTH_RIGHT*).  
- K2’s behavior when R cards are in the same half (*BOTH_LEFT* or *BOTH_RIGHT*).  

**Applicability:**  
Use the above rules for their specific conditions. Avoid assuming generalizations beyond observed cases (e.g., K3 may not always shift B cards to the ends when split).  

**Trajectory Reference:**  
- H18: Demonstrates K1 (G), K3 (B), and K2 (R) effects in *SPLIT* and *BOTH_RIGHT* scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q03

**Observed Rules:**

- **K1 (G):**  
  When the two **G** cards are **SPLIT** (one in positions 1–3, one in 4–6), **swap the first card (position 1) with the leftmost G card** (e.g., position 3 in trajectory H19's first step).  
  - *Evidence:* Trajectory H19, step 1: `[B24, R39, G59, R81, B38, G44]` → `[G59, R39, B24, R81, B38, G44]`.

- **K3 (B):**  
  - **BOTH_LEFT:** When the two **B** cards are in positions 1–3, **swap positions 3 and 5**.  
    - *Evidence:* Trajectory H19, step 4: `[B24, R81, B38, G44, G59, R39]` → `[B24, R81, G59, G44, B38, R39]`.  
  - **SPLIT:** When the two **B** cards are split (one in 1–3, one in 4–6), **swap the left B with position 2** and the right B with **position 4**.  
    - *Evidence:* Trajectory H19, step 2: `[G59, R39, B24, R81, B38, G44]` → `[R39, B24, R81, B38, G44, G59]`.  

**Unresolved Cases:**  
- **K3 (B) when SPLIT with B in positions 1 and 5:** Trajectory H19, step 5, shows an unexplained transformation: `[B24, R81, G59, G44, B38, R39]` → `[R81, G59, G44, B38, R39, B24]`. This does not align with the observed SPLIT rule (swap positions 2 and 4). Alternative explanations (e.g., swapping positions 1–2 and 5–6) are possible but untested.  

**Applicability:**  
- Rules for **K1** and **K3** are supported by multiple steps in H19.  
- **K2 (R)** is untested in this trajectory.  

**Limitations:**  
- No evidence for **K2** or cases where **K1** encounters **BOTH_LEFT** or **BOTH_RIGHT** G cards.  
- The fifth step of H19 introduces an untested variation for **K3**.  

**Skill Summary:**  
Use **K1** to swap position 1 with the leftmost G when G is split. Use **K3** to swap positions 3 and 5 when B is BOTH_LEFT, or swap positions 2 and 4 when B is SPLIT. Avoid assuming universal rules for untested cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q03

**Key Behavior Rules (Observed from Trajectory H20):**

1. **K1 (G):**  
   - **BOTH_RIGHT (positions 4–6):** Swap positions **2 ↔ 3**.  
     *Evidence:* In step 3, both G cards were in positions 4 and 5. Pressing K1 swapped R37 (pos 2) and R9 (pos 3), resulting in `[B15, R9, G64, G52, B83, R37]`.

2. **K2 (R):**  
   - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 6** and **2 ↔ 5**.  
     *Evidence:* In step 2, both R cards were in positions 1 and 2. Pressing K2 swapped R37 (pos 1) with B15 (pos 6) and R9 (pos 2) with B83 (pos 5), yielding `[B15, R37, R9, G64, G52, B83]`.

3. **K3 (B):**  
   - **BOTH_RIGHT (positions 4–6):** Swap positions **2 ↔ 4**.  
     *Evidence:* In step 1, both B cards were in positions 5 and 6. Pressing K3 swapped G52 (pos 2) with R9 (pos 4), resulting in `[R37, R9, G64, G52, B83, B15]`.  
   - **SPLIT (one in left, one in right):** Swap the left B card with position **1**, and the right B card with position **6**.  
     *Evidence:* In step 4, B15 (pos 1) and B83 (pos 5) were split. Pressing K3 swapped B15 to pos 6 and R9 (pos 2) to pos 1, yielding `[R9, G64, G52, B83, R37, B15]`.

**Unresolved Cases:**  
- **K1 (G):** No evidence for **BOTH_LEFT** or **SPLIT** scenarios.  
- **K2 (R):** No evidence for **BOTH_RIGHT** or **SPLIT** scenarios.  
- **K3 (B):** No evidence for **BOTH_LEFT** scenarios.  

**Applicability:**  
Apply the above rules for the observed cases. Avoid assuming untested scenarios (e.g., K1 with split G cards). Use trajectory H20's transitions to guide future actions.
</trajectory_skill>