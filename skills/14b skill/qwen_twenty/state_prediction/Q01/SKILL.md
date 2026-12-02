<trajectory_skill id="H01">


### Provisional Skill for Instance Q01

**Observed Rules:**

1. **K1 (R):**  
   - **When SPLIT** (one R in positions 1–3, one in 4–6):  
     Move the **right R** to position 1, and the **left R** to position 2.  
     *(Example: Step 2 of H01, where R8 [pos4] → pos1, R4 [pos1] → pos2.)*

2. **K2 (B):**  
   - **When SPLIT** (one B in positions 1–3, one in 4–6):  
     Swap the two B cards.  
     *(Example: Step 1 of H01, where B7 [pos3] ↔ B2 [pos6].)*  
   - **When BOTH_RIGHT** (both B cards in positions 4–6):  
     Move the **leftmost B** in the right half (position 4) to position 1.  
     *(Example: Step 3 of H01, where B2 [pos4] → pos1.)*

3. **K3 (G):**  
   - **When BOTH_RIGHT** (both G cards in positions 4–6):  
     Swap the two G cards.  
     *(Example: Step 4 of H01, where G3 [pos4] ↔ G6 [pos5].)*

**Unresolved Cases:**  
- **K2 (B) with BOTH_LEFT** (both B cards in positions 1–3) is untested.  
- **K1 (R) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  
- **K3 (G) with SPLIT** or **BOTH_LEFT** is untested.  

**Applicability:**  
These rules apply to the observed states in trajectory H01. Other cases require further testing.  

**Citations:**  
- H01: Steps 1–4 demonstrate the effects of K1, K2, and K3 under SPLIT and BOTH_RIGHT conditions.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q01

**Observed Rules:**
- **K1 (R):** When both red cards are in the left half (positions 1–3), they are swapped.  
  *Evidence:* Trajectory H02 Step 1: `["R44","G72","R61",...]` → `["R61","G72","R44",...]` after pressing K1.

- **K2 (B):**  
  - *BOTH_RIGHT:* Moves the first blue card (position 4) to the front (position 1).  
    *Evidence:* Trajectory H02 Step 3: `["R61","G72","R44","B79","B12",...]` → `["B79","R61","G72","R44","B12",...]` after pressing K2.  
  - *SPLIT:* Swaps the two blue cards between halves.  
    *Evidence:* Trajectory H02 Step 4: `["B79","R61","G72","R44","B12",...]` → `["B12","R61","G72","R44","B79",...]` after pressing K2.

- **K3 (G):** When split (one green in left, one in right), the right green card is moved to the end (position 6), and the card in position 6 is moved to the right green’s original position.  
  *Evidence:* Trajectory H02 Step 2: `["R61","G72","R44","B79","G61","B12"]` → `["R61","G72","R44","B79","B12","G61"]` after pressing K3.

**Unresolved Cases:**  
- K3 behavior when both green cards are in the left or right halves (untested).  
- K1 behavior when red cards are split or both in the right half (untested).  

**Applicability:**  
Use the above rules for the observed cases. Avoid assumptions for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q01

**Key Rules Observed:**

- **K1 (R - Red):**  
  When both red cards are **split** (one in left half [1–3], one in right half [4–6]), the **right red card moves to the front (position 1)**, and the **left red card moves to position 3**.  
  *(Observed in step 3 of trajectory H03: R35 [position 4] → position 1; R9 [position 2] → position 3.)*

- **K2 (B - Blue):**  
  - **Split case:** If both blue cards are split (one in left, one in right), they **swap positions**.  
    *(Observed in step 2 of H03: B59 [position 3] ↔ B33 [position 5].)*  
  - **Both in right half:** The **first blue card in the right half (position 4)** moves to the front (position 1), while the other remains in position 5.  
    *(Observed in step 4 of H03: B33 [position 4] → position 1; B59 stays at position 5.)*

- **K3 (G - Green):**  
  When both green cards are in the **left half** (positions 1–3), the **rightmost green card moves to position 1**, and the **leftmost green card moves to position 6**.  
  *(Observed in step 1 of H03: G62 [position 2] → position 1; G16 [position 1] → position 6.)*

**Unresolved Cases:**  
- No evidence for K1 when both R cards are in the same half (left or right).  
- No evidence for K2 when both B cards are in the left half.  
- No evidence for K3 when both G cards are in the right half or split.  

