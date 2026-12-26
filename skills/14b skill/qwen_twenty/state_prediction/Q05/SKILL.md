<trajectory_skill id="H01">


```markdown
### Skill for Instance Q05

**Supported Rules:**

- **K1 (B):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (Trajectory H01 Step 4).
  - **SPLIT**: Move left B to position 6 and right B to position 4 (Trajectory H01 Step 5).

- **K2 (R):**
  - **BOTH_RIGHT**: Swap positions 2 ↔ 4 (Trajectory H01 Step 1).

- **K3 (G):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (Trajectory H01 Step 2).
  - **SPLIT**: Move right G to position 1 and left G to position 2 (Trajectory H01 Step 3).
  - **BOTH_LEFT**: Move the second G (position 2) to position 6 (Trajectory H01 Step 6).

**Applicability:**
- Rules apply when the key's inspected color has both cards in the specified branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

**Unresolved Cases:**
- No evidence for K1 when both B cards are in the left half (BOTH_LEFT).
- K3's SPLIT rule is based on one step; further testing needed to confirm consistency.
```
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Key Press Rearrangement Rules for Q05

**Supported Rules:**

- **K2 (R inspection):**  
  - **BOTH_LEFT (R cards in positions 1-3):** Swap the first two R cards with the fourth and sixth cards.  
    *Example:* Trajectory H02 Step 1: R10/R45 (positions 1-2) swapped with B8 (position 4) and B47 (position 6).  

- **K1 (B inspection):**  
  - **BOTH_RIGHT (B cards in positions 4-6):** Move the leftmost B (position 4) to the front (position 1).  
    *Example:* Trajectory H02 Step 3: B47 (position 4) moved to position 1.  
  - **BOTH_LEFT (B cards in positions 1-3):** Swap the R cards in positions 3 and 4.  
    *Example:* Trajectory H02 Step 5: R10/R45 (positions 4-5) swapped to positions 3-4.  

- **K3 (G inspection):**  
  - **SPLIT (G cards in positions 1-3 and 4-6):** Move the left G to position 1 if it is in the left half (positions 1-3).  
    *Example:* Trajectory H02 Step 2: G37 (position 3) moved to position 1.  
    *Unresolved:* Step 4 shows G37 (position 2) moved to position 3 instead, suggesting potential variation or additional conditions not captured by the observed trajectory.

**Unresolved Cases:**  
- K3's SPLIT rule may not be fully consistent (e.g., Step 4 vs. Step 2). Further data is needed to confirm if the rule depends on the exact positions of the G cards or other factors.  

**Applicability:**  
- Rules are supported by the trajectory H02.  
- K3's SPLIT rule remains ambiguous due to conflicting outcomes.  

**Cited Trajectory:** H02 (Steps 1, 3, 5 for K1/K2; Steps 2, 4 for K3).
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance Q05**  
- **K1 (B) - SPLIT**: When both B cards are split (one in positions 1–3, one in 4–6), pressing K1 rotates the entire queue **left by one position**.  
  - *Evidence*: Trajectory H03 steps 2–4 show consistent left rotations after K1 presses when B cards are split.  
- **K2 (R) - SPLIT**: When both R cards are split, pressing K2 swaps the **second card of the first half (pos2)** with the **second card of the second half (pos5)**.  
  - *Evidence*: Trajectory H03 step 1 confirms this swap (G93 ↔ G88).  

**Unresolved Cases**:  
- **BOTH_LEFT/BOTH_RIGHT** for any key: No observations test these branches (e.g., both B cards in positions 1–3 or 4–6).  
- **K1/K2 with other branch types**: Only SPLIT cases are confirmed; rules for BOTH_LEFT/BOTH_RIGHT remain untested.  

**Applicability**:  
- Use K1 (B) SPLIT rule when B cards are split.  
- Use K2 (R) SPLIT rule when R cards are split.  
- Avoid assumptions about untested branches.  

**Trajectory**: H03 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q05

