<trajectory_skill id="H01">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *If the two red cards are split (one in positions 1–3, one in 4–6), swap them.*  
  - *Evidence:* Step 2 (trajectory H01) swapped R4 and R8 after K1 pressed.

- **K2 (Blue):**  
  - *If the two blue cards are split, swap them.*  
    - *Evidence:* Step 1 (H01) swapped B7 and B2 after K2 pressed.  
  - *If both blue cards are in the right half (positions 4–6), move the leftmost blue card to the front.*  
    - *Evidence:* Step 3 (H01) moved B2 (position 4) to front after K2 pressed.

- **K3 (Green):**  
  - *If both green cards are in the right half (positions 4–6), swap them.*  
    - *Evidence:* Step 4 (H01) swapped G3 and G6 after K3 pressed.

**Unresolved Cases:**  
- **K2 (Blue):** Effects for *both cards in the left half* (positions 1–3) or *split* (if not tested here) are untested.  
- **K3 (Green):** Effects for *split* (one in 1–3, one in 4–6) or *both in left half* are untested.  
- **K1 (Red):** Effects for *both in left half* or *both in right half* are untested.  

**Applicability:**  
Use the above rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the two cards of the inspected color before each key press.  

**Cited Trajectory:** H01 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When both red cards are in the left half (positions 1–3), **swap** them.  
  - *Evidence:* Trajectory H02 Step 1: Initial reds at positions 1 and 3 → swapped to positions 1 and 3 after K1.  

- **K2 (Blue):**  
  - **BOTH_RIGHT (both blue cards in positions 4–6):** Move the **leftmost** blue in the right half to the **front**.  
    - *Evidence:* Trajectory H02 Step 3: Blues at positions 4 and 5 → B79 (position 4) moved to front.  
  - **SPLIT (one blue in left half, one in right):** Move the **right** blue to the **front**.  
    - *Evidence:* Trajectory H02 Step 4: B12 (position 5) moved to front after K2.  

- **K3 (Green):** When split (one green in left half, one in right), **move the right green to the end**.  
  - *Evidence:* Trajectory H02 Step 2: G61 (position 5) moved to end after K3.  

**Unresolved Cases:**  
- No evidence for K1 when reds are split or both in the right half.  
- No evidence for K2 when blues are both in the left half or split (other than the tested SPLIT case).  
- No evidence for K3 when greens are both in the left/right halves.  

**Applicability:**  
Use the above rules for the tested conditions. For untested scenarios, assume alternative behavior unless further evidence is available.  

**Trajectory Reference:** H02 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q01

**Key Rules Identified:**

1. **K3 (G) - BOTH_LEFT**  
   - *Observation:* When both G cards are in positions 1–3, move the **leftmost G** to the end.  
   - *Evidence:* Trajectory H03, step 1: G16 (pos1) and G62 (pos2) → G62 stays in pos1, G16 moves to pos6.  
   - *Unresolved:* No other examples of K3's BOTH_LEFT case.

2. **K2 (B) - SPLIT**  
   - *Observation:* When B cards are split (one in 1–3, one in 4–6), **swap their positions**.  
   - *Evidence:* Trajectory H03, step 2: B59 (pos3) and B33 (pos5) → swapped to pos5 and pos3.  
   - *Unresolved:* Only one example; no confirmation of other SPLIT behaviors.

3. **K2 (B) - BOTH_RIGHT**  
   - *Observation:* When both B cards are in positions 4–6, move the **leftmost B in the right half** to the front.  
   - *Evidence:* Trajectory H03, step 4: B33 (pos4) and B59 (pos5) → B33 moves to pos1.  
   - *Unresolved:* Only one example; no confirmation of other BOTH_RIGHT behaviors.

4. **K1 (R) - SPLIT**  
   - *Observation:* When R cards are split (one in 1–3, one in 4–6), move the **right R to front** and the **left R to pos3**.  
   - *Evidence:* Trajectory H03, step 3: R9 (pos2) and R35 (pos4) → R35 to pos1, R9 to pos3.  
   - *Unresolved:* Only one example; cannot confirm this as an always rule.