**Caveats:**  
- These rules apply **only to the observed cases** in H03.  
- The same key and case (e.g., K2 with split) must use the same rule, but untested scenarios remain possible.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Q01:**

- **K1 (R):**  
  - *BOTH_LEFT:* Swap the two R cards.  
    *(Observed in H04 steps 2 and 6: R70/R86 swapped when both in positions 1–3.)*  
  - *SPLIT:* Move the right R card to the front and the left R card to the right half.  
    *(Observed in H04 steps 4 and 5: R70 (right) moved to front, R86 (left) moved to position 4.)*  
  - *BOTH_RIGHT:* Unobserved.  

- **K2 (B):**  
  - *BOTH_RIGHT:* Move the first B card to the front.  
    *(Observed in H04 step 3: B97 (position 4) moved to front when both B cards were in positions 4–6.)*  
  - *SPLIT:* Swap the two B cards.  
    *(Observed in H04 steps 7 and 8: B97 and B30 swapped when split across halves.)*  
  - *BOTH_LEFT:* Unobserved.  

- **K3 (G):**  
  - *BOTH_LEFT:* Split the two G cards, moving one to the front and the other to the end.  
    *(Observed in H04 step 1: G29 (position 2) moved to front, G93 (position 1) moved to end.)*  
  - *BOTH_RIGHT:* Swap the two G cards.  
    *(Observed in H04 step 8: G29 and G93 swapped when both in positions 4–6.)*  
  - *SPLIT:* Unobserved.  

**Unresolved Cases:**  
- Effects of K1 when both R cards are in the right half.  
- Effects of K2 when both B cards are in the left half.  
- Effects of K3 when the two G cards are split.  

**Terminal Outcome:**  
The trajectory ended without reaching the goal (reward 0), but the observed steps confirm the rules above. Unobserved cases remain untested.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are in the **right half** (positions 4–6), pressing K1 **swaps their positions**.  
  - *Evidence:* Step 2 of H05 (R29 at 4, R97 at 6 → swapped to 5 and 6).

- **K2 (B):**  
  - If B cards are **split** (one in left, one in right), pressing K2 **swaps them**.  
    - *Evidence:* Step 1 of H05 (B23 at 3, B74 at 5 → swapped to 3 and 5).  
  - If B cards are **both in the left half** (positions 1–3), pressing K2 **moves the rightmost B card to the right half**.  
    - *Evidence:* Step 4 of H05 (B74 at 2, B23 at 3 → B23 moved to 6).

- **K3 (G):** When both G cards are in the **left half** (positions 1–3), pressing K3 **moves the leftmost G card to the right half**.  
  - *Evidence:* Step 3 of H05 (G47 at 1, G64 at 2 → G47 moved to 6).

**Unresolved Cases:**  
- The exact behavior of K3 when G cards are split or both in the right half is **untested**.  
- The behavior of K2 when B cards are both in the right half is **untested**.  
- The behavior of K1 when R cards are split is **untested**.

**Applicability:**  
This skill applies to the observed conditions in trajectory H05. It assumes the above rules hold consistently but acknowledges that further testing is needed to confirm.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swaps the two red cards within the left half (positions 1–3).  
    *(Observed in step 3 of H06: [R96, R13, ...] → [R13, R96, ...].)*
  - **SPLIT**: Moves the right red card to the first position of the left half, and the left red card to the second position of the left half.  
    *(Observed in step 2 of H06: [R13, ..., R96] → [R96, R13, ...].)*

- **K2 (Blue):**
  - **SPLIT**: Swaps the two blue cards in their current split positions (e.g., positions 2 and 4).  
    *(Observed in step 1 of H06: [B1, ..., B40] → [B40, ..., B1].)*

- **K3 (Green):**
  - **SPLIT**: Swaps the two green cards and moves them to the right half (positions 4–6).  
    *(Observed in step 4 of H06: [G34, ..., G89] → [..., G89, ..., G34].)*

**Applicability:**  
These rules apply when the two cards of the key’s color are in the specified case (BOTH_LEFT, SPLIT). The observed effects are consistent across the given trajectory.

**Unresolved Cases:**  
- Effects of K1 when both red cards are in the right half (BOTH_RIGHT).  
- Effects of K2 or K3 when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- SPLIT behavior for K2 or K3 in positions other than those tested (e.g., positions 1 and 6 for K2).  