**Supported Rules:**
1. **K3 (G) - SPLIT (one G in left half, one in right):**
   - Pressing K3 when G cards are split moves the right G to the front (position 1) and the left G to position 4 (as in step 1 of H04). Subsequent presses cycle the Gs further leftward (step 2: G77 moves to position 2, G86 to 5; step 3: G86 moves to 1, G77 to 3). This suggests a leftward rotation of the Gs when split.

2. **K2 (R) - SPLIT (one R in left half, one in right):**
   - Pressing K2 swaps the two R cards (step 4 of H04: R79 and R16 swap positions).

3. **K1 (B) - BOTH_RIGHT (both B cards in right half):**
   - Pressing K1 moves the leftmost B (position 4) to the front (step 5 of H04: B26 moves to position 1).

4. **K1 (B) - SPLIT (one B in left, one in right):**
   - Pressing K1 moves the left B (position 1) to the end (position 6) and the right B (position 6) to position 5 (step 6 of H04).

**Unresolved Cases:**
- The exact pattern for K3 when Gs are split (e.g., whether it's a rotation or a specific positional shift) is not fully confirmed by the trajectory. Further steps would clarify if this is a consistent leftward rotation or a different rule.

**Evidence:**
- Trajectory H04 confirms K2 swaps R cards on split, K1 moves B cards based on their half, and K3's G-related actions follow a rotational pattern when split. No contradictions observed in the given steps.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q05

**Supported Rules:**

- **K1 (B) - SPLIT Case (B cards in positions 2 and 4):**  
  When both B cards are in positions 2 and 4, pressing **K1** moves the left B (position 2) to position 1 and the right B (position 4) to position 3. The rest of the queue adjusts accordingly.  
  *Evidence: Step 4 (H05: before: [G93, B36, R88, B32, R52, G88] → after: [B36, R88, B32, R52, G88, G93]).*

- **K1 (B) - SPLIT Case (B cards in positions 1 and 5):**  
  When B cards are in positions 1 and 5, pressing **K1** swaps the right B (position 5) with the card in position 3.  
  *Evidence: Step 5 (H05: before: [B36, R88, B32, R52, G88, G93] → after: [B36, R88, G88, R52, B32, G93]).*

- **K2 (R) - BOTH_LEFT Case (R cards in positions 1 and 3):**  
  When both R cards are in positions 1 and 3, pressing **K2** moves the first R (position 1) to position 2, the last card (position 6) to position 1, and shifts the rest of the queue.  
  *Evidence: Step 1 (H05: before: [R88, G93, R52, B32, G88, B36] → after: [B36, R88, G93, R52, B32, G88]).*

- **K3 (G) - SPLIT Case (G cards in positions 3 and 6):**  
  When G cards are split between positions 3 and 6, pressing **K3** moves the left G (position 3) to position 4 and swaps the card from position 5 to position 1.  
  *Evidence: Step 2 (H05: before: [B36, R88, G93, R52, B32, G88] → after: [B32, B36, R88, G93, R52, G88]).*

**Unresolved Cases:**
- **K3 (G) - SPLIT Case (G cards in positions 1 and 6):**  
  The observed action (Step 3) does not change the G card positions but swaps other cards. This may indicate a different rule or an exception, but insufficient data confirms it.

**Applicability:**  
These rules apply to the observed cases in trajectory H05. Unresolved cases (e.g., K3 with G in positions 1 and 6) require further testing.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q05

**Supported Rules:**

- **K2 (Red):**
  - **SPLIT** (one red card in 1-3, one in 4-6): Swap positions **2 ↔ 5** (Observed in step H06-1).
  - **BOTH_RIGHT** (both red cards in 4-6): Swap positions **2 ↔ 4** (Observed in step H06-2).
  - **BOTH_LEFT** (both red cards in 1-3): Swap positions **1 ↔ 6** (Observed in step H06-6).

- **K3 (Green):**
  - **BOTH_LEFT** (both green cards in 1-3): Rotate positions **2-6 left by 1** (Observed in step H06-4: [2,3,4,5,6] → [3,4,5,6,2]).
  - **BOTH_RIGHT** (both green cards in 4-6): Swap positions **1 ↔ 4** (Observed in step H06-6).

**Unresolved Cases:**
- **K1 (Blue)**: Only **SPLIT** cases were observed (steps H06-3 and H06-5). No evidence for **BOTH_LEFT** or **BOTH_RIGHT**.
- **K3 (Green)**: No **SPLIT** cases observed in the trajectory.

**Application:**
Use the above rules for K2 and K3 based on the color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT). For K1, only apply the SPLIT rule (rotate left by 1) when blue cards are split. Unresolved cases remain untested and require further observation.  