**Unconfirmed Cases:**  
- K1's SPLIT rule is based on a single step.  
- No evidence for K1's BOTH_LEFT or BOTH_RIGHT cases.  
- No evidence for K3's SPLIT or BOTH_RIGHT cases.  

**Action Plan:**  
Apply the above rules for K3, K2, and K1 when their respective color pairs are in the observed branches. For untested cases (e.g., K1's SPLIT), proceed with caution and consider alternative explanations.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards (e.g., step 2: R70 ↔ R86).
  - **SPLIT**: Move the red card in the right half to the front (e.g., step 4: R70 moved to front; step 5: R86 moved to front).
- **K2 (Blue):**
  - **BOTH_RIGHT**: Move the first blue card in the right half to the front (e.g., step 3: B97 moved to front).
  - **SPLIT**: Swap the split blue cards (e.g., step 7: B97 ↔ B30).
- **K3 (Green):**
  - **BOTH_LEFT**: Move the first green card in the left half to the end (e.g., step 1: G93 moved to end).
  - **SPLIT**: Move the green card in the right half to position 4 (e.g., step 8: G93 moved to position 4).

**Unresolved Cases:**
- K1 with both red cards in the right half (untested).
- K2 with both blue cards in the left half (untested).
- K3 with both green cards in the right half (untested).

**Trajectory Evidence:**
- **H04** confirms rules for K1 (BOTH_LEFT, SPLIT), K2 (BOTH_RIGHT, SPLIT), and K3 (BOTH_LEFT, SPLIT). No contradictions observed.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are in the right half (`BOTH_RIGHT`), move the leftmost R (position 4) to the end.  
  *(Observed in step 2 of trajectory H05: R29 moved from position 4 to 6.)*

- **K2 (B):**  
  - If B cards are split (`SPLIT`), swap them.  
    *(Observed in step 1 of H05: B23 and B74 swapped between positions 3 and 5.)*  
  - If both B cards are in the left half (`BOTH_LEFT`), move the rightmost B (position 3) to the end.  
    *(Observed in step 4 of H05: B23 moved from position 3 to 6.)*

- **K3 (G):** When both G cards are in the left half (`BOTH_LEFT`), move the leftmost G (position 1) to the end.  
  *(Observed in step 3 of H05: G47 moved from position 1 to 6.)*

**Unresolved Cases:**  
- Effects of **K1** when R cards are split (`SPLIT`) or both in the left (`BOTH_LEFT`).  
- Effects of **K2** when B cards are both in the right half (`BOTH_RIGHT`).  
- Effects of **K3** when G cards are split (`SPLIT`).  

**Trajectory Evidence:**  
- **H05** confirms the rules for `K1`, `K2`, and `K3` in tested branches.  
- No conflicts observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q01

**Supported Rules:**
1. **K1 (Red):**
   - **SPLIT** (one red card in each half): Move the rightmost red card to the front of the entire queue.  
     *Example:* Trajectory H06, Step 2: Red cards at positions 1 (R13) and 6 (R96) → R96 moved to position 1.
   - **BOTH_LEFT** (both red cards in positions 1–3): Swap the two red cards.  
     *Example:* Trajectory H06, Step 3: Red cards at positions 1 (R96) and 2 (R13) → swapped to positions 1 (R13) and 2 (R96).

2. **K2 (Blue):**
   - **SPLIT** (one blue card in each half): Swap the two blue cards.  
     *Example:* Trajectory H06, Step 1: Blue cards at positions 2 (B1) and 4 (B40) → swapped to positions 2 (B40) and 4 (B1).

**Unresolved Case:**
- **K3 (Green):**  
  In Trajectory H06, Step 4, the SPLIT branch (green cards at positions 3 (G34) and 5 (G89)) resulted in G89 moving to position 4 and G34 to position 6. This could imply a rule to move the rightmost green card to the front of the second half and the other to the end, but this is not confirmed by other steps and requires further testing.

**Observations:**
- The trajectory confirms the rules for K1 and K2 under their respective branches.  
- K3's SPLIT behavior is untested in other contexts and may involve a move action not fully captured by the given step.  

**Action Applicability:**
- Use the above rules for K1 and K2.  
- For K3, if SPLIT is encountered, attempt the observed movement (move rightmost green to front of second half and the other to the end), but note it is unverified.  

**Trajectory Evidence:**
- Trajectory H06 confirms K1 (SPLIT → move rightmost to front, BOTH_LEFT → swap) and K2 (SPLIT → swap).  
- K3's SPLIT rule is untested but inferred from H06's final step.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q01

**Key Rules Identified:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards.  
    *Evidence*: Step 5 (before: R13 at 1, R96 at 2 → after: R96 at 1, R13 at 2).  
  - **SPLIT**: Move the right red card to the front, shifting the left red card to the next position.  
    *Evidence*: Step 3 (before: R13 at 1, R96 at 4 → after: R96 at 1, R13 at 2).  

- **K2 (Blue):**
  - **BOTH_LEFT**: Move the right blue card to the end.  
    *Evidence*: Step 1 (before: B1 at 2, B40 at 3 → after: B40 moved to position 6).  

- **K3 (Green):**
  - **SPLIT**: Move the right green card to the end.  
    *Evidence*: Step 2 (before: G34 at 3, G89 at 4 → after: G89 moved to position 6).  
  - **BOTH_RIGHT**: Swap the two green cards.  
    *Evidence*: Steps 4 and 6 (before: G34 at 4, G89 at 6 → after: G89 at 4, G34 at 6).  

**Unresolved Cases:**  
- No evidence for K1 when both red cards are in **BOTH_RIGHT**.  
- No evidence for K2 when blue cards are in **SPLIT** or **BOTH_RIGHT**.  
- No evidence for K3 when green cards are in **BOTH_LEFT**.  

**Applicability:**  
Apply the above rules based on the positions of the inspected color's cards in the queue. Unobserved branches remain untested and may require further data.  

**Trajectory Reference:**  
- *H07* confirms all observed rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *When both red cards are split (one in positions 1–3, one in 4–6):*  
    Move the red card in the **second half** (positions 4–6) to the **front** (position 1).  
    *(Observed in steps H08-1 and H08-3.)*

- **K2 (Blue):**  
  - *When both blue cards are split (one in positions 1–3, one in 4–6):*  
    Swap the blue cards in **positions 3 and 4**.  
    *(Observed in step H08-4.)*

- **K3 (Green):**  
  - *When both green cards are in the **right half** (positions 4–6):*  
    Swap the green cards in **positions 5 and 6**.  
    *(Observed in step H08-2.)*

**Applicability:**  
- These rules apply to the specific branches observed in trajectory H08.  
- **Unresolved cases:**  
  - K1 behavior for *BOTH_LEFT* or *BOTH_RIGHT* (no evidence).  
  - K2 behavior for *BOTH_LEFT* or *BOTH_RIGHT* (no evidence).  
  - K3 behavior for *SPLIT* or *BOTH_LEFT* (no evidence).  

**Trajectory Evidence:**  
- H08-1: K1 (split) → move right red (R82) to front.  
- H08-2: K3 (BOTH_RIGHT) → swap green cards (G54/G84).  
- H08-3: K1 (split) → move right red (R45) to front.  
- H08-4: K2 (split) → swap blue cards (B4/B58).  

**Note:** A single example does not confirm universal rules; these are provisional based on observed outcomes.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**

- **K1**:
  - **BOTH_RIGHT**: Swap the two R cards.
  - **SPLIT**: Swap the two R cards.
  
- **K2**:
  - **SPLIT**: Swap the two B cards.
  
- **K3**:
  - **SPLIT**: Move the right G card to the end.
  - **BOTH_LEFT**: Move the first G card to the end and the last card to the front.

**Evidence**:
- **K1**:
  - *BOTH_RIGHT*: Steps 2 and 3 of H09 show R cards swapped when both were in the right half.
  - *SPLIT*: Step 7 of H09 swaps R cards when one was in the left and one in the right.
- **K2**:
  - *SPLIT*: Steps 4 and 5 of H09 swap B cards when one was in the left and one in the right.
- **K3**:
  - *SPLIT*: Step 1 of H09 moves the right G card (G13) to the end.
  - *BOTH_LEFT*: Step 6 of H09 moves the first G (G14) to the end and the last card (B68) to the front.

**Unresolved**:
- **K3**'s *BOTH_LEFT* rule is based on a single observation (step 6 of H09). Additional examples are needed to confirm this behavior consistently.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_LEFT:** Swap the two red cards (positions 1–3).  
    *Evidence:* Step 5 (trajectory H10) swaps R49 and R20 when both are in positions 2–3.
  - **SPLIT:** Move the right red card to the front (position 1), and the left red card to position 2.  
    *Evidence:* Step 2 (trajectory H10) moves R49 (position 4) to front and R20 (position 1) to position 2.

- **K2 (Blue):**
  - **SPLIT:** Swap the two blue cards (one in positions 1–3, one in 4–6).  
    *Evidence:* Step 1 (trajectory H10) swaps B75 (position 3) and B32 (position 6).
  - **BOTH_RIGHT:** Move the leftmost blue card (positions 4–6) to the front (position 1).  
    *Evidence:* Step 3 (trajectory H10) moves B32 (position 4) to front.

- **K3 (Green):**
  - **BOTH_RIGHT:** Swap the two green cards (positions 4–6).  
    *Evidence:* Steps 4 and 6 (trajectory H10) swap G23 and G75 when both are in positions 4–5.

**Unresolved Cases:**
- **K3 (Green):** No evidence for **SPLIT** (one green in 1–3, one in 4–6).  
- **K1 (Red):** No evidence for **BOTH_RIGHT** (both red cards in positions 4–6).  
- **K2 (Blue):** No evidence for **BOTH_LEFT** (both blue cards in positions 1–3).

**Applicability:**
- Use the above rules for observed branches. For untested branches, avoid assumptions.  
**Trajectory:** H10 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q01

**Key Rules Identified:**

1. **K1 (R - Red):**
   - **BOTH_LEFT:** Swap the two R cards.  
     *Evidence:* Steps 3 and 5 (both R cards in positions 1–3; swapped positions after K1 press).  
   - **SPLIT:** Move the right R card to the front (position 1).  
     *Evidence:* Step 2 (R47 moved from position 5 to 1, R43 shifted to position 3).  
   - **BOTH_RIGHT:** Untested.  

2. **K2 (B - Blue):**
   - **SPLIT:** Swap the two B cards.  
     *Evidence:* Step 1 (B90 and B3 swapped between positions 3 and 6).  
   - **BOTH_LEFT/BOTH_RIGHT:** Untested.  

3. **K3 (G - Green):**
   - **SPLIT:** Move the right G card to the end (position 6).  
     *Evidence:* Step 4 (G65 moved from position 5 to 6).  
   - **BOTH_LEFT/BOTH_RIGHT:** Untested.  

**Unresolved Cases:**  
- No observations for K1 in **BOTH_RIGHT** or K2/K3 in **BOTH_LEFT/BOTH_RIGHT**.  
- The trajectory did not reach the goal, but individual steps align with the above rules.  

**Application:**  
Use the above rules for key presses, but avoid assuming behavior for untested cases (e.g., K1 with both R cards in positions 4–6).  

**Trajectory Reference:**  
- *H11* (Steps 1–5).
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When the two red cards are split (one in left half, one in right half), move the **right-side red card** to the **left end** of the queue.  
  - *Evidence:* Trajectory H12, Step 2: Red cards were at positions 3 (R66) and 6 (R28). Pressing K1 moved R28 (right-side) to position 1.

- **K2 (Blue):**  
  - **BOTH_LEFT:** When both blue cards are in the left half, move the **right-side blue card** to the **end** of the queue.  
    - *Evidence:* Trajectory H12, Step 3: Blue cards were at positions 2 (B65) and 3 (B89). Pressing K2 moved B89 (right-side) to position 6.  
  - **SPLIT:** When blue cards are split (one in left, one in right), **swap** the two blue cards.  
    - *Evidence:* Trajectory H12, Step 4: Blue cards were at positions 2 (B65) and 6 (B89). Pressing K2 swapped their positions.

- **K3 (Green):** When both green cards are in the right half, **swap** them.  
  - *Evidence:* Trajectory H12, Step 1: Green cards were at positions 4 (G37) and 5 (G8). Pressing K3 swapped their positions.

**Applicability:**  
- These rules apply when the inspected color’s cards are in the specified branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- The same key and branch always follow the same rule (e.g., K2’s SPLIT behavior is consistent across steps).

**Unresolved Cases:**  
- No evidence for K1’s behavior when red cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3’s behavior when greens are SPLIT.  
- No evidence for K2’s behavior when blues are BOTH_RIGHT.

**Trajectory Cited:** H12 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *BOTH_RIGHT*: Move the first red card (leftmost in the right half) to the end.  
    *(Observed in Step 2: R41 moved from position 4 to 6.)*

- **K2 (Blue):**  
  - *BOTH_LEFT*: Move the second blue card (rightmost in the left half) to the end.  
    *(Observed in Step 3: B16 moved from position 3 to 6.)*  
  - *SPLIT*: Swap the two blue cards.  
    *(Observed in Step 4: B56 and B16 swapped positions.)*

- **K3 (Green):**  
  - *BOTH_LEFT*: Move the first green card (leftmost in the left half) to the end.  
    *(Observed in Step 1: G9 moved from position 1 to 6.)*  
  - *SPLIT*: Move the green card in the right half to the end.  
    *(Observed in Step 5: G9 moved from position 4 to 6.)*

**Unresolved Cases:**  
- K2 when both blue cards are in the right half (*BOTH_RIGHT*).  
- K3 when both green cards are in the right half (*BOTH_RIGHT*).  

**Applicability:**  
Use the above rules for the tested branches. Unresolved cases may require further testing.  

**Evidence:**  
- Trajectory H13 Steps 1–5 confirm the rules for observed branches.  
- The terminal reward (0) indicates the goal was not reached, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q01

**Supported Rules:**

1. **K1 (Red)**  
   - **When SPLIT**: Move the red card in the second half to the front, and the red card in the first half to the end of the first half.  
   - *Evidence*: Trajectory H14 steps 3 and 5. In step 3, R92 (position 4) moved to front, and R91 (position 3) moved to position 4. In step 5, R91 (position 4) moved to front, and R92 (position 1) moved to position 2.  

2. **K2 (Blue)**  
   - **When SPLIT**: Swap the two blue cards.  
   - *Evidence*: Trajectory H14 steps 2 and 4. In both cases, blue cards (B38 and B67) swapped positions when split.  

3. **K3 (Green)**  
   - **When SPLIT**: Swap the second green card (in the second half) with the card immediately following it.  
   - *Evidence*: Trajectory H14 step 1. G43 (position 4) swapped with R92 (position 5).  

**Unresolved Cases:**  
- K3's rule (swap second green card with next card) is based on a single observation and untested in other scenarios.  
- No evidence for K1/K2 rules when cards are in **BOTH_LEFT** or **BOTH_RIGHT** branches.  

**Applicability:**  
- Apply the above rules when the inspected color’s cards are **SPLIT** (one in first half, one in second).  
- Actions for **BOTH_LEFT** or **BOTH_RIGHT** remain untested and require further observation.  

**Trajectory Cited**: H14 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6):  
    *Rotate positions 4–6* (move position 4 → 6, 5 → 4, 6 → 5).  
    *Observed in H15 step 1* (before: R45 at 4, R82 at 6 → after: R82 at 5, R45 at 6).

