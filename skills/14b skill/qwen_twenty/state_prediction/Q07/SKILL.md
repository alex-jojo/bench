<trajectory_skill id="H01">


### Provisional Skill for Instance Q07

**Supported Rules:**

1. **K2 (Red):**
   - **BOTH_LEFT:** If both red cards are in positions 1–3, pressing K2 swaps positions **1 ↔ 5** (e.g., step 6: `["B79", "R87", "R98", ...]` → `["B89", "R87", "R98", ...]`).
   - **BOTH_RIGHT:** If both red cards are in positions 4–6, pressing K2 swaps positions **5 ↔ 6** (e.g., step 3: `["G67", "B79", "G76", "B89", "R98", "R87"]` → `["G67", "G76", "B89", "R98", "R87", "B79"]`).

2. **K3 (Green):**
   - **SPLIT:** If one green card is in positions 1–3 and the other in 4–6, pressing K3 swaps positions **3 ↔ 6** (e.g., step 2: `["G67", "B79", "R87", ...]` → `["G67", "B79", "G76", ...]`).
   - **BOTH_RIGHT:** If both green cards are in positions 4–6, pressing K3 leaves the queue unchanged (e.g., steps 7 and 8).

**Unresolved Cases:**
- **K1 (Blue):** Evidence is inconsistent. When both blue cards are in the left (step 1), pressing K1 swaps positions 1 ↔ 4. When both are in the right (step 4), pressing K1 swaps positions 2 ↔ 4. However, in step 5 (same condition as step 4), pressing K1 had no effect, suggesting the rule may depend on additional factors or the data is insufficient to confirm a consistent pattern. Alternative explanations for K1's behavior remain possible.

**Citations:**
- K2 rules: Trajectory H01, steps 3 and 6.
- K3 rules: Trajectory H01, steps 2, 7, and 8.
- K1 ambiguity: Trajectory H01, steps 1, 4, and 5.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q07

**Supported Rules:**
- **K2 (R) in SPLIT case**: When both red cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps **positions 1 and 5**.  
  - *Evidence*: Trajectory H02, step 1: Initial queue `[G16, R1, G12, R73, B80, B91]` → After K2: `[B80, G16, R1, G12, R73, B91]`. Positions 1 (G16 → B80) and 5 (B80 → R73) swapped.

- **K3 (G) in SPLIT case**: When both green cards are split, pressing K3 swaps **positions 3 and 6**.  
  - *Evidence*: Trajectory H02, steps 2 and 6:  
    - Step 2: `[B80, G16, R1, G12, R73, B91]` → `[B80, G16, B91, G12, R73, R1]` (positions 3 and 6 swapped).  
    - Step 6: `[R73, G12, B80, B91, R1, G16]` → `[R73, G12, G16, B91, R1, B80]` (positions 3 and 6 swapped).

**Unresolved Cases:**
- **K1 (B) behavior**:  
  - *Both_LEFT*: Pressing K1 when both blue cards are in positions 1–3 (e.g., step 3 and 5 of H02) resulted in inconsistent rearrangements (e.g., step 3: `[B80, G16, B91, G12, R73, B91]` → `[G12, B80, G16, B91, R73, R1]`). No consistent rule is established for this case.  
  - *SPLIT/Both_RIGHT*: Not observed in this trajectory.  

**Applicability:**  
- Use the confirmed **K2 (swap 1–5)** and **K3 (swap 3–6)** rules in SPLIT cases.  
- Avoid assuming K1 rules unless further evidence is available.  

**Trajectory Cited**: H02 (steps 1, 2, 6).
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q07

**Supported Rules:**
- **K3 (G):**
  - **BOTH_LEFT** (both G cards in positions 1–3): Swaps the two G cards and moves the second to the end (observed in step 2 of H03).
  - **BOTH_RIGHT** (both G cards in positions 4–6): Shifts the two G cards left by one position, moving the card originally in position 4 to the end (observed in step 4 of H03).

- **K2 (R):**
  - **BOTH_LEFT** (both R cards in positions 1–3): Swaps the first card (position 1) with the fifth card (position 5) (observed in step 3 of H03).

