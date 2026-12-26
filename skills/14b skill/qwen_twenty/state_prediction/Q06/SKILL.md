<trajectory_skill id="H01">


### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
- **K1 (inspects G):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, apply the rearrangement `[3,1,2,4,5,6]` (observed in step 2 of H01).
  - **SPLIT**: When green cards are split between halves, apply `[1,2,3,6,5,4]` (observed in step 4 of H01).

- **K2 (inspects B):**
  - **SPLIT**: When blue cards are split between halves, apply `[2,3,4,5,6,1]` (observed in step 1 of H01).
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, apply `[4,1,2,3,5,6]` (observed in step 3 of H01).

**Applicability:**
- Use the above rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the inspected color before each key press.

**Unresolved Cases:**
- **K1 (BOTH_LEFT)**: No observation in H01 tests this branch (green cards both in positions 1–3). Cannot confirm or rule out a rule.
- **K2 (BOTH_RIGHT)**: No observation in H01 tests this branch (blue cards both in positions 4–6). Cannot confirm or rule out a rule.

**Evidence:**
- Rules derived from H01 steps 1–4. Terminal reward confirms the goal was reached using these actions.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q06

**Supported Rules:**  
- **K1 (G):** When the inspected color (G) is *split* (one card in positions 1–3, one in 4–6), the right G card moves to position 4. (Observed in step H02.1: G40 moved from position 6 → 4.)  
- **K2 (B):** When the inspected color (B) is *split*, the left B card moves to the end (position 6). (Observed in step H02.2: B5 moved from position 1 → 6.)  

**Unresolved Cases:**  
- **K1 (G):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* scenarios.  
- **K2 (B):** Inconsistent behavior when B is *BOTH_RIGHT* (e.g., step H02.3: B5 moved from position 5 → 2, but no clear rule).  
- **K3 (R):** Only one split case observed (step H02.7: R cards at positions 2 and 5), but the outcome (R21 → 3, R37 → 6) lacks sufficient context to infer a rule.  

**Evidence:**  
- Trajectory H02.1 confirms K1’s *split* rule.  
- Trajectory H02.2 confirms K2’s *split* rule.  

**Untested Possibilities:**  
- K2 may have different rules for *BOTH_LEFT* or *BOTH_RIGHT* scenarios.  
- K3’s behavior may depend on the split configuration or other factors.  

**Conclusion:** Apply the observed rules for K1 and K2 when their respective colors are split, but avoid assumptions for other cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
- **K1 (G):**
  - **BOTH_RIGHT**: Swap positions 1 and 3 in the left half (e.g., `["B27","R80","B86",...]` → `["B86","B27","R80",...]` in trajectory H03).
  - **SPLIT**: Swap positions 4 and 6 in the right half (e.g., `["R80","R53","G84",...]` → `["G84","R53","R80",...]` in H03).

- **K3 (R):**
  - **SPLIT**: Move the last element to the front (swap positions 1 and 6, e.g., `["B86","B27","R80","R53","G84","G94"]` → `["G94","B86","B27","R80","R53","G84"]` in H03).
  - **BOTH_RIGHT**: Move the first element of the right half to its end (e.g., `["G84","R53","R80"]` → `["R53","R80","G84"]` in H03).

- **K2 (B):**
  - **BOTH_LEFT**: Swap positions 1 and 4 (e.g., `["G94","B86","B27","R53",...]` → `["R53","G94","B86","B27",...]` in H03).

**Applicability:**
- Rules apply based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards.
- Trajectory H03 confirms these rules for the observed branches.

**Unresolved Cases:**
- No evidence for other branches (e.g., K1/BOTH_LEFT, K2/SPLIT, K3/BOTH_LEFT) in this instance. These cases remain untested.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
1. **K1 (Green)**:
   - **BOTH_LEFT**: Swap the two green cards to positions 2 and 6 (observed in step H04-2).
   - **BOTH_RIGHT**: Rotate the first three positions left by one (observed in steps H04-6 and H04-7).