**Trajectory Evidence:**
- **H06-1,2,6** confirm K2 rules.
- **H06-4,6** confirm K3 rules.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q05

**Observed Rules and Applicability:**

1. **K1 (B) - Split Case (one blue in front half, one in back):**  
   - **Action:** Rotate the front half (positions 1-3) left by one, and the back half (positions 4-6) left by one.  
   - **Evidence:**  
     - Step 1: `[G80, G57, B40, R63, R74, B44]` → `[G57, B40, R63, R74, B44, G80]` (front half rotated: 1→2, 2→3, 3→4; back half rotated: 4→5, 5→6, 6→1).  
     - Step 3: `[B44, R63, R74, B40, G80, G57]` → `[R63, R74, B44, G80, G57, B40]` (front half rotated: 1→2, 2→3, 3→1; back half rotated: 4→5, 5→6, 6→4).  
     - Step 5: `[R63, R74, B44, G80, G57, B40]` → `[R74, B44, G80, G57, B40, R63]` (front half rotated: 1→2, 2→3, 3→4; back half rotated: 4→5, 5→6, 6→1).  

2. **K2 (R) - Split Case (one red in front half, one in back):**  
   - **Action:** Swap positions 2 and 5 (non-red cards in these positions).  
   - **Evidence:** Step 2: `[G57, B40, R63, R74, B44, G80]` → `[G57, B44, R63, R74, B40, G80]` (B40 at position 2 and B44 at position 5 swapped).  
   - **Note:** This is a single example; further data is needed to confirm if this is a consistent rule.  

3. **K3 (G) - BOTH_RIGHT (both greens in back half):**  
   - **Action:** No change to the queue.  
   - **Evidence:** Step 4: `[B40, R63, R74, B44, G80, G57]` → unchanged after pressing K3.  
   - **Note:** Only one observation; other branches (BOTH_LEFT, SPLIT) are untested for K3.  

**Unresolved Cases:**  
- K2's rule for non-split branches (e.g., BOTH_LEFT, BOTH_RIGHT).  
- K3's behavior when the two greens are split or both in the front.  

**Application:** Use K1's split rule to rotate halves when blues are split. For K2, test if swapping positions 2 and 5 applies to other split cases. For K3, avoid using it when greens are in the back (no effect) and test other branches if needed.  

**Trajectory ID:** H07.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q05

**Supported Rules:**

1. **K2 (Red):**  
   - **BOTH_LEFT (both red cards in positions 1–3):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 4: red cards at positions 1 and 3 → moved to 2 and 4.  
   - **BOTH_RIGHT (both red cards in positions 4–6):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 2: red cards at positions 4 and 5 → moved to 2 and 4.  
   - **SPLIT (one red in left, one in right):** Move the **left red** to position **5**, the **right red** to position **3**.  
     *Example:* Trajectory H08, step 1: red cards at positions 2 and 4 → moved to 5 and 3.  

2. **K1 (Blue):**  
   - **BOTH_LEFT (both blue cards in positions 1–3):** Move the **second blue card** (position 3) to position **5**.  
     *Example:* Trajectory H08, step 5: blue cards at positions 1 and 3 → second card (position 3) moved to 5.  
   - **BOTH_RIGHT (both blue cards in positions 4–6):** No change to blue cards (untested; no evidence of movement).  
     *Example:* Trajectory H08, step 8: blue cards at positions 5 and 6 → unchanged.  