**Unresolved Cases:**
- **K1 (B):** Only observed in a **SPLIT** state (one B card in positions 1–3, one in 4–6). The effect (swapping B cards and altering adjacent positions) is inferred but unverified for **BOTH_LEFT** or **BOTH_RIGHT**.
- **K2 (R):** No evidence for **BOTH_RIGHT** or **SPLIT** states.
- **K3 (G):** No evidence for **SPLIT** states.

**Notes:**
- Rules are based on single observations and may require further testing.
- The trajectory H03 failed to reach the goal, but intermediate steps confirm partial effects of the keys.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q07

**Observed Rules:**

1. **K1 (B - Blue):**  
   - **When split (one B card in left half, one in right):**  
     - Moves the **right B card** **left by one position** (e.g., from position 4 → 5 in step 2; position 6 → 5 in step 4).  
     - *Example:* In step 2, pressing K1 when B cards were at positions 1 (left) and 4 (right) moved B72 from position 4 to 5.  

2. **K2 (R - Red):**  
   - **When both R cards are in the right half (positions 4–6):**  
     - If they are **non-adjacent** (e.g., positions 4 and 6), pressing K2 moves them **left by one** (positions 4→3 and 6→5, as in step 1).  
     - If they are **adjacent** (e.g., positions 4 and 5), pressing K2 **swaps them** (step 6: R46 and R74 swapped from positions 4 and 5 to 5 and 4).  

3. **K3 (G - Green):**  
   - **When split (one G card in left, one in right):**  
     - Swaps the **right G card** with the **card in position 6** (e.g., step 3: G86 at position 5 swapped with R46 at position 6).  

**Unresolved Cases:**  
- **K1 (B):** No evidence for when both B cards are in the left or right halves.  
- **K2 (R):** Unclear if the "move left by one" rule applies to other non-adjacent pairs (e.g., positions 5 and 6).  
- **K3 (G):** No evidence for when both G cards are in the same half.  

**Application:**  
- Use the above rules to target splits and adjacent pairs for the respective keys.  
- Avoid assumptions about untested scenarios (e.g., K1 with both B cards in the same half).  

**Trajectory Evidence:**  
- **H04:** Steps 1–7 confirm the observed rules for K1 (split), K2 (split/adjacent), and K3 (split).  

**Note:** A single trajectory cannot confirm universal rules; further testing is needed for untested cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q07

**Supported Rules:**
- **K1 (B - Blue):**  
  When the two blue cards are **SPLIT** (one in positions 1–3, one in 4–6), the **right blue card moves left by one position**, and the **left blue card moves to the end** (position 6).  
  *Evidence:* Step 2 of trajectory H05. Before: B75 (pos 3), B87 (pos 4); After: B87 (pos 3), B75 (pos 6).

- **K2 (R - Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6): The **first non-red card (leftmost non-R)** moves to the end (position 6).  
    *Evidence:* Step 3 of H05. Before: R22 (pos 4), R81 (pos 5); After: G72 (pos 6).  
  - **SPLIT** (one red in 1–3, one in 4–6): The **leftmost non-red card (B75)** moves to the front (position 1).  
    *Evidence:* Step 4 of H05. Before: R22 (pos 3), R81 (pos 4); After: B75 (pos 1).

- **K3 (G - Green):**  
  When the two green cards are **BOTH_LEFT** (positions 1–3), they are **moved to the front** (positions 1–2), and the rest of the queue shifts right.  
  *Evidence:* Step 1 of H05. Before: G40 (pos 2), G72 (pos 3); After: G40 (pos 1), G72 (pos 2).

**Applicability:**  
- These rules apply to the observed cases in trajectory H05.  
- **Unresolved Cases:**  
  - No evidence for K1 (B) when both are in the same half (BOTH_LEFT or BOTH_RIGHT).  
  - No evidence for K3 (G) when split or both in the right.  
  - No evidence for K2 (R) when both are in the left.  

**Unruled Possibilities:**  
- Other configurations (e.g., K1 with both B cards in the right) remain untested.  
- The rule for K2 (R) when both are in the left is unknown.  

**Citations:**  
- Trajectory H05, steps 1–4.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (Blue):** When both blue cards are split (one in positions 1–3, one in 4–6), **move the second-half blue card to the first half**.  
   - *Observed in H06, step 2:* B57 (position 4) moved to position 3.  
   - *Unconfirmed cases:* No evidence of K1 behavior when cards are both in the same half or split in different configurations.