- **K2 (Blue):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3):  
    *Move the right blue card (position 2) to the end of the queue*.  
    *Observed in H15 step 3* (before: B4 at 1, B58 at 2 → after: B58 at 6).  
  - **SPLIT** (one blue in left, one in right):  
    *Swap the two blue cards*.  
    *Observed in H15 step 4* (before: B4 at 1, B58 at 6 → after: B58 at 1, B4 at 6).

- **K3 (Green):**  
  - **SPLIT** (one green in left, one in right):  
    *Move the right green card to the end of the queue*.  
    *Observed in H15 steps 2 and 5* (e.g., G84 at 4 → 6).

**Unresolved Cases:**  
- K1's behavior for **BOTH_LEFT** or **SPLIT** (no evidence in H15).  
- K2's behavior for **BOTH_RIGHT** (no evidence in H15).  
- K3's behavior for **BOTH_LEFT** or **BOTH_RIGHT** (no evidence in H15).

**Note:** Rules are derived from H15 steps where the key and branch match. Unobserved branches remain untested.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**
  - **SPLIT**: Move the rightmost R to the front; shift the left R one position right (e.g., positions 3 and 4 → move R92 to front, R91 to position 4).
  - **BOTH_LEFT**: Swap the two R cards (e.g., positions 1 and 2 → swap R91 and R92).