3. **K3 (Green):**  
   - **SPLIT (one green in left, one in right):** Move the **left green** to position **3**, the **right green** to position **1**.  
     *Example:* Trajectory H08, step 6: green cards at positions 2 and 5 → moved to 3 and 1.  
   - **BOTH_LEFT/BOTH_RIGHT:** Insufficient evidence to determine a rule (untested).  

**Unresolved Cases:**  
- K3's behavior when both green cards are in the same half (BOTH_LEFT or BOTH_RIGHT) is untested.  
- K1's effect when both blue cards are in the right half (BOTH_RIGHT) is untested (no evidence of movement).  

**Observations from Trajectory H08:**  
- K2's rules are fully supported by steps 1, 2, and 4.  
- K1's partial rule (BOTH_LEFT) is supported by step 5; K3's SPLIT rule is supported by step 6.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the derived rules.  

**Apply these rules to future tasks in Q05.**
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Q05:**

- **BOTH_RIGHT Rule (K1/K3):** When pressing **K1** or **K3** and both inspected color cards are in positions 4–6 (BOTH_RIGHT), **swap positions 1 and 4**.  
  - Supported by:  
    - **H09.1:** K3 pressed with G86 (pos 4) and G77 (pos 5) → swapped G86 (pos 4) with B26 (pos 1).  
    - **H09.2:** K1 pressed with B26 (pos 4) and B22 (pos 6) → swapped B26 (pos 4) with G86 (pos 1).  

- **SPLIT Branch (K2):** When pressing **K2** with a SPLIT branch (e.g., red cards in positions 3 and 4), **swap the two green cards in positions 2 and 5** (observed in H09.3).  
  - **Unconfirmed:** This is a single example; further data is needed to generalize.  

- **Unresolved Cases:**  
  - **SPLIT branches for K1/K3** (e.g., H09.4) show inconsistent effects and require more evidence.  
  - **BOTH_LEFT** scenarios (no observed in this trajectory) are untested.  

**Note:** The BOTH_RIGHT rule applies to K1/K3, but SPLIT rules require additional observations to confirm.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q05

**Supported Rules:**

- **K1 (B):**
  - **BOTH_RIGHT**: Move the first B card (position 4) to the front. The rest of the queue shifts right (e.g., step 3: `["B58","G14","R18","R96","B70","G95"]` → `["B58","G14","R18","R96","B70","G95"]`).
  - **BOTH_LEFT**: No change (observed in step 5: `["B58","B70","G14","R96","R18","G95"]` remains unchanged).

- **K2 (R):**
  - **SPLIT**: Swap the two R cards between positions 2 and 5 (e.g., step 7: `["B58","R96","G14","B70","R18","G95"]` → `["B58","R18","G14","B70","R96","G95"]`).
  - **BOTH_RIGHT**: Move the first R card (position 4) to position 2, with the rest shifting (e.g., step 6: `["B58","B70","G14","R96","R18","G95"]` → `["B58","R96","G14","B70","R18","G95"]`).

- **K3 (G):**
  - **BOTH_LEFT**: Move the two G cards to the front in their original order and shift the third card from the left half to the end (e.g., step 1: `["G14","B70","G95","R18","R96","B58"]` → `["G14","G95","R18","R96","B58","B70"]`). Step 2's result (`["G14","R18","R96","B58","B70","G95"]`) may indicate a different rule or an untested variation.

**Unresolved Cases:**
- **K3 (G)**: The rule for **BOTH_LEFT** when G cards are already in the front (e.g., step 2) is unclear. The observed outcome may suggest a different permutation or an untested scenario.
- **K1 (B)**: **SPLIT** and **BOTH_LEFT** rules are untested in this trajectory.
- **K2 (R)**: **BOTH_LEFT** is untested.

**Citations:**
- Trajectory H10, steps 3–7 (observed transitions for K1, K2, K3).  
- Terminal reward 0 indicates the goal was not reached within the budget, but individual steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Q05 Card Rearrangement Rules