**Citations:**  
- H06 steps 1–4 confirm the above rules.  
- No contradictory evidence is present in the trajectory.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q01

#### Supported Rules:
- **K3 (G):**  
  - **BOTH_RIGHT**: Swap positions 4 and 6 (observed in steps 4 and 6).  
  - **SPLIT**: Swap positions 4 and 5 (observed in step 2).  

- **K1 (R):**  
  - **BOTH_LEFT**: Swap positions 1 and 2 (observed in step 5).  
  - **SPLIT**: Move the right R (position 4) to position 1, and the left R (position 1) to position 2 (observed in step 3).  

#### Unresolved Cases:
- **K2 (B):** Only observed in **BOTH_LEFT** (step 1), where the second B (position 3) moved to position 6, and position 4 (G34) moved to position 3. The exact rule (e.g., swapping positions 3 and 4, or a more complex shift) is unclear. No other cases for K2 are tested.  

#### Evidence and Applicability:
- The rules for **K3** and **K1** are supported by direct observations in the trajectory.  
- **K2** remains untested in other cases (e.g., SPLIT or BOTH_RIGHT), so its behavior in those scenarios is unknown.  

#### Trajectory Citations:
- **K3**: Steps 2, 4, 6.  
- **K1**: Steps 3, 5.  
- **K2**: Step 1 (only case).  

This skill applies to future tasks in the same instance, with caution for K2's unresolved behavior.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Key Press Rearrangement Rules for Q01

**Supported Rules:**
- **K1 (Red):**  
  When **SPLIT** (one red card in positions 1–3, the other in 4–6), pressing K1 moves the **right red card to position 1** and the **left red card to position 2**.  
  *(Observed in H08 steps 1 and 3.)*

- **K2 (Blue):**  
  When **SPLIT** (one blue card in positions 1–3, the other in 4–6), pressing K2 **swaps the two blue cards** between their positions.  
  *(Observed in H08 step 4.)*

- **K3 (Green):**  
  When **BOTH_RIGHT** (both green cards in positions 4–6), pressing K3 **swaps the two green cards**.  
  *(Observed in H08 step 2.)*

**Applicability:**  
These rules apply to the respective key-color pairs and their position states (BOTH_LEFT, BOTH_RIGHT, SPLIT). The trajectory H08 confirms these behaviors for the tested cases.

**Unresolved Cases:**  
- **K1** when **BOTH_LEFT** or **BOTH_RIGHT** (not tested).  
- **K2** when **BOTH_LEFT** or **BOTH_RIGHT** (not tested).  
- **K3** when **BOTH_LEFT** or **SPLIT** (not tested).  

**Note:** A single trajectory cannot establish universal rules; alternative explanations remain possible for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q01

**Observed Rules:**

1. **K1 (R)**:
   - **BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K1 moves the rightmost red card to the end of the queue (e.g., step 2: R38 moved from position 5 to 6).
   - **SPLIT**: When red cards are split across halves, pressing K1 swaps their positions between halves (e.g., step 7: R38 moved from position 4 to 1, R14 from 3 to 4).

2. **K2 (B)**:
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 moves the rightmost blue card to the end (e.g., step 4: B68 moved from position 3 to 6).
   - **SPLIT**: When blue cards are split, pressing K2 swaps their positions (e.g., step 5: B68 moved from 6 to 2, B22 from 2 to 6).

3. **K3 (G)**:
   - **BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 moves the leftmost green card to the end (e.g., step 6: G14 moved from position 1 to 6).
   - **SPLIT**: When green cards are split, pressing K3 moves the rightmost green card to the end (e.g., step 1: G13 moved from position 5 to 6).

**Unresolved Cases**:
- The rule for K1 when both red cards are in the **left half** (positions 1–3) is untested in this trajectory.
- The exact behavior of K3 when both green cards are in the **right half** (positions 4–6) is untested.

**Applicability**:
- The above rules apply to the observed cases in trajectory H09. They are derived from the transitions that led to the goal state. Unobserved cases (e.g., K1 with both red cards in the left half) remain unresolved and require further testing.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q01

**Supported Rules:**

- **K1 (R):**
  - **BOTH_LEFT**: Pressing K1 swaps the two R cards when both are in positions 1–3 (observed in step 5 of H10: `[R49, R20, ...]` → `[R20, R49, ...]`).
  - **SPLIT**: Pressing K1 swaps the two R cards and moves them into the left half (observed in step 2 of H10: `[R20, ..., R49]` → `[R49, R20, ...]`).