2. **K3 (Green):** When both green cards are split, **swap them between halves**.  
   - *Observed in H06, step 1:* G22 (position 3) and G77 (position 6) swapped to positions 6 and 3, respectively.  
   - *Unconfirmed cases:* No evidence of K3 behavior when cards are both in the same half.

3. **K2 (Red):** When both red cards are split, **behavior is inconsistent**.  
   - *Observed in H06, step 4:* R30 (position 5) moved to position 1, and R77 (position 3) moved to position 4 (a swap).  
   - *Contradiction in H06, step 3:* R77 (position 2) moved to position 3, but R30 (position 5) remained in the second half.  
   - *Unconfirmed cases:* No evidence of K2 behavior when cards are both in the same half or in different split configurations.

**Unresolved Cases:**  
- K2's behavior when red cards are split (e.g., positions 2 and 5 vs. 3 and 5) is ambiguous. The trajectory provides conflicting outcomes for the same key and split condition.  
- No evidence for K1 or K3 when cards are both in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Applicability:**  
- Use the confirmed rules for K1 and K3 in split scenarios.  
- Avoid assuming K2's behavior without further evidence.  

**Trajectory Reference:**  
- *H06, steps 1–4* show the above patterns.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q07

**Observed Rules:**
- **K1 (B):** When the two blue cards are in **SPLIT** positions (one in positions 1-3, one in 4-6), the **right blue card** moves to the **left half**, and the card it displaces moves to the **end** of the queue.  
  - *Evidence:* Trajectory H07, Step 1: Blue cards at positions 1 and 4 → After K1, B13 (originally at 4) moves to position 3, and R62 (originally at 3) moves to position 6.

- **K2 (R):** When the two red cards are in **SPLIT** positions (one in positions 1-3, one in 4-6), the **first card** (position 1) swaps with the **fifth card** (position 5), and the **fourth card** (position 4) swaps with the **fifth card** (position 5).  
  - *Evidence:* Trajectory H07, Steps 2–4: Red cards at positions 2 and 6 → After K2, positions 1 and 5 swap, and positions 4 and 5 swap (e.g., G56 ↔ B65 and G52 ↔ B13 in Step 2).

**Unresolved Cases:**
- **K3 (G):** No observed actions in this trajectory. The effect of K3 is **untested**.
- **BOTH_LEFT/BOTH_RIGHT:** No instances of the inspected color (B, R, G) being in BOTH_LEFT (positions 1–3) or BOTH_RIGHT (positions 4–6) in this trajectory. These cases remain **untested**.

**Limitations:**
- The rules above are derived from a single trajectory and may not generalize. For example, K2’s effect on SPLIT red cards might involve additional swaps or dependencies not captured here.
- The terminal reward of 0 suggests the budget was exhausted without reaching the goal, but individual steps (e.g., K2’s swaps) were executed correctly.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q07

**Observed Rules:**

1. **K1 (B - Blue):**
   - **Both in Right Half (positions 4–6):** Pressing K1 moves one B to position 2 (left half) and leaves the other in the right half.  
     *Evidence:* Step 2 (before: B31/B42 in 4–5 → after: B31 in 2, B42 in 5).
   - **Split (one in left, one in right):** Pressing K1 moves the right B to position 4.  
     *Evidence:* Steps 3 and 6 (before: B in 2 and 5 → after: B in 2 and 4).

2. **K2 (R - Red):**
   - **Both in Right Half (positions 4–6):** Pressing K2 shifts both Rs left by one position.  
     *Evidence:* Step 4 (before: R19/R16 in 5–6 → after: R19/R16 in 4–5).

3. **K3 (G - Green):**
   - **Both in Left Half (positions 1–3):** Pressing K3 moves the second G to the end (position 6).  
     *Evidence:* Step 5 (before: G34/G82 in 1–2 → after: G34 in 6, G82 in 1).

**Unresolved Cases:**
- **K1 (B):** No evidence for when both Bs are in the left half (positions 1–3).
- **K3 (G):** No evidence for when Gs are split (one in left, one in right) or when both are in the right half.