**Supported Rules:**

1. **K1 (B - Blue):**
   - **BOTH_RIGHT**: When both blue cards are in positions 4–6, move the leftmost blue card to position 1, shifting the rest of the queue right.  
     *(Observed in H11: B40 moved from position 4 to 1.)*

2. **K2 (R - Red):**
   - **BOTH_RIGHT**: Swap positions 2 and 4.  
     *(Observed in H11: R63 moved from position 4 to 2, G80 moved from 2 to 4.)*
   - **BOTH_LEFT**: Move the first red card (position 1) to position 2, and the last card (position 6) to position 1.  
     *(Observed in H11: R74 moved from 1 to 2, B44 moved from 6 to 1.)*

3. **K3 (G - Green):**
   - **SPLIT**: When green cards are split (one in 1–3, one in 4–6), move the card at position 5 to position 1 and shift green cards right.  
     *(Observed in H11: R74 moved from 5 to 1; G57 and G80 shifted to positions 4–5.)*

**Unresolved Cases:**  
- No evidence for K3 when green cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K1 when blue cards are split (SPLIT) or BOTH_LEFT.  
- K2 rules for SPLIT branch (if applicable) are untested.

**Applicability:**  
These rules apply to the observed transitions in H11. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q05

**Observed Rules:**
- **K1 (B):** When both B cards are in positions 1–3 (BOTH_LEFT), swap positions 3 and 5.  
  *(Observed in step 2 of H12: [B63, B49, G55, G72, R50, R85] → [B63, B49, R50, G72, G55, R85].)*

- **K2 (R):** When both R cards are in positions 4–6 (BOTH_RIGHT), swap positions 2 and 4.  
  *(Observed in step 1 of H12: [B63, G72, G55, B49, R50, R85] → [B63, B49, G55, G72, R50, R85].)*

- **K3 (G):**  
  - **BOTH_RIGHT (positions 4–6):** Swap positions 1 and 4.  
    *(Observed in step 3 of H12: [B63, B49, R50, G72, G55, R85] → [G72, B49, R50, B63, G55, R85].)*  
  - **SPLIT (one G in 1–3, one in 4–6):** Rotate positions 1–5 left by 1 (position 1 ← 5, 2 ← 1, 3 ← 2, 4 ← 3, 5 ← 4).  
    *(Observed in step 4 of H12: [G72, B49, R50, B63, G55, R85] → [G55, G72, B49, R50, B63, R85].)*  
  - **BOTH_LEFT (positions 1–3):** Rotate positions 2–6 left by 1 (position 2 ← 6, 3 ← 2, 4 ← 3, 5 ← 4, 6 ← 5).  
    *(Observed in step 5 of H12: [G55, G72, B49, R50, B63, R85] → [G55, B49, R50, B63, R85, G72].)*

**Unresolved Cases:**  
- No evidence for K1/SPLIT or K2/SPLIT branches.  
- No evidence for K3/BOTH_RIGHT when G cards are in positions 4–6 but not both in 4–6 (e.g., one in position 3 and one in 4).  

**Note:** These rules are provisional and derived from trajectory H12. Unobserved branches remain untested.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q05

**Observed Rules:**
1. **K3 (G) - SPLIT Branch:**  
   - When both G cards are split (one in positions 1–3, one in 4–6), the first card of the second half (position 4) is moved to the front. Example: Step 1 (H13) moved `R96` (position 5) to front, though this card is not G. This suggests a possible rule to prioritize the second-half card when split, but further data is needed to confirm.  

2. **K2 (R) - SPLIT Branch:**  
   - When both R cards are split (e.g., positions 1 and 4 in Step 2 of H13), the G cards swap positions. Example: `G14` (position 2) and `G95` (position 5) swapped. This may indicate a secondary color (G) is affected, but the mechanism is unclear.  

3. **K2 (R) - BOTH_RIGHT Branch:**  
   - When both R cards are in positions 4–6 (e.g., Step 6 of H13), the B cards (inspected by K1) swap positions. Example: `B70` (position 2) and `B58` (position 4) swapped. This suggests a cross-color dependency, but causality is unproven.  