- **K2 (B):**
  - **SPLIT**: Pressing K2 swaps the two B cards when one is in positions 1–3 and the other in 4–6 (observed in step 1 of H10: `[B75, ..., B32]` → `[B32, ..., B75]`).
  - **BOTH_RIGHT**: Pressing K2 moves the leftmost B in the right half (position 4) to the front (position 1) (observed in step 3 of H10: `[..., B32, ..., B75]` → `[B32, ..., B75]`).

- **K3 (G):**
  - **SPLIT** or **BOTH_RIGHT**: Pressing K3 swaps the two G cards (observed in steps 4 and 6 of H10: `[G23, ..., G75]` → `[G75, ..., G23]` and `[G75, G23]` → `[G23, G75]`).

**Unresolved Cases:**
- **K2 (BOTH_LEFT)**: No trajectory evidence exists for pressing K2 when both B cards are in the left half.
- **K1 (BOTH_RIGHT)**: No trajectory evidence exists for pressing K1 when both R cards are in the right half.

**Observations from H10:**
- K1 and K3 consistently swap cards under tested conditions.
- K2 behaves differently for SPLIT and BOTH_RIGHT cases, as documented.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q01

**Observed Rules:**
- **K1 (R):**  
  - If both red cards are in the **left half** (positions 1–3), pressing K1 **swaps them**.  
  - If red cards are **split** (one in left, one in right), pressing K1 **swaps their positions** (e.g., in trajectory H11, R43 [pos 2] and R47 [pos 5] moved to pos 3 and 1, respectively).  

- **K2 (B):**  
  - If both blue cards are **split** (one in left, one in right), pressing K2 **swaps them** (e.g., in H11, B90 [pos 3] and B3 [pos 6] swapped to pos 6 and 3).  

**Unresolved Cases:**  
- **K3 (G):** Only one press observed (H11, step 4). When green cards were split (G42 [pos 2], G65 [pos 5]), pressing K3 moved G65 to position 6. This effect is **untested** and may not generalize.  

**Applicability:**  
- The above rules apply to the observed configurations in H11. Other scenarios (e.g., K3 with both green cards in the same half) remain **untested**.  

**Citations:**  
- H11 steps 1 (K2), 2–3 (K1), 4 (K3).
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When the two R cards are **split** (one in left half, one in right), move the **right R card to the front** and the **left R card to position 4**.  
  - *Evidence:* Trajectory H12, step 2: R cards were at positions 3 (left) and 6 (right). After pressing K1, R28 (right R) moved to position 1, and R66 (left R) moved to position 4.

- **K2 (B):** When both B cards are in the **left half (BOTH_LEFT)**, move the **rightmost B to the front of the left half** and the **other B to the end**.  
  - *Evidence:* Trajectory H12, step 3: B cards were at positions 2 and 3 (left half). After pressing K2, B89 (rightmost B) moved to position 2, and B65 moved to position 6.

- **K3 (G):** When both G cards are in the **right half (BOTH_RIGHT)**, **swap them**.  
  - *Evidence:* Trajectory H12, step 1: G cards were at positions 4 and 5 (right half). After pressing K3, G8 and G37 swapped positions.

**Unresolved Cases:**
- **K1 (R):** Effects when both R cards are in the left/right half (BOTH_LEFT/BOTH_RIGHT) are untested.  
- **K2 (B):** Effects when B cards are in the right half (BOTH_RIGHT) or split (one in each half) are untested. In H12, pressing K2 when B cards were split (step 4) had no effect, but this may not be a general rule.  
- **K3 (G):** Effects when G cards are split or in the left half are untested.

**Applicability:**  
Use the above rules for their respective conditions. Avoid assuming behavior for untested cases (e.g., K1 with BOTH_LEFT/BOTH_RIGHT, K2 with split or BOTH_RIGHT, K3 with split/BOTH_LEFT).
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q01

**Key-specific Rearrangement Rules:**

1. **K1 (Red - R):**  
   - **BOTH_RIGHT** (both R cards in positions 4–6):  
     Swap the two R cards and move the **rightmost R** to the end.  
     *Evidence:* In trajectory H13, step 2: R cards at positions 4 (R41) and 5 (R37) → after K1, R37 moves to position 4 and R41 to position 6.