- **K2 (B):**
  - **SPLIT**: Swap the two B cards (e.g., positions 2 and 5 → swap B38 and B67).
- **K3 (G):**
  - **BOTH_LEFT**: Move the leftmost G to the end (e.g., positions 1 and 3 → move G67 to position 6).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT) matches the observed configuration of the inspected color’s cards in the queue.
- **K1** and **K2** rules are confirmed via trajectory H16. **K3**’s **BOTH_LEFT** rule is confirmed; other branches (e.g., SPLIT, BOTH_RIGHT) are untested.

**Unresolved Cases:**
- **K1** when both R cards are in the second half (BOTH_RIGHT).
- **K2** when both B cards are in the same half (BOTH_LEFT or BOTH_RIGHT).
- **K3** when the two G cards are split (SPLIT) or in the second half (BOTH_RIGHT).

**Evidence:**
- Trajectory H16 confirms the above rules through transitions like:
  - K3 (BOTH_LEFT): `["G67","B38","G43",...]` → `["B38","G43","R91",...]` (G67 moved to end).
  - K1 (SPLIT): `["B38","G43","R91","R92",...]` → `["R92","B38","G43","R91",...]` (R92 moved to front, R91 shifted right).
  - K2 (SPLIT): `["R92","B67","G43","R91","B38",...]` → `["R92","B38","G43","R91","B67",...]` (B67 and B38 swapped).