**Applicability:**
- Apply the observed rules for K1, K2, and K3 based on the color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) at press time. Unresolved cases should be avoided or tested separately.

**Trajectory Evidence:**
- Trajectory H08 confirms the above rules for K1, K2, and K3 in specific states. Other possibilities remain untested.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q07

**Supported Rules:**
- **K1 (B) with SPLIT**: Swaps positions 4 and 6 (observed in step 2 of H09).  
- **K1 (B) with BOTH_RIGHT**: Swaps positions 2 and 3 (observed in step 4 of H09).  
- **K3 (G) with SPLIT**: Swaps positions 3 and 6 (observed in step 1 of H09).  
- **K2 (R) with SPLIT (positions 1 and 5)**: Moves R cards to positions 1 and 2 (observed in step 3 of H09).  
- **K2 (R) with SPLIT (positions 1 and 4)**: Moves R16 to position 2 and R19 to position 5 (observed in step 5 of H09).  

**Applicability:**  
These rules apply when the inspected color’s cards are in the specified case (SPLIT/BOTH_LEFT/BOTH_RIGHT). For example, pressing **K1** when both B cards are split (positions 3 and 5) triggers a swap between positions 4 and 6.  

**Unresolved Cases:**  
- **K2 (R) with SPLIT** (e.g., positions 1 and 4) may involve a different pattern than the observed step 5 (e.g., swapping with positions 2 and 5).  
- **K2 (R) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  
- **K3 (G) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  

**Evidence from H09:**  
- Step 1: K3 (G) SPLIT → positions 3 and 6 swapped.  
- Step 2: K1 (B) SPLIT → positions 4 and 6 swapped.  
- Step 3: K2 (R) SPLIT (positions 1 and 5) → R cards moved to front.  
- Step 4: K1 (B) BOTH_RIGHT → positions 2 and 3 swapped.  
- Step 5: K2 (R) SPLIT (positions 1 and 4) → R16 moved to position 2, R19 to 5.  

**Note:** These rules are provisional and derived from a single trajectory. Alternative explanations (e.g., position-specific swaps) remain possible for untested cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance Q07

**Supported Rules:**
- **K1 (B):** When both blue cards are in the left half (positions 1–3), pressing K1 swaps the first card of the left half with the first card of the right half.  
  - *Evidence:* Trajectory H10, steps 2 and 3.  
    - Step 2: Before `[B72, B43, G86, ...]`, after `[R46, B72, B43, ...]` (swapped `B72` (pos 1) with `R46` (pos 4)).  
    - Step 3: Before `[R46, B72, B43, ...]`, after `[G86, R46, B72, ...]` (swapped `R46` (pos 1) with `G86` (pos 4)).  

**Unresolved Cases:**
- **K2 (R):** When red cards are split (one in left, one in right), the effect is inconsistent.  
  - *Evidence:* Step 1 (split → queue changed), Step 5 (split → queue unchanged).  
  - *Untested Possibility:* The rule might depend on the specific positions of the split cards (e.g., proximity to halves).  

- **K3 (G):** No consistent pattern observed for green cards.  
  - *Evidence:* Step 4 (split → swapped positions 3 and 6).  

**Applicability:**  
- Use K1 only when both blue cards are in the left half.  
- Avoid assuming rules for K2 or K3 in split cases without further evidence.  

**Unresolved:**  
- Whether K2’s effect in split cases depends on additional factors (e.g., card positions).  
- Whether K3’s action in split cases generalizes beyond the observed swap.  

---  
This skill is based on observations from trajectory H10. Unconfirmed behaviors (e.g., K2/K3 in split cases) remain speculative.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q07

**Key Rules Observed:**
- **K1 (B):** When both blue cards are in the *right half* (positions 4–6), pressing K1 swaps **position 2 with position 4**.  
  - *Evidence:* In trajectory H11, initial queue `["R68","R35","G83","B36","G46","B99"]` had blue cards at positions 4 and 6 (BOTH_RIGHT). After K1, `["R68","B36","G83","R35","G46","B99"]` (positions 2 and 4 swapped).