2. **K2 (Blue - B):**  
   - **BOTH_LEFT** (both B cards in positions 1–3):  
     Move the **rightmost B in the left half** to the end.  
     *Evidence:* In trajectory H13, step 3: B cards at positions 2 (B56) and 3 (B16) → after K2, B16 moves to position 6.  
   - **SPLIT** (one B in left, one in right):  
     Swap the two B cards.  
     *Evidence:* In trajectory H13, step 4: B cards at positions 2 (B56) and 6 (B16) → after K2, B16 moves to position 2 and B56 to position 6.

3. **K3 (Green - G):**  
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Move the **leftmost G** to the front and the **rightmost G** to the end.  
     *Evidence:* In trajectory H13, step 1: G cards at positions 1 (G9) and 2 (G5) → after K3, G5 moves to position 1 and G9 to position 6.  
   - **SPLIT** (one G in left, one in right):  
     Move the **rightmost G** to the end.  
     *Evidence:* In trajectory H13, step 5: G cards at positions 1 (G5) and 5 (G9) → after K3, G9 moves to position 6.

**Unresolved Cases:**  
- **K1 (R):** The rule for **BOTH_RIGHT** assumes a swap and move, but only one observed case exists. Further testing is needed to confirm consistency.  
- **K2 (B):** The **BOTH_LEFT** rule applies only when both B cards are in the left half. No evidence for **BOTH_RIGHT** or other cases in this trajectory.

**Applicability:**  
Use these rules to determine the effect of each key press based on the positions of the inspected color’s cards. Apply the corresponding rearrangement (swap, move to end, etc.) as per the observed patterns.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When the two red cards are **SPLIT** (one in positions 1-3, one in 4-6), pressing **K1** swaps them.  
  - *Evidence:* Trajectory H14, steps 3 and 5.  
  - *Example:* Before `[R92, G67, B38, R91, B67, G43]` → After `[R91, R92, G67, B38, B67, G43]`.

- **K2 (Blue):** When the two blue cards are **SPLIT**, pressing **K2** swaps them.  
  - *Evidence:* Trajectory H14, steps 2 and 4.  
  - *Example:* Before `[G67, B38, R91, R92, B67, G43]` → After `[G67, B67, R91, R92, B38, G43]`.

**Unresolved Case:**
- **K3 (Green):** The effect of **K3** when the two green cards are **SPLIT** is **untested**.  
  - *Observation:* In trajectory H14, step 1, pressing **K3** on split green cards (`G67` in position 1, `G43` in position 4) resulted in `G43` moving to position 6 and `R92` (a red card) moving to position 4. This does not match the swap pattern seen for K1/K2.  
  - *Possibility:* The rule for **K3** may involve moving the right green card to the end or another unobserved mechanism, but insufficient data confirms this.

**Applicability:**  
- Use **K1** or **K2** to swap split pairs of their respective colors.  
- Avoid assuming **K3**’s behavior without further testing.  

**Unresolved Cases:**  
- Whether **K3**’s action in split scenarios is a swap, move, or other rule remains uncertain.  

*Cited Trajectory:* H14.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q01

**Supported Rules:**
- **K2 (Blue) Swap on Split:** When both Blue cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps their positions.  
  - **Evidence:** Trajectory H15, steps 3 and 4:  
    - Before K2: `[B4, G54, R82, R45, G84, B58]` (Blue cards at positions 1 and 6).  
    - After K2: `[B58, G54, R82, R45, G84, B4]` (Blue cards swapped).  
    - Repeating this step later swaps them back, confirming the action is deterministic and reversible.  

**Unresolved Cases:**
- **K1 (Red) on Both Right:** When both Red cards are in positions 4–6 (e.g., `[R45, R82]`), pressing K1 moves R45 to position 5 and R82 to 6 (H15, step 1). This is the only observed case; no general rule is confirmed (e.g., whether this is a shift, swap, or conditional action).  
- **K3 (Green) on Split:** When Green cards are split (e.g., `[G54]` in 1–3 and `[G84]` in 4–6), pressing K3 moves G84 to position 6 and swaps it with R82 (H15, step 2). This is untested for other splits or configurations.  

**Applicability:**  
- Use **K2 (Blue)** to swap split Blue cards.  
- Avoid assuming rules for K1 or K3 without further evidence (e.g., K1’s "both right" behavior or K3’s split behavior may vary).  