**Note:** Unconfirmed branches remain speculative. Use observed rules cautiously and test untested cases in future attempts.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are split (one in left half, one in right half), move the **right R card** to the **front** (left end).  
  - *Observed in H17, Step 1:* R44 (pos 1) and R61 (pos 4) → R61 moved to front, R44 shifted to pos 2.  

- **K2 (B):**  
  - If both B cards are in the **right half** (BOTH_RIGHT), move the **first B in the right half** to the **front**.  
    - *Observed in H17, Step 2:* B79 (pos 4) moved to front, B12 (pos 6) remained.  
  - If B cards are **split**, **swap** the two B cards.  
    - *Observed in H17, Step 3:* B79 (pos 1) and B12 (pos 6) swapped to [B12, ..., B79].  

- **K3 (G):** When both G cards are in the **right half** (BOTH_RIGHT), **swap** them.  
  - *Observed in H17, Step 4:* G72 (pos 4) and G61 (pos 5) swapped to [G61, G72].  

**Applicability:**  
- These rules apply to the observed cases in trajectory H17.  
- **Unresolved cases:**  
  - K1's behavior when both R cards are in the **left half** (BOTH_LEFT) or **right half** (BOTH_RIGHT) is **untested**.  
  - K2's behavior when both B cards are in the **left half** (BOTH_LEFT) is **untested**.  
  - K3's behavior when G cards are split is **untested**.  