- **K2 (R):** When red cards are *split* (one in left half, one in right half), pressing K2 moves the **right red card to position 1** and the **left red card to position 2**.  
  - *Evidence:* In H11, steps involving K2 with split reds (e.g., `["R68","B36","G83","R35","G46","B99"]` → `["G46","R68","B36","G83","R35","B99"]`) show this pattern. Repeated applications eventually aligned the goal state.

**Unresolved Cases:**
- **K2 (R):** Effects when reds are *both left* or *both right* are untested in this trajectory.  
- **K3 (G):** No actions involving K3 are recorded in H11, so its behavior remains unknown.

**Applicability:**  
Use K1 to swap positions 2 and 4 when both blue cards are in the right half. Use K2 to move split reds to positions 1 and 2. Avoid assumptions about K2’s behavior for other cases or K3 until further evidence is available.  

**Trajectory Cited:** H11 (reward 1).
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q07

**Observed Rules:**
- **K1 (B):** When both **B** cards are in the **left half** (positions 1–3), pressing **K1** swaps the **first three positions** with the **last three positions**, but **preserves the order within each half**.  
  - Example: In trajectory **H12**, initial queue: `[B65, R50, B13, R62, G52, G56]` → after K1: `[R62, B65, R50, B13, G52, G56]`.  
  - The left half `[B65, R50, B13]` becomes `[R62, B65, R50]` (from the original right half `[R62, G52, G56]`), and the right half becomes `[B13, G52, G56]` (from the original left half).

- **K3 (G):** When both **G** cards are in the **right half** (positions 4–6), pressing **K3** **rotates the right half left by one**.  
  - Example: In trajectory **H12**, before K3: `[R62, B65, R50, B13, G52, G56]` → after K3: `[R62, B65, R50, G52, G56, B13]`.  
  - The right half `[B13, G52, G56]` becomes `[G52, G56, B13]`.

- **K2 (R):** When **R** cards are **split** (one in left, one in right), pressing **K2** swaps the **leftmost R** to position **1** and the **rightmost R** to position **5** (or vice versa, depending on their initial positions).  
  - Example: In trajectory **H12**, after K3: `[R62, B65, R50, G52, G56, B13]` → after K2: `[G56, B65, R50, G52, R62, B13]`.  
  - The R cards at positions 1 (`R62`) and 3 (`R50`) are moved to positions 5 and 3, respectively. Subsequent K2 presses further adjust their positions toward the goal.

**Unresolved Cases:**
- **K1 (B):** Not tested when B cards are **split** or in the **right half**.  
- **K3 (G):** Not tested when G cards are **split** or in the **left half**.  
- **K2 (R):** The exact pattern of R card movement (e.g., positions 1↔5, 2↔6, 3↔4) is inferred from limited steps and requires further validation.

**Applicability:**  
Use the observed rules for the tested conditions. Avoid assumptions about untested scenarios (e.g., K1 with split B cards). Trajectory **H12** confirms the effectiveness of these steps for the given goal.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance Q07**  
- **K3 (G) - BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K3 rotates the right half left (e.g., `[A,B,C]` → `[B,C,A]`). Observed in **H13 Steps 1–2**, where G cards moved from positions 4–6 to 5–6, then 4–5.  
- **K2 (R) - SPLIT**: When R cards are split (one in left half, one in right), pressing K2 may shift elements to progress toward the goal. Observed in **H13 Steps 3–4**, though the exact rearrangement rule is unresolved.  

**Unresolved Cases**:  
- K3 behavior when G cards are split or both in the left half.  
- K2 behavior when R cards are BOTH_LEFT or BOTH_RIGHT.  

**Terminal Outcome**: Achieved goal in 4 steps (H13), confirming K3’s rotation rule and partial K2 utility.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT:** When both blue cards are in positions 1–3, pressing K1 swaps the first card (position 1) with the first blue card (position 1), and the second blue card (position 3) moves to position 4. *Observed in step 7 (before: B80, B91 in positions 1, 3 → after: B80 in 2, B91 in 4).*  
  - **SPLIT:** When blue cards are split (one in 1–3, one in 4–6), pressing K1 swaps the right blue card with positions 3 and 4. *Observed in step 2 (before: B80 in 1, B91 in 6 → after: B91 in 5, G12 in 3, G16 in 4).*  