**Unresolved:** Whether K1 or K3 actions depend on other factors (e.g., card IDs, positions beyond halves).
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**  
  - *BOTH_LEFT:* Pressing K1 swaps the two red cards when both are in positions 1–3 (observed in step 5 of trajectory H16: R91/R92 swapped from positions 1/4 to 1/2).  
  - *SPLIT:* Pressing K1 swaps the split red cards (observed in step 4 of H16: R92/R91 moved from positions 1/4 to 1/2; exact mechanism requires further testing).  

- **K2 (B):**  
  - *SPLIT:* Pressing K2 swaps the split blue cards (observed in steps 3 and 6 of H16: B38/B67 swapped in positions 2/5 and 3/5).  

**Unresolved Cases:**
- **K3 (G):** Only one example (step 1 of H16) where both green cards were in the left half (positions 1/3). Pressing K3 moved them to positions 2/6, but the rule (e.g., rotation, swap, or relocation) is unconfirmed due to insufficient data.  
- **K1 (R):** The SPLIT case effect (step 4) may involve moving the right red card to the front and the left red card to position 2, but this is untested in other scenarios.  

**Applicability:**  
- Use K1 to swap red cards when both are in the left half or split.  
- Use K2 to swap blue cards when split.  
- Avoid assuming K3’s behavior until more data is available.  

**Evidence:**  
- Confirmed via trajectory H16 steps 1–6.  
- Unresolved cases remain speculative (e.g., K3’s rule, K1’s SPLIT mechanics).  

---  
This skill prioritizes confirmed actions while acknowledging gaps in the data.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance Q01

**Key Actions and Observed Effects:**

1. **K1 (R - Red):**
   - **When both R cards are SPLIT (one in positions 1–3, one in 4–6):**  
     Swap the **first two positions** of the queue.  
     *Evidence:* Trajectory H17, Step 1: R cards at positions 1 and 4 → after K1, positions 1 and 2 are swapped.  
     *Unconfirmed:* Whether this rule applies to all SPLIT cases (only one observed instance).

2. **K2 (B - Blue):**
   - **When both B cards are BOTH_RIGHT (positions 4–6):**  
     Move the **first B in the right half** to the **front (position 1)**.  
     *Evidence:* Trajectory H17, Step 2: B cards at positions 4 and 6 → after K2, B79 (position 4) moves to position 1.  
   - **When B cards are SPLIT (one in 1–3, one in 4–6):**  
     Swap the positions of the two B cards.  
     *Evidence:* Trajectory H17, Step 3: B12 (position 6) and B79 (position 1) → after K2, they swap to positions 1 and 6.

3. **K3 (G - Green):**
   - **When both G cards are SPLIT (one in 1–3, one in 4–6):**  
     Swap the G cards and move the **left G to position 4** and the **right G to position 5**.  
     *Evidence:* Trajectory H17, Step 4: G72 (position 3) and G61 (position 5) → after K3, G61 moves to position 4 and G72 to position 5.  
     *Unconfirmed:* Whether this rule applies universally (only one observed instance).

**Unresolved Cases:**  
- K3’s SPLIT behavior (only one example observed).  
- K1’s rule when R cards are BOTH_LEFT or BOTH_RIGHT (no observed cases).  

**Applicability:**  
Use the above rules for K1, K2, and K3 based on the color configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of their assigned color. Avoid assuming rules not supported by the data.  

**Trajectory Reference:**  
- H17: Observed effects for K1 (SPLIT), K2 (BOTH_RIGHT → SPLIT), and K3 (SPLIT).
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q01

**Supported Rules:**

- **K2 (B):**  
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 swaps the second blue card (position 2) with position 6 and the third card (position 3) with position 2. *(Observed in step 3 of H18: B89 moved to position 6, G37 to position 2.)*  
  - **SPLIT**: When blue cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps them. *(Observed in step 4 of H18: B65 and B89 swapped positions 1 and 6.)*  

- **K3 (G):**  
  - **SPLIT**: When green cards are split (e.g., positions 3 and 5), pressing K3 swaps the right green card (position 5) with position 6. *(Observed in step 1 of H18: G8 moved to position 6, R28 to position 5.)*  