**Note:** A single trajectory cannot confirm or refute rules for unobserved branches. For example, K1's action when R cards are BOTH_LEFT or BOTH_RIGHT remains unknown.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R)**: When both R cards are in the **right half** (positions 4–6), **move the leftmost R card in the right half to the end**.  
  - *Evidence*: Step 2 (trajectory H18): R66 (pos 4) → end, R28 (pos 5) shifts left.  

- **K2 (B)**:  
  - When both B cards are in the **left half** (positions 1–3), **move the rightmost B card in the left half to the end**.  
    - *Evidence*: Step 3 (trajectory H18): B89 (pos 2) → end, others shift left.  
  - When B cards are **split** (one in left, one in right), **swap the two B cards**.  
    - *Evidence*: Step 4 (trajectory H18): B65 (pos 1) ↔ B89 (pos 6).  

- **K3 (G)**: When both G cards are **split** (one in left, one in right), **move the right G card to the end**.  
  - *Evidence*: Steps 1 and 5 (trajectory H18): G8 (pos 5/4) → end, others shift left.  

**Unresolved Cases:**  
- No evidence for K1 (R) in **BOTH_LEFT** or **SPLIT** scenarios.  
- No evidence for K3 (G) in **BOTH_LEFT** or **BOTH_RIGHT** scenarios.  