- **K3 (G):**  
  - **BOTH_RIGHT:** When both green cards are in positions 4–6, pressing K3 swaps them. *Observed in steps 4 and 6 (positions 4–6: G16, G12 → G12, G16).*  
  - **SPLIT:** When green cards are split (one in 1–3, one in 4–6), pressing K3 moves the left green card (position 3) to the end (position 6). *Observed in step 3 (G12 in 3 → G12 in 6).*  

**Unresolved Cases:**  
- **K2 (R):** Only observed when both red cards are in the left half (positions 2–3). No evidence for **SPLIT** or **BOTH_RIGHT** cases.  
- **K1 (B):** No evidence for **BOTH_RIGHT** (both blue cards in 4–6).  
- **K3 (G):** No evidence for **BOTH_LEFT** (both green cards in 1–3).  

**Trajectory Cited:** H14 (steps 1–7).  
**Conclusion:** Apply the above rules for tested cases, but avoid assumptions about untested scenarios.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q07

**Observed Rules:**
- **K1 (B):**  
  When both **B** cards are in the **left half** (positions 1–3), pressing **K1** swaps the **first B card** (leftmost) with the **first card in the right half** (position 4).  
  *Evidence:* Step 3: `["B20", "G17", "B27", "G88", ...]` → `["G88", "B20", "G17", "B27", ...]`.

- **K2 (R):**  
  When both **R** cards are in the **left half** (positions 1–3), pressing **K2** swaps the **first R card** (leftmost) with the **second card in the right half** (position 5).  
  *Evidence:* Step 1: `["R94", ..., "B20", ...]` → `["B20", ..., "R94", ...]`.

- **K3 (G):**  
  When **G** cards are **split** (one in left, one in right), pressing **K3** swaps the **third card** (position 3) with the **sixth card** (position 6).  
  *Evidence:* Step 2: `["G17", ..., "G88", ...]` → `["G17", ..., "R13", ...]` (positions 3 and 6 swapped).

**Unresolved Cases:**
- **K1 (B):** Effects when both B cards are in the **right half** (positions 4–6) are untested.
- **K2 (R):** Effects when both R cards are in the **right half** (positions 4–6) are untested.
- **K3 (G):** Effects when both G cards are in the **left** or **right half** are untested.

**Applicability:**  
The above rules apply to the observed states in trajectory **H15**. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q07

**Supported Rules:**

1. **K2 (R) - BOTH_LEFT Case**  
   - When both red cards are in the left half (positions 1–3), pressing **K2** moves the **first red card** to the **end of the queue** (position 6).  
   - *Evidence*: Step 2 of trajectory H16. Before: `["R68", "R35", ...]` → After: `["B99", "R35", ..., "R68"]`.

2. **K2 (R) - SPLIT Case**  
   - When red cards are split (one in left, one in right), pressing **K2** moves the **right red card** to the **front** (position 1) and the **left red card** to **position 3**.  
   - *Evidence*: Step 3 of trajectory H16. Before: `["B99", "R35", ..., "R68"]` → After: `["R68", "B99", "R35", ...]`.

3. **K1 (B) - SPLIT Case**  
   - When blue cards are split (one in left, one in right), pressing **K1** appears to **move the right blue card to position 5** (middle-right). The left blue card remains in its position.  
   - *Evidence*: Steps 1 and 4 of trajectory H16.  
     - Step 1: `["R68", "R35", "B36", ..., "B99"]` → `["R68", "R35", ..., "B99", "B36"]` (B99 moves to position 5).  
     - Step 4: `["R68", "B99", ..., "B36"]` → `["R68", "B99", ..., "B36"]` (B36 moves to position 5).

**Unresolved Cases:**
- **K1 (B)**: Effects for **BOTH_LEFT** (both blue cards in positions 1–3) or **BOTH_RIGHT** (both in positions 4–6) are **untested** in this trajectory.  
- **K3 (G)**: No actions involving **K3** are recorded in this trajectory, so its behavior is **unknown**.

**Applicability:**  
This skill applies to **K1** and **K2** in the **SPLIT** and **BOTH_LEFT** cases observed here. Other scenarios (e.g., K1 with BOTH_LEFT/BOTH_RIGHT, K3) require further testing.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Key Press Rearrangement Rules for Q07