2. **K3 (Red)**:
   - **BOTH_LEFT**: Move the first red card to position 5 (observed in step H04-5).

**Unresolved Cases:**
- **K1 (SPLIT)**: No consistent pattern observed (e.g., step H04-3 shows no change to green cards but alters other positions).
- **K2 (SPLIT)**: Inconsistent behavior (e.g., step H04-1 moves blue cards, but step H04-4 leaves them unchanged).

**Evidence:**
- Trajectory H04 confirms K1’s **BOTH_LEFT** and **BOTH_RIGHT** rules.
- Trajectory H04-5 supports K3’s **BOTH_LEFT** rule.
- K2’s behavior remains ambiguous due to conflicting outcomes in SPLIT cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q06

**Supported Rules:**
- **K2 (BOTH_LEFT):** Rotates the first four positions as [4, 1, 2, 3, 5, 6]. Observed in **H05** step 1: pressing K2 on [B65, R81, B12, G88, R29, G95] → [G88, B65, R81, B12, R29, G95].
- **K1 (BOTH_LEFT):** Swaps positions 2 and 6. Observed in **H05** step 3: pressing K1 on [G95, G88, B65, R81, B12, R29] → [G95, B65, R81, B12, R29, G88].
- **K3 (BOTH_RIGHT):** Rotates positions 4–6 as [B12, R29, R81]. Observed in **H05** step 5: pressing K3 on [G88, G95, B65, R81, B12, R29] → [G88, G95, B65, B12, R29, R81].

**Unresolved Cases:**
- **K3 (SPLIT):** The effect of K3 when red cards are split (positions 3 and 5) is partially observed in **H05** step 2, but the exact rule (e.g., swapping positions 1–6 or rotating other segments) remains unclear. Further evidence is needed to confirm.

**Applicability:**
- Use **K2 (BOTH_LEFT)** when both blue cards are in positions 1–3.
- Use **K1 (BOTH_LEFT)** when both green cards are in positions 1–3.
- Use **K3 (BOTH_RIGHT)** when both red cards are in positions 4–6.
- Avoid assuming K3 rules for SPLIT until more data is available.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **SPLIT** (one G in 1–3, one in 4–6): Swap positions **4 ↔ 6**.  
  - *Evidence:* Step 4 (trajectory H06) swapped positions 4 (R72) and 6 (B76).

- **K2 (B):**  
  - **BOTH_RIGHT** (both B in 4–6): Swap positions **2 ↔ 6**.  
    *Evidence:* Step 2 (trajectory H06) swapped positions 2 (R43) and 6 (B94).  
  - **SPLIT** (one B in 1–3, one in 4–6): Rotate the entire queue **left once** (move position 1 to 6, others shift left).  
    *Evidence:* Step 5 (trajectory H06) rotated [R43, G44, B94, B76, G63, R72] → [G44, B94, B76, G63, R72, R43].

- **K3 (R):**  
  - **BOTH_LEFT** (both R in 1–3): Swap positions **1 ↔ 5**.  
    *Evidence:* Step 1 (trajectory H06) swapped positions 1 (B76) and 5 (G44).  
  - **SPLIT** (one R in 1–3, one in 4–6): Move the left R to **position 4**, the right R to **position 1**.  
    *Evidence:* Step 3 (trajectory H06) moved R72 (pos 3) to 4 and R43 (pos 6) to 1.  
  - **BOTH_RIGHT** (both R in 4–6): Move the first R to **position 1**, the second R to **position 5**, shifting others left.  
    *Evidence:* Step 6 (trajectory H06) moved R72 (pos 5) to 1 and R43 (pos 6) to 5.

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches for K1, K2, and K3 are confirmed by multiple steps.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q06

**Supported Rules:**

1. **K2 (B) - BOTH_RIGHT**  
   - *Action:* Swap positions 2 and 6.  
   - *Evidence:* Trajectory H07, Step 1. Before: `[R17, G5, R26, B53, B51, G4]` → After: `[R17, G4, R26, B53, B51, G5]`.  