**Applicability:**  
Use the above rules for observed cases. Avoid assuming behavior for untested configurations (e.g., K1 with R cards split, K3 with G cards both in the left/right).  

**Trajectory Cited:** H18.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_RIGHT**: When both red cards are in positions 4–6, move the leftmost red (position 4) to the end (position 6), and the other red (position 6) shifts left to position 5. The card originally in position 5 moves to position 4. (Observed in H19 step 1).
  - **SPLIT**: When red cards are split (one in positions 1–3, one in 4–6), move the rightmost red to the front (position 1) and the leftmost red to position 4. (Observed in H19 step 5).

- **K3 (Green):**
  - **BOTH_LEFT**: When both green cards are in positions 1–3, move the first green (position 1) to the end (position 6) and the second green (position 2) to the front (position 1). (Observed in H19 step 2).
  - **SPLIT**: When green cards are split, swap the green card in the right half (positions 4–6) with the card in the same position that is not green. (Observed in H19 step 4).

- **K2 (Blue):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, move the rightmost blue (position 3) to the end (position 6). (Observed in H19 step 3).
  - **SPLIT**: When blue cards are split, swap the two blue cards. (Observed in H19 step 6).

**Applicability:**
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key. The trajectory H19 provides direct evidence for these actions.

**Unresolved Cases:**
- The rule for **K1 (Red)** in the **BOTH_RIGHT** case is inferred from a single step (H19 step 1). Further examples are needed to confirm consistency.
- No evidence exists for **K1 (Red)** in the **BOTH_LEFT** case or **K3 (Green)** in the **BOTH_RIGHT** case. These remain untested.

**Cited Trajectory:** H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_LEFT:** Swap the two R cards.  
    *(Observed in step 5: R43 and R47 in positions 1–3 → swapped to [R47, R43].)*  
  - **SPLIT:** Move the right R card to the front.  
    *(Observed in steps 3–4: R cards in positions 3–4 → R47 moved to front.)*  
  - **BOTH_RIGHT:** *Unresolved* (no evidence in this trajectory).  

- **K2 (B):**  
  - **BOTH_RIGHT:** Move the leftmost B in the right half to the front.  
    *(Observed in step 1: B90 (pos 4) moved to front.)*  
  - **SPLIT/BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

- **K3 (G):**  
  - **SPLIT:** Move the right G card to the end.  
    *(Observed in step 2: G65 (pos 4) moved to end.)*  
  - **BOTH_RIGHT:** Swap the two G cards.  
    *(Observed in step 6: G42 and G65 swapped when both in positions 4–6.)*  
  - **BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

**Unresolved Cases:**  
- K1’s action for **BOTH_RIGHT** (e.g., if both R cards are in positions 4–6).  
- K2’s actions for **SPLIT** or **BOTH_LEFT** (e.g., if B cards are split or both in 1–3).  
- K3’s action for **BOTH_LEFT** (e.g., if both G cards are in 1–3).  

**Trajectory Evidence:**  
- Trajectory H20 confirms rules for K1 (BOTH_LEFT/SPLIT), K2 (BOTH_RIGHT), and K3 (SPLIT/BOTH_RIGHT).  
- Failed episodes or other trajectories would be needed to resolve unresolved cases.  

**Applicability:**  
- Use the supported rules for the observed branches.  
- For unresolved cases, avoid assumptions and treat as unknown.
</trajectory_skill>