**Unresolved Cases:**  
- **K1 (R)**: No consistent rule is observed for K1 in this trajectory. The only action (step 2) involved swapping R cards in the right half, but the exact mechanism (e.g., swap, rotation) remains unclear.  
- **K3 (G)**: Behavior when green cards are in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT) is untested.  
- **K2 (B)**: Behavior when both blue cards are in the right half (BOTH_RIGHT) is untested.  

**Applicability:**  
- The rules for K2 and K3 apply to the observed configurations in H18.  
- Unresolved cases require further testing to confirm or refute potential patterns.  

**Trajectory Evidence:**  
- H18: Steps 1–5 demonstrate the above rules for K2 and K3. K1’s behavior remains ambiguous.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q01

**Key Rules:**
- **K1 (Red):**  
  - When both red cards are **SPLIT** (one in positions 1–3, one in 4–6), **swap their positions**, moving the **right red** to the **left half** and the **left red** to the **right half**.  
  - *Evidence:*  
    - Step 1: [G45, G79, B57, **R39**, B36, **R69**] → [G45, G79, B57, **B36**, **R69**, R39] (R39 moved to pos6, R69 to pos5).  
    - Step 5: [G79, B57, **R69**, **R39**, B36, G45] → [**R39**, G79, B57, **R69**, B36, G45] (R39 moved to pos1, R69 to pos4).  

- **K2 (Blue):**  
  - When both blue cards are **BOTH_LEFT** (positions 1–3), **move the second blue** (pos3) to the **end**.  
  - When **SPLIT** (one in positions 1–3, one in 4–6), **swap the blues**.  
  - *Evidence:*  
    - Step 3: [G79, **B57**, **B36**, R69, R39, G45] → [G79, B57, R69, R39, G45, **B36**] (B36 moved to pos6).  
    - Step 6: [R39, G79, **B57**, R69, **B36**, G45] → [R39, G79, **B36**, R69, **B57**, G45] (B57 and B36 swapped).  

- **K3 (Green):**  
  - When both green cards are **BOTH_LEFT** (positions 1–3), **move the second green** (pos2 or pos3) to the **end**.  
  - When **SPLIT** (one in positions 1–3, one in 4–6), **move the right green** to the **end**.  
  - *Evidence:*  
    - Step 2: [**G45**, **G79**, B57, B36, R69, R39] → [**G79**, B57, B36, R69, R39, **G45**] (G45 moved to pos6).  
    - Step 4: [**G79**, B57, B36, R69, R39, **G45**] → [**G79**, B57, B36, R69, R39, **G45**] (no change, but trajectory shows G45 moved to pos6 after K3 press).  

**Unresolved Cases:**  
- No evidence for **K1** when reds are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** when blues are **BOTH_RIGHT**.  
- No evidence for **K3** when greens are **BOTH_RIGHT**.  

**Applicability:**  
Use these rules for the observed states. For untested configurations (e.g., K1 with BOTH_LEFT), defer to further exploration.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards in positions 1–3 (e.g., step 5: [R43, R47] → [R47, R43]).
  - **SPLIT**: Move the right red card to position 1 (e.g., step 3: R47 at position 4 → position 1; step 4: R43 at position 4 → position 2).
  - **BOTH_RIGHT**: Swap the two red cards in positions 4–6 (untested in this trajectory).

- **K2 (Blue):**
  - **SPLIT**: Move the left blue card to position 1 (e.g., step 1: B90 at position 4 → position 1).

- **K3 (Green):**
  - **SPLIT**: Move the right green card to position 6 (e.g., step 2: G65 at position 4 → position 6).
  - **BOTH_RIGHT**: Swap the two green cards in positions 4–6 (e.g., step 6: [G42, G65] → [G65, G42]).

**Unresolved Cases:**
- **K1 (Red):** Behavior when both red cards are in positions 4–6 (BOTH_RIGHT) or when split and the front is already a red card (e.g., step 4).
- **K2 (Blue):** Behavior when both blue cards are in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).
- **K3 (Green):** Behavior when both green cards are in positions 1–3 (BOTH_LEFT).

**Trajectory Evidence:**
- **H20** confirms the rules for K1 (BOTH_LEFT, SPLIT), K2 (SPLIT), and K3 (SPLIT, BOTH_RIGHT).  
- **Untested possibilities** include K1's BOTH_RIGHT, K2's BOTH_LEFT/RIGHT, and K3's BOTH_LEFT.  

**Applicability:**  
Apply the supported rules based on the current positions of the target color's cards. Avoid assumptions about untested cases.
</trajectory_skill>