**Unresolved Cases:**  
- **K3 (G) - BOTH_LEFT/SPLIT:** The effect on non-G cards (e.g., Step 5 of H13) is inconsistent.  
- **K1 (B) - SPLIT:** The action in Step 3 of H13 (swapped B cards with G cards) lacks a clear pattern.  

**Applicability:**  
- The observed rules apply to the specific cases in H13. However, these may not generalize without additional trajectories.  

**Evidence:**  
- Trajectory H13 confirms the above steps but does not rule out alternative explanations. For example, the K3 SPLIT rule might involve moving the second-half card regardless of color, or the K2 SPLIT rule might target the first non-R card.  

**Action:**  
Use the observed rules as a hypothesis, but verify with further trials. Prioritize testing K3 SPLIT and K2 BOTH_RIGHT cases to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for K1 and K2 in SPLIT Cases

**Supported Rules:**
1. **K1 (B) - SPLIT**: When both B cards are in split positions (one in left half, one in right half), perform a **left rotation by one**. The new queue becomes:  
   `[original[2], original[3], original[4], original[5], original[6], original[1]]`.  
   *Observed in steps H14-1, H14-3, H14-4.*

2. **K2 (R) - SPLIT**: When both R cards are in split positions, **swap the cards in positions 2 and 5**.  
   *Observed in steps H14-2, H14-5, H14-7.*

**Applicability:**
- These rules apply only when the inspected color’s cards are split (one in left half, one in right half).  
- **Unresolved cases**: Rules for K1/K2 in `BOTH_LEFT` or `BOTH_RIGHT` branches are not observed in this trajectory.

**Evidence:**
- Trajectory **H14** confirms the SPLIT rules for K1 and K2.  
- Failed attempts (e.g., H14-6, H14-7) show consistent application of these rules.  

**Unresolved Possibilities:**
- No evidence for `BOTH_LEFT`/`BOTH_RIGHT` cases for any key.  
- No data on K3 (G) behavior, as it was not used in the trajectory.  

**Action Plan:**  
Use the above rules for K1 and K2 in SPLIT scenarios. Avoid assumptions about unobserved branches.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q05

**Supported Rules:**
- **K1 (B) with BOTH_RIGHT**: When both B cards are in positions 4–6, the first card of the right half (position 4) is moved to the front, followed by the left half (positions 1–3), then the remaining right half (positions 5–6).  
  *Example:* Trajectory H15, Step 1: `["R27","R60","G8","G85","B90","B69"]` → `["G85","R27","R60","G8","B90","B69"]`.

- **K3 (G) with SPLIT**: When G cards are split (one in 1–3, one in 4–6), the right G card (position 5) is moved to the front.  
  *Example:* Trajectory H15, Step 3: `["B69","G85","R27","R60","G8","B90"]` → `["G8","B69","G85","R27","R60","B90"]`.

- **K3 (G) with BOTH_LEFT**: When both G cards are in positions 1–3, the right G card (position 3) is moved to position 2, and the former position 2 is moved to the end.  
  *Example:* Trajectory H15, Step 4: `["G8","B69","G85","R27","R60","B90"]` → `["G8","G85","R27","R60","B90","B69"]`.

**Unresolved Cases:**  
- K1 (B) with BOTH_LEFT or SPLIT.  
- K2 (R) with BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
- K3 (G) with BOTH_RIGHT.

**Observations:**  
- The confirmed rules align with the observed transitions in H15.  
- Failed attempts (e.g., H15’s incomplete goal) do not contradict these rules.  
- Alternative explanations (e.g., different rearrangement orders) remain possible for untested cases.  

**Applicability:**  
Use the supported rules when their conditions are met. Avoid assuming rules for untested branches.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q05

**Supported Rules:**
- **K1 (B) - BOTH_LEFT:** Swaps positions 3 and 5.  
  *(Observed in step 2 of H16: R90 [pos3] ↔ R99 [pos5].)*