**Supported Rules Based on Observations:**

- **K1 (B - Blue):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 and 2 ↔ 3.  
    *Observed in step 5 (H17): Blue cards at positions 1 and 3 → After K1, positions 1 and 4 swapped, and 2 and 3 swapped.*
  - **BOTH_RIGHT**: Swap positions 2 ↔ 4.  
    *Observed in step 1 (H17): Blue cards at positions 5 and 6 → After K1, positions 2 and 4 swapped.*
  - **SPLIT**: Swap positions 3 ↔ 4 and 5 ↔ 6.  
    *Observed in step 4 (H17): Blue cards at positions 1 and 4 → After K1, positions 3 and 4 swapped, and 5 and 6 swapped.*

- **K2 (R - Red):**
  - **BOTH_LEFT or SPLIT**: Swap positions 1 ↔ 5.  
    *Observed in steps 3 and 6 (H17): Both reds on the left (step 3) and split (step 6) → After K2, positions 1 and 5 swapped.*

- **K3 (G - Green):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 6 and 2 ↔ 3.  
    *Observed in step 2 (H17): Green cards at positions 1 and 3 → After K3, positions 1 and 6 swapped, and 2 and 3 swapped.*

**Unresolved Cases:**
- **K2 (R):** No evidence for **BOTH_RIGHT** (both reds in positions 4–6). This remains untested.
- **K1 (B):** No evidence for **SPLIT** cases where blue cards are in positions 2 and 5 or other splits. The observed SPLIT rule (positions 1 and 4) may not generalize to all splits.

**Applicability:**
- Use the above rules for the tested cases. Avoid assuming behavior for untested scenarios (e.g., K2 with both reds on the right).
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q07

**Key Behaviors Observed:**

1. **K1 (B - Blue):**
   - **BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 swaps the leftmost B (position 4) with the card in position 2.  
     *Example:* Trajectory H18, Step 3: B32 (position 4) moved to position 2, while R97 (position 2) moved to position 4.  
   - **SPLIT:** Unobserved in this trajectory.  

2. **K2 (R - Red):**
   - **BOTH_RIGHT:** When both R cards are in positions 4–6, pressing K2 shifts the left R to position 3 and the right R to position 4.  
     *Example:* Trajectory H18, Step 4: R97 (position 4) moved to position 3, R7 (position 5) to position 4.  
   - **BOTH_LEFT:** When both R cards are in positions 1–3, pressing K2 swaps the leftmost card (position 1) with the rightmost card (position 6).  
     *Example:* Trajectory H18, Step 6: G25 (position 1) swapped with G84 (position 6).  

3. **K3 (G - Green):**
   - **BOTH_LEFT:** When both G cards are in positions 1–3, pressing K3 swaps the first G (position 1) with the last card (position 6).  
     *Example:* Trajectory H18, Step 5: G84 (position 1) swapped with G25 (position 6).  
   - **SPLIT:** When G cards are split (one in 1–3, one in 4–6), pressing K3 swaps the rightmost G (position 4) with the card in position 3.  
     *Example:* Trajectory H18, Step 1: G25 (position 4) swapped with R7 (position 3).  

**Unresolved Cases:**  
- **K1 (B):** Effects for SPLIT and BOTH_LEFT states are untested in this trajectory.  
- **K2 (R):** Effects for SPLIT and other configurations (e.g., one R in each half) are untested.  
- **K3 (G):** Effects for BOTH_RIGHT and SPLIT (other than the observed swap in Step 1) are untested.  

**Applicability:**  
This skill applies to the observed transitions in H18. It does not rule out alternative explanations for untested cases. Further evidence is required to generalize rules.  