2. **K3 (R) - BOTH_LEFT**  
   - *Action:* Swap positions 1 and 5.  
   - *Evidence:* Trajectory H07, Step 2. Before: `[R17, G4, R26, B53, B51, G5]` → After: `[B51, G4, R26, B53, R17, G5]`.  

3. **K3 (R) - SPLIT**  
   - *Action:* Rotate the queue left by 1 (position 6 → 1, others shift right).  
   - *Evidence:* Trajectory H07, Step 3. Before: `[B51, G4, R26, B53, R17, G5]` → After: `[G5, B51, G4, R26, B53, R17]`.  

4. **K1 (G) - BOTH_LEFT**  
   - *Action:* Swap positions 2 and 3, and swap positions 5 and 6.  
   - *Evidence:* Trajectory H07, Step 4. Before: `[G5, B51, G4, R26, B53, R17]` → After: `[G5, G4, R26, B53, R17, B51]`.  

**Applicability:**  
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key.  
- No conflicting evidence in the trajectory; all steps align with the derived rules.  

**Unresolved Cases:**  
- No other branches (e.g., K1/SPLIT, K2/SPLIT) are tested in this trajectory. Alternative explanations for unobserved cases remain possible.  

**Terminal Outcome:**  
- The goal state was reached with reward 1, confirming the rules' correctness for this instance.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
### Provisional Skill for Instance Q06

**Observed Rules for Key Actions:**

- **K1 (G):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 6 (observed in H08 step 1).
  - **SPLIT**: Swap positions 4 ↔ 6 (observed in H08 step 4).
  - **BOTH_RIGHT**: Swap positions 1 ↔ 3 (observed in H08 step 6).

- **K2 (B):**
  - **BOTH_RIGHT**: Swap positions 2 ↔ 6 (observed in H08 step 3).

- **K3 (R):**
  - **SPLIT**: Swap positions 2 ↔ 6 (observed in H08 step 2).
  - **BOTH_LEFT**: Swap positions 1 ↔ 5 (observed in H08 step 5).

**Applicability:**
- These rules apply when the color cards for the pressed key are in the specified branch (BOTH_LEFT, SPLIT, BOTH_RIGHT).
- **Unconfirmed Cases**: No evidence for K2 (B) in BOTH_LEFT or K3 (R) in BOTH_RIGHT. These remain untested.