- **K2 (R) - SPLIT:** Moves the right R card (pos5) to position 2.  
  *(Observed in step 4 of H16: R90 [pos5] → pos2.)*

- **K2 (R) - BOTH_LEFT:** Swaps positions 1 and 2 (G cards) and shifts R cards to positions 3 and 4.  
  *(Observed in step 5 of H16: G5 [pos1] ↔ G30 [pos2]; R90 [pos2] → pos3, R99 [pos3] → pos4.)*

- **K3 (G) - SPLIT:** Swaps positions 1 and 5, and positions 2 and 4.  
  *(Observed in step 1 of H16: B52 [pos1] ↔ B61 [pos5]; R90 [pos2] ↔ R99 [pos4].)*

- **K3 (G) - BOTH_RIGHT:** Swaps positions 1 and 4.  
  *(Observed in step 3 of H16: G5 [pos4] → pos1, B61 [pos1] → pos4.)*

- **K3 (G) - BOTH_LEFT:** Swaps positions 2 and 6.  
  *(Observed in step 6 of H16: G5 [pos2] → pos6, G30 [pos6] → pos2.)*

**Unresolved Cases:**  
- K1 (B) - SPLIT or BOTH_RIGHT (not tested).  
- K2 (R) - BOTH_RIGHT (not tested).  
- K3 (G) - SPLIT or BOTH_LEFT may have additional effects (e.g., step 1 involved B and R swaps, which are not directly tied to G).  

**Applicability:**  
Use the above rules for the tested conditions. Unobserved branches (e.g., K1 with SPLIT) require further validation. The trajectory H16 confirms these effects, but single examples do not guarantee universal rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q05

**Supported Rules:**
- **K1 (B) - BOTH_LEFT:** Swaps positions 3 ↔ 5.  
  *Evidence:* Trajectory H17, step 1: B cards at positions 1 and 3 → after K1, B71 (pos 3) and G29 (pos 5) swapped.

- **K2 (R) - BOTH_RIGHT:** Swaps positions 2 ↔ 4.  
  *Evidence:* Trajectory H17, step 2: R cards at positions 4 and 6 → after K2, R41 (pos 4) and G34 (pos 2) swapped.  
  *K2 - SPLIT:* Swaps positions 2 ↔ 5.  
  *Evidence:* Trajectory H17, step 4: R cards at positions 3 and 6 → after K2, B43 (pos 2) and G34 (pos 5) swapped.

- **K3 (G) - SPLIT:** Swaps positions 1 ↔ 5 and 3 ↔ 4.  
  *Evidence:* Trajectory H17, steps 3 and 6: G cards split across halves → after K3, positions 1/5 and 3/4 swapped.

**Unresolved Cases:**
- K1 with **BOTH_RIGHT** or **SPLIT** (not observed in H17).
- K2 with **BOTH_LEFT** (not observed in H17).
- K3 with **BOTH_LEFT** or **BOTH_RIGHT** (only SPLIT observed in H17).

**Applicability:**  
Use the above rules when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the inspected color's card positions. Unresolved cases require further observation.  

**Trajectory Cited:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q05

**Observed Rules for Key Presses:**

1. **K3 (G inspection):**
   - **BOTH_LEFT** (both G cards in positions 1–3): Swap positions **2 ↔ 6**.
   - **BOTH_RIGHT** (both G cards in positions 4–6): Swap positions **1 ↔ 4**.
   - **SPLIT** (one G in 1–3, one in 4–6): Swap positions **1 ↔ 5**.

2. **K1 (B inspection):**
   - In the only observed case (BOTH_RIGHT, B cards at positions 4–5), the **leftmost B** (position 4) moves to **position 1**, while the rest of the queue shifts accordingly. No other rules for K1 are confirmed due to limited data.

**Unresolved Cases:**
- K1’s behavior in **BOTH_LEFT** or **SPLIT** scenarios is untested. The single observed step (BOTH_RIGHT) suggests a partial rule but lacks generalization.