**Note:** The terminal reward of 0 indicates the goal was not reached within the budget, but intermediate steps (e.g., K3's effect in Step 5) align with the described rules.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q07

**Key Behaviors Observed in Trajectory H19:**

1. **K3 (G):**
   - **BOTH_LEFT**: When both green cards are in positions 1–3 (e.g., step 3: G80, G28 in positions 1–2), pressing K3 swaps their positions and shifts adjacent red cards left.  
     - *Evidence*: Step 3: `[G80, G28, R82, R37, B61, B51]` → `[G28, R82, R37, B61, B51, G80]` (G80 moves to position 6, G28 to position 1; R82/R37 shift left).  
   - **BOTH_RIGHT**: When both green cards are in positions 4–6 (e.g., step 5: G28, G80 in positions 5–6), pressing K3 moves them left by one position and swaps the rightmost blue card to the end.  
     - *Evidence*: Step 5: `[B51, R82, R37, B61, G28, G80]` → `[B51, R82, R37, G28, G80, B61]` (G28/G80 move to positions 4–5; B61 moves to position 6).  
   - **SPLIT**: When green cards are split (e.g., step 1: G80 in position 1, G28 in 6), pressing K3 moves the right green card to the left half (position 3) and swaps the blue card in position 3 to the right.  
     - *Evidence*: Step 1: `[G80, B51, B61, R82, R37, G28]` → `[G80, B51, G28, R82, R37, B61]` (G28 moves to position 3; B61 to 6).

2. **K2 (R):**
   - **BOTH_RIGHT**: When both red cards are in positions 4–6 (e.g., step 2: R82, R37 in 4–5), pressing K2 moves them left by one and swaps the blue cards in positions 2 and 6.  
     - *Evidence*: Step 2: `[G80, B51, G28, R82, R37, B61]` → `[G80, G28, R82, R37, B61, B51]` (R82/R37 shift left; B51/B61 swap).  
   - **BOTH_LEFT**: When both red cards are in positions 1–3 (e.g., step 4: R82, R37 in 2–3), pressing K2 swaps the blue card in position 5 (B51) to position 1 and the green card in position 5 (G28) to position 5.  
     - *Evidence*: Step 4: `[G28, R82, R37, B61, B51, G80]` → `[B51, R82, R37, B61, G28, G80]` (B51 moves to position 1; G28 remains in position 5).  

**Unresolved Cases:**  
- **K2 (R)**: No evidence for **SPLIT** (red cards in different halves) or **untested cases** for K3 (e.g., SPLIT with other configurations).  
- **K1 (B)**: No observed use in the trajectory; behavior untested.  

**Applicability:**  
- These rules apply to the observed cases in H19. Other configurations (e.g., SPLIT for K2, K1) require further testing.  

**Citations:**  
- Observed effects from steps 1–5 of trajectory H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q07

**Observed Rules:**

1. **K1 (B - Blue):**  
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, **swap positions 1 and 4**.  
   - *Evidence*: Step 2 (trajectory H20) swapped B62 (pos1) with G62 (pos4).

2. **K3 (G - Green):**  
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, **swap positions 4 and 6** (or rotate positions 4–5–6).  
     - *Evidence*: Step 1 (trajectory H20) moved R10 (pos4) to pos6, G62 (pos5) to pos4, G66 (pos6) to pos5.  
   - **SPLIT**: When one green card is in positions 1–3 and the other in 4–6, **swap positions 3 and 6**.  
     - *Evidence*: Step 3 (trajectory H20) swapped R25 (pos3) with R10 (pos6).  
   - **BOTH_LEFT**: When both green cards are in positions 1–3, **swap positions 1 and 6**.  
     - *Evidence*: Step 5 (trajectory H20) moved G66 (pos1) to pos6 and G62 (pos2) to pos1.

3. **K2 (R - Red):**  
   - **SPLIT**: When one red card is in positions 1–3 and the other in 4–6, **swap positions 1 and 2**.  
     - *Evidence*: Step 4 (trajectory H20) swapped G66 (pos1) with G62 (pos2).  
   - **BOTH_LEFT** and **BOTH_RIGHT** are **untested** for K2.

---

**Unresolved Cases:**  
- K2’s behavior for **BOTH_LEFT** (both red cards in positions 1–3) and **BOTH_RIGHT** (both red cards in positions 4–6) is **untested**.  
- K3’s **BOTH_RIGHT** rule may involve a rotation of positions 4–5–6, but this requires further confirmation.  

**Conclusion:**  
Apply the observed rules for K1 (BOTH_LEFT), K3 (BOTH_RIGHT, SPLIT, BOTH_LEFT), and K2 (SPLIT). Avoid assumptions about untested cases (e.g., K2 with BOTH_LEFT/BOTH_RIGHT).
</trajectory_skill>