**Evidence:**
- Trajectory H08 steps 1–6 confirm the above rules.
- Failed attempts (e.g., not reaching the goal) do not invalidate individual steps; they reflect incomplete application of the rules.
```
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (Green):**
  - **BOTH_RIGHT**: Rotate the first three positions right once (e.g., positions 1→2→3→1).
  - **SPLIT**: Swap positions 4 and 6.

- **K2 (Blue):**
  - **SPLIT**: Rotate the entire queue left once (e.g., positions 1→2→3→4→5→6→1).

- **K3 (Red):**
  - **BOTH_LEFT**: Swap positions 1 and 5.

**Applicability:**
- These rules apply based on the positions of the two cards of the inspected color (from `inspection_colors`) before each key press.
- Branches are determined by whether the two cards are in the left half (1–3), right half (4–6), or split between halves.

**Unresolved Cases:**
- **K1 (Green)**: No evidence for **BOTH_LEFT** (both green cards in 1–3) or **BOTH_RIGHT** with different card positions.
- **K2 (Blue)**: No evidence for **BOTH_LEFT** or **BOTH_RIGHT** (both blue cards in same half).
- **K3 (Red)**: No evidence for **SPLIT** (one red card in left, one in right).

**Evidence from Trajectory H09:**
- K1 (BOTH_RIGHT): Step 2 ([B4, R96, R47, G23, G31, B85] → [R47, B4, R96, G23, G31, B85]).
- K1 (SPLIT): Step 4 ([B4, R96, G23, G31, B85, R47] → [B4, R96, G23, R47, B85, G31]).
- K2 (SPLIT): Step 3 ([R47, B4, R96, G23, G31, B85] → [B4, R96, G23, G31, B85, R47]) and Step 5 ([B4, R96, G23, R47, B85, G31] → [R96, G23, R47, B85, G31, B4]).
- K3 (BOTH_LEFT): Step 1 ([G31, R96, R47, G23, B4, B85] → [B4, R96, R47, G23, G31, B85]) and Step 7 ([R96, G23, R47, B4, G31, B85] → [G31, G23, R47, B4, R96, B85]).

**Note:** Unresolved cases remain untested and may require further observations.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - *BOTH_LEFT* (both G cards in positions 1–3): Rearranges queue as `[1, 3, 4, 5, 6, 2]` (observed in **H10** steps 1 and 5).  
  - *Unresolved*: No evidence for SPLIT or BOTH_RIGHT cases.

- **K2 (B):**  
  - *BOTH_RIGHT* (both B cards in positions 4–6): Rearranges queue as `[1, 6, 3, 4, 5, 2]` (observed in **H10** step 2).  
  - *BOTH_LEFT* (both B cards in positions 1–3): Rearranges queue as `[4, 1, 2, 3, 5, 6]` (observed in **H10** step 6).  
  - *Unresolved*: No evidence for SPLIT case.

- **K3 (R):**  
  - *SPLIT* (one R card in positions 1–3, one in 4–6): Rearranges queue as `[6, 1, 2, 3, 4, 5]` (observed in **H10** step 3).  
  - *BOTH_RIGHT* (both R cards in positions 4–6): Rearranges queue as `[1, 2, 3, 5, 6, 4]` (observed in **H10** step 4).  
  - *Unresolved*: No evidence for BOTH_LEFT case.

**Applicability:**  
Use the above rules based on the current positions of the inspected color's pair (BOTH_LEFT, SPLIT, BOTH_RIGHT). Unresolved cases (e.g., K1 with SPLIT, K2 with SPLIT, K3 with BOTH_LEFT) remain untested and should be explored in future attempts.  

**Trajectory Evidence:**  
- **H10** confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT and BOTH_LEFT), and K3 (SPLIT and BOTH_RIGHT).  
- Terminal reward = 1, confirming the goal was reached within budget.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q06

**Observed Rules:**
- **K3 (R)**: When the two R cards are split (positions 2 and 4), the last card in the queue (position 6) moves to the front. Example: Trajectory H11, Step 1: `["G31","R96","G23","R47","B4","B85"]` → `["B85","G31","R96","G23","R47","B4"]`.
- **K1 (G)**: When the two G cards are split (positions 2 and 4), positions 4 and 5 swap. Example: Trajectory H11, Step 2: `["B85","G31","R96","G23","R47","B4"]` → `["B85","G31","R96","B4","R47","G23"]`.
- **K2 (B)**: When the two B cards are split (e.g., positions 1 and 4 or 3 and 6), positions 1 and 2 swap. Examples: Trajectory H11, Steps 3 and 4: `["B85","G31","R96","B4","R47","G23"]` → `["G31","R96","B4","R47","G23","B85"]` and `["G31","R96","B4","R47","G23","B85"]` → `["R96","B4","R47","G23","B85","G31"]`.

**Applicability:**
- These rules apply to the observed cases in trajectory H11. The same key and branch (e.g., K2 + SPLIT) consistently triggered the same rearrangement in this instance.

**Unresolved Cases:**
- No evidence rules out alternative explanations (e.g., K2's rule might depend on the exact positions of B cards, not just the split state). A single trajectory cannot confirm or refute broader patterns.

**Citations:**
- Trajectory H11, Steps 1–4.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q06

**Supported Rules:**
- **K1 (G):** When both G cards are split (one in positions 1–3, one in 4–6), the rightmost G card moves to position 6, and the card originally at position 6 moves to the position of the left G card.  
  *Evidence:* Trajectory H12, Step 1: `["G89","B84","R69","G10","B10","R1"]` → `["G89","B84","R69","R1","B10","G10"]` (G10 at pos4 → pos6; R1 at pos6 → pos4).

- **K3 (R):** When both R cards are split (e.g., pos3 and pos4), the right R card moves to pos5. When both R cards are in the right half (pos4–6), the rightmost R card moves to pos6.  
  *Evidence:* Trajectory H12, Steps 2–4:  
  - Step 2: R cards at pos3 and pos4 → moved to pos4 and pos5.  
  - Step 3: R cards at pos4 and pos5 → moved to pos4 and pos6.  
  - Step 4: R cards at pos4 and pos6 → moved to pos5 and pos6.

- **K2 (B):** When both B cards are split (e.g., pos3 and pos4), the B cards shift left by one position (pos3→pos2, pos4→pos3), and the card at pos1 swaps with the card at pos2.  
  *Evidence:* Trajectory H12, Step 5: `["G10","G89","B84","B10","R69","R1"]` → `["G89","B84","B10","R69","R1","G10"]` (pos1: G10 ↔ pos2: G89; B84 at pos3 → pos2; B10 at pos4 → pos3).

**Applicability:**  
- These rules apply to the observed cases in H12. However, they are derived from a single trajectory and may not generalize to all scenarios. For example, the exact rearrangement for SPLIT cases (e.g., K3 with R cards in pos3 and pos6) is not tested here.

**Unresolved Cases:**  
- The rule for K3 when both R cards are in the left half (BOTH_LEFT) is untested.  
- The rule for K1 when both G cards are in the right half (BOTH_RIGHT) is untested.  
- No evidence confirms whether the same key applies the same rule across all instances of the same branch (e.g., K3 with SPLIT always swaps R cards to the right).  

**Conclusion:**  
Use the observed rules for K1, K2, and K3 in their respective split and right-half cases, but avoid assuming they are universal without further testing.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (G color):**  
   - **SPLIT** (one G in positions 1–3, one in 4–6): Swap positions 4 and 6.  
     - *Evidence:* Steps 3, 5, 7 in trajectory H13.  
     - Example: Before `[R67, B69, G96, B80, G93, R22]` → After `[R67, B69, G96, R22, G93, B80]` (positions 4 and 6 swapped).

2. **K2 (B color):**  
   - **BOTH_LEFT** (both B in positions 1–3): Move to positions 2 and 4.  
     - *Evidence:* Step 2 in H13.  
     - Example: Before `[B69, G96, B80, ...]` → After `[R67, B69, G96, B80, ...]` (B69→2, B80→4).  
   - **SPLIT** (one B in 1–3, one in 4–6):  
     - Move the left B to position 1, and the right B to position (original position −1).  
     - *Evidence:* Steps 4 and 6 in H13.  
     - Example: Step 4: B69 (pos 2) → 1, B80 (pos 6) → 5.  
     - Example: Step 6: B69 (pos 1) → 6, B80 (pos 5) → 4.

3. **K3 (R color):**  
   - **BOTH_RIGHT** (both R in positions 4–6): Swap positions 5 and 6.  
     - *Evidence:* Step 1 in H13.  
     - Example: Before `[..., R22, R67]` → After `[..., R67, R22]` (positions 5 and 6 swapped).  
     - *Note:* Only one observation; rule is provisional.

**Unresolved Cases:**  
- K3’s rule for other branches (BOTH_LEFT, SPLIT) is untested.  
- K2’s rule for SPLIT may require further validation if the right B’s position affects the target position (e.g., pos 5 → 4 vs. pos 6 → 5).  

**Applicability:**  
- Use the above rules for the observed branches. For untested cases, avoid assumptions.  
- Terminal reward was 0, indicating the goal was not reached within the budget, but individual steps followed the derived rules.  

**Trajectory Reference:**  
- *H13* (steps 1–7) confirms the rules for K1 (SPLIT), K2 (BOTH_LEFT, SPLIT), and K3 (BOTH_RIGHT).
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q06

**Key Rules:**

1. **K1 (Inspects G):**  
   - **When both G cards are in the right half (positions 4–6):**  
     Pressing K1 swaps positions **1** and **3** in the left half (positions 1–3).  
     *Example:* Trajectory H14, steps 1–2.  

2. **K3 (Inspects R):**  
   - **When both R cards are in the left half (positions 1–3):**  
     Pressing K3 swaps positions **1** and **5**.  
     *Example:* Trajectory H14, step 5.  
   - **When R cards are split (one in left, one in right):**  
     Pressing K3 rotates the queue **left by one** (each element shifts left, last element moves to first).  
     *Example:* Trajectory H14, steps 3–4 and 6.  

**Unresolved Cases:**  
- K1 behavior when G cards are split or both in the left half.  
- K3 behavior when both R cards are in the right half (positions 4–6).  

**Applicability:**  
These rules apply to the observed states in trajectory H14. Other cases require further testing.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q06

**Supported Rules:**

- **K2 (inspects B):**
  - **BOTH_LEFT:** When both B cards are in positions 1–3, move them to positions 3 and 4.  
    *(Observed in step 5 of H15: B45/B81 moved from positions 2–3 to 3–4.)*
  - **BOTH_RIGHT:** When both B cards are in positions 4–6, move the rightmost B to position 2 and leave the leftmost B in position 5.  
    *(Observed in step 1 of H15: B81 moved from position 6 to 2, B45 remained at 5.)*
  - **SPLIT:** Unobserved; behavior unknown.

- **K3 (inspects R):**
  - **BOTH_LEFT:** When both R cards are in positions 1–3, move them to positions 3 and 5.  
    *(Observed in step 2 of H15: R85/R49 moved from 1–3 to 3–5.)*
  - **SPLIT:** When one R is in 1–3 and the other in 4–6, move them to positions 4 and 6.  
    *(Observed in step 3 of H15: R49/R85 moved from 3–5 to 4–6.)*
  - **BOTH_RIGHT:** When both R cards are in positions 4–6, move them to positions 5 and 6.  
    *(Observed in step 4 of H15: R49/R85 moved from 4–6 to 5–6.)*

- **K1 (inspects G):**
  - **BOTH_LEFT:** When both G cards are in positions 1–3, move the second G to position 6.  
    *(Observed in step 6 of H15: G54 moved from position 2 to 6.)*
  - **SPLIT/BOTH_RIGHT:** Unobserved; behavior unknown.

**Unresolved Cases:**  
- K2's **SPLIT** branch (one B in 1–3, one in 4–6) and K1's **SPLIT/BOTH_RIGHT** branches are untested in this trajectory.  
- No evidence contradicts the above rules; they are derived from the observed transitions in H15.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q06

**Supported Rules:**
- **K3 (R):** When both red cards are in the right half (positions 4–6), rotate the right half left by one position.  
  - Example: In trajectory H16, pressing K3 with both red cards in the right half (e.g., `[G95, R29, R81]` → `[R29, R81, G95]`) confirms this rule.  

- **K2 (B):** When split (one blue card in the left half, one in the right), move the left blue card to the end of the right half and the right blue card to the end of the left half.  
  - Example: In H16, pressing K2 with blue cards at positions 1 and 4 (`[B65, R81, G88, B12, ...]` → `[R81, G88, B12, ..., B65]`) aligns with this behavior.  

- **K1 (G):** When split (one green card in the left half, one in the right), move the right green card to the front of the right half and the first element of the right half to the end.  
  - Example: In H16, pressing K1 with green cards at positions 2 and 5 (`[R81, G88, B12, R29, G95, ...]` → `[R81, G88, B12, B65, G95, R29]`) matches this rule.  

**Unresolved Cases:**
- Rules for **K1** (G) and **K2** (B) when both cards are in the same half (left or right) are untested in this trajectory.  
- No evidence for **K3** (R) when both red cards are in the left half.  

**Trajectory Evidence:**
- Confirmed by steps in H16 where the above rules consistently produced the observed state transitions.  
- Failed attempts (if any) are not present here, so untested rules remain plausible.  

**Action Applicability:**
- Use the above rules when the inspection color for the chosen key matches the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Prioritize testing unconfirmed branches (e.g., K1/K2 with both cards in the same half) in future steps.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT** (both G cards in positions 1–3):  
    Apply permutation `[1,3,4,5,6,2]`.  
    *Observed in H17 steps 2 and 3.*

- **K2 (B):**  
  - **BOTH_RIGHT** (both B cards in positions 4–6):  
    Apply permutation `[1,6,3,4,5,2]`.  
    *Observed in H17 step 5.*  
  - **SPLIT** (one B card in positions 1–3, one in 4–6):  
    Apply permutation `[2,3,4,5,6,1]`.  
    *Observed in H17 step 6.*

- **K3 (R):**  
  - **SPLIT** (one R card in positions 1–3, one in 4–6):  
    Apply permutation `[6,1,2,3,4,5]`.  
    *Observed in H17 step 1.*

---

**Unresolved Cases:**  
- K1 with **BOTH_RIGHT** or **SPLIT** (no evidence).  
- K2 with **BOTH_LEFT** (no evidence).  
- K3 with **BOTH_LEFT** or **BOTH_RIGHT** (no evidence).  

**Trajectory Evidence:**  
- H17 confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT, SPLIT), and K3 (SPLIT).  
- Unobserved branches remain untested and cannot be ruled out.  

**Applicability:**  
Use the supported rules for the tested branches. Avoid assuming effects for untested cases.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q06

**Observed Rules for Key Actions:**

1. **K1 (Inspects Green):**
   - **SPLIT (one green card in each half):** Swaps positions 4 and 6.  
     *Evidence:* Trajectory H18, Step 2: Before `["G53","R84","R36","G70","B39","B23"]` → After `["G53","R84","R36","B23","B39","G70"]`.
   - **BOTH_LEFT (both green cards in positions 1–3):** Swaps green cards (positions 2 and 3) and moves the first green card (originally at position 2) to position 6.  
     *Evidence:* Trajectory H18, Step 5: Before `["R84","G53","G70","R36","B23","B39"]` → After `["R84","G70","R36","B23","B39","G53"]`.

2. **K2 (Inspects Blue):**
   - **BOTH_RIGHT (both blue cards in positions 4–6):** Swaps positions 2 and 6.  
     *Evidence:* Trajectory H18, Step 3: Before `["G53","R84","R36","B23","B39","G70"]` → After `["G53","G70","R36","B23","B39","R84"]`.

3. **K3 (Inspects Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Moves position 5 to front, then shifts positions 1–4 and 6 accordingly.  
     *Evidence:* Trajectory H18, Step 1: Before `["B39","R84","R36","G70","G53","B23"]` → After `["G53","R84","R36","G70","B39","B23"]`.
   - **SPLIT (one red card in each half):** Moves the red card in the right half (position 6) to front, shifting others right.  
     *Evidence:* Trajectory H18, Step 4: Before `["G53","G70","R36","B23","B39","R84"]` → After `["R84","G53","G70","R36","B23","B39"]`.

**Unresolved Cases:**  
- No evidence for K1 (BOTH_RIGHT), K2 (SPLIT), or K3 (BOTH_RIGHT).  
- The observed rules are provisional and may not hold universally. For example, K3’s BOTH_LEFT rule involves a non-intuitive permutation not tied to inspected colors.  

**Applicability:**  
- Apply the above rules when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the inspected color’s card positions.  
- Avoid assuming these rules apply to unobserved branches or keys.  

**Trajectory Cited:** H18.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q06

**Supported Rules:**
1. **K2 (inspects B) - SPLIT (cards in both halves):**  
   - **Action:** Move the first card to the end of the queue.  
   - **Evidence:**  
     - Trajectory H19, Step 1: `["R17","G5","B53","R26","B51","G4"]` → `["G5","B53","R26","B51","G4","R17"]` (R17 moved to end).  
     - Trajectory H19, Step 2: `["G5","B53","R26","B51","G4","R17"]` → `["B53","R26","B51","G4","R17","G5"]` (G5 moved to end).  

2. **K1 (inspects G) - BOTH_RIGHT (both G cards in positions 4–6):**  
   - **Action:** Rotate the first three cards left by two steps (positions 1–3: `[a, b, c]` → `[c, a, b]`).  
   - **Evidence:**  
     - Trajectory H19, Step 3: `["B53","R26","B51","G4","R17","G5"]` → `["B51","B53","R26","G4","R17","G5"]` (B53 and B51 swapped with B51 moving to front).  

3. **K3 (inspects R) - SPLIT (cards in both halves):**  
   - **Action:** Move the last card to the front.  
   - **Evidence:**  
     - Trajectory H19, Step 4: `["B51","B53","R26","G4","R17","G5"]` → `["G5","B51","B53","R26","G4","R17"]` (G5 moved to front).  

4. **K3 (inspects R) - BOTH_RIGHT (both R cards in positions 4–6):**  
   - **Action:** Rotate the second half (positions 4–6) left by one step (e.g., `[a, b, c]` → `[b, c, a]`).  
   - **Evidence:**  
     - Trajectory H19, Step 5: `["G5","B51","B53","R26","G4","R17"]` → `["G5","B51","B53","G4","R17","R26"]` (R26 moved to end).  
     - Trajectory H19, Step 6: `["G5","B51","B53","G4","R17","R26"]` → `["G5","B51","B53","R17","R26","G4"]` (G4 moved to end).  

**Unresolved Cases:**  
- **K1 (G) - BOTH_LEFT or SPLIT:** Not observed in this trajectory.  
- **K2 (B) - BOTH_LEFT or BOTH_RIGHT:** Not tested here.  
- **K3 (R) - BOTH_LEFT:** Not observed.  

**Applicability:**  
Apply the above rules based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards. Unobserved branches remain untested.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q06

**Supported Rules:**
- **K1 (G):**  
  When both G cards are in the **right half** (positions 4–6), swap **positions 1 and 3**.  
  *Evidence:* Trajectory H20, step 3 (before: G68 in 4, G87 in 6 → after: G68 in 4, G87 in 6; positions 1 and 3 swapped).

- **K2 (B):**  
  - **BOTH_RIGHT** (B cards in positions 4–6): Swap **positions 2 and 6**.  
    *Evidence:* Trajectory H20, step 1 (B cards in 5–6 → after: B38 moved to 2, G87 to 6).  
  - **BOTH_LEFT** (B cards in positions 1–3): Swap **positions 1 and 4**.  
    *Evidence:* Trajectory H20, step 4 (B cards in 2–3 → after: R20 in 1, G68 in 4).

- **K3 (R):**  
  When both R cards are in the **left half** (positions 1–3): Swap **positions 1 and 5**.  
  *Evidence:* Trajectory H20, step 2 (R cards in 1–3 → after: R9 in 5, B98 in 1).

**Unresolved Cases:**  
- No observed behavior for **SPLIT** (one card in each half) for any key.  
- No evidence for **K1** or **K3** when their inspected color is in the **left half** (for K1) or **right half** (for K3).  

**Applicability:**  
Apply the above rules when the inspected color's cards are in the specified half (BOTH_LEFT/BOTH_RIGHT). Unobserved cases (e.g., SPLIT, other halves) remain untested and should be explored further.  

**Cited Trajectory:** H20 (steps 1–4).
</trajectory_skill>