**Evidence from Trajectory H18:**
- K3’s rules are fully supported by transitions in steps 1, 2, and 4.
- K1’s action in step 3 (BOTH_RIGHT) confirms the movement of the leftmost B to position 1, but further testing is needed to validate other branches.

**Application:**
Use K3’s established rules to manipulate G cards. For K1, apply the observed rule (BOTH_RIGHT: move leftmost B to position 1) if applicable, but avoid assuming its behavior in untested scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Card Rearrangement Rules for Keys K1, K2, K3

**Observed Rules Based on Trajectory H19:**

1. **K1 (Blue)**  
   - **BOTH_LEFT** (both blue cards in positions 1–3):  
     Swap positions 3 and 5 (e.g., step 4: R15 ↔ G42).  
   - **SPLIT** (one blue in 1–3, one in 4–6):  
     Swap positions 2 and 4 (e.g., step 2: R12 ↔ R15, B57 ↔ B48).  

2. **K2 (Red)**  
   - **BOTH_RIGHT** (both red cards in positions 4–6):  
     Swap positions 2 and 4 (e.g., step 5: R12 ↔ B57).  
   - **SPLIT** (one red in 1–3, one in 4–6):  
     Swap the two red cards (e.g., step 6: R12 ↔ R15).  

3. **K3 (Green)**  
   - **BOTH_LEFT** (both green in 1–3):  
     Move the second green card to position 6 and shift others right (e.g., step 1: G42 → position 6).  
   - **BOTH_RIGHT** (both green in 4–6):  
     Swap positions 1 and 4 (e.g., step 3: R12 ↔ B48).  

**Unresolved Cases:**  
- K1/SPLIT and K3/BOTH_LEFT rules are based on single observations and may not generalize.  
- No evidence for K3/SPLIT or K2/BOTH_LEFT scenarios in this trajectory.  

**Applicability:**  
Use these rules to guide key presses when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed conditions. Verify with additional data for untested cases.  

**Trajectory Evidence:**  
- H19: Steps 1–6 confirm the above rules for K1, K2, and K3 in specific branches.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q05

**Supported Rules:**  
- **K1 (B):**  
  - **SPLIT (B cards in both halves):** Move the left B to position 6 and the right B to position 3.  
    *Evidence:* Step 2 (before: B6 in 1, B20 in 4 → after: B6 in 6, B20 in 3).  
  - **BOTH_RIGHT (B cards in positions 4–6):** Swap the B cards to positions 5 and 6.  
    *Evidence:* Step 5 (before: B20 in 4, B6 in 6 → after: B6 in 5, B20 in 6).  

- **K2 (R):**  
  - **SPLIT (R cards in positions 2–5):** Swap the R cards.  
    *Evidence:* Step 3 (before: R30 in 2, R54 in 5 → after: R54 in 2, R30 in 5).  
  - **SPLIT (R cards in positions 3–6):** Swap the G cards in positions 2 and 5.  
    *Evidence:* Step 1 (before: G84 in 2, G98 in 5 → after: G98 in 2, G84 in 5).  

- **K3 (G):**  
  - **SPLIT (G cards in positions 1–4):** Move the left G to position 2, the right G to position 5, and shift other cards accordingly.  
    *Evidence:* Step 4 (before: G98 in 1, G84 in 4 → after: G98 in 2, G84 in 5; R30 moved from 5 to 1).  

**Unresolved Cases:**  
- K1 with **BOTH_LEFT** (B cards in positions 1–3) or K2/K3 with **BOTH_LEFT** or **BOTH_RIGHT** not tested in this trajectory.  
- K2 with **BOTH_LEFT** or **BOTH_RIGHT** (e.g., R cards in positions 1–3 or 4–6) not observed.  
- K3 with **BOTH_LEFT** or **BOTH_RIGHT** not tested.  

**Applicability:**  
Use the above rules when the branch (SPLIT, BOTH_LEFT, BOTH_RIGHT) matches the observed card positions. Unresolved cases require further testing.  

**Trajectory ID:** H20.
</trajectory_skill>