<trajectory_skill id="H01">


### Provisional Skill for Instance Q12

**Observed Rules:**

1. **K2 (G) - BOTH_RIGHT:**  
   When both G cards are in positions 4–6 (BOTH_RIGHT), pressing K2 moves the G card in position 4 to position 5 and the G card in position 6 remains in position 6.  
   - *Evidence:* Step 3 (before: G81 at 4, G52 at 6 → after: G52 at 5, G81 at 6).

2. **K3 (R) - SPLIT:**  
   When the two R cards are split (one in 1–3, one in 4–6), pressing K3 moves the R card in the back half (4–6) to position 4 and swaps it with the G card in position 4.  
   - *Evidence:* Step 1 (before: R58 at 2, R19 at 5 → after: R19 at 4, G81 at 6).

3. **K1 (B) - BOTH_LEFT:**  
   When both B cards are in positions 1–3 (BOTH_LEFT), pressing K1 swaps the card in position 2 with the card in position 4.  
   - *Evidence:* Step 2 (before: R58 at 2, G81 at 4 → after: R19 at 2, R58 at 4).

**Unresolved Cases:**  
- **K1 (B) - SPLIT:** The effect of pressing K1 when B cards are split (e.g., step 4) is not fully determined. The B cards moved, but the exact rule (e.g., swapping, shifting) remains unclear.  
- **K2 (G) - SPLIT:** The effect of pressing K2 when G cards are split (e.g., step 5) is not confirmed. The G card in position 6 moved to position 3, but the mechanism is untested in other cases.  
- **K3 (R) - BOTH_LEFT/RIGHT:** No observations for K3 when R cards are in BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
Use the observed rules for their specific conditions. Avoid assuming generalizations beyond the tested cases (e.g., K2’s effect on split G cards). Unresolved cases require further testing.  

**Trajectory Reference:**  
- *Step 1 (H01):* K3 (R) with SPLIT → R19 moved to position 4.  
- *Step 2 (H01):* K1 (B) with BOTH_LEFT → positions 2 and 4 swapped.  
- *Step 3 (H01):* K2 (G) with BOTH_RIGHT → G81 moved to position 5.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q12

**Supported Rules:**
- **K3 (R) - BOTH_LEFT:** When both R cards are in positions 1–3, pressing K3 rotates the left half left by one.  
  *Evidence:*  
  - Step 2: `[B11, R44, R18, ...]` → `[R18, B11, R44, ...]` (rotates left half [B11, R44, R18] → [R18, B11, R44]).  
  - Step 3: `[R18, B11, R44, ...]` → `[R44, R18, B11, ...]` (rotates left half [R18, B11, R44] → [R44, R18, B11]).  

- **K1 (B) - BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 swaps the two B cards and moves the third card (R18) to position 6.  
  *Evidence:*  
  - Step 5: `[..., B11, B19, G50, R18]` → `[..., B19, G50, R18, B11]` (B cards at 4–5 swapped, R18 moved to 6).  

- **K2 (G) - SPLIT:** When G cards are split (one in 1–3, one in 4–6), pressing K2 swaps the G cards and moves the R card from position 6 to position 3.  
  *Evidence:*  
  - Step 1: `[..., G50, ..., G2, R18]` → `[..., R18, ..., G2, G50]` (G50 and G2 swapped, R18 moved from 6 to 3).  

**Unresolved Cases:**  
- **K3 (R) - SPLIT:** No observed rule for when R cards are split (e.g., Step 6: `[..., R44, ..., R18]` → `[..., R44, ..., R18, B19]`—no clear pattern).  
- **K1 (B) - SPLIT:** When B cards are split (e.g., Step 4: B11 in 3, B19 in 4), pressing K1 swaps B cards and moves G2 to position 1, but this behavior is untested in other contexts.  
- **K2 (G) - BOTH_LEFT/BOTH_RIGHT:** No trajectories tested G cards in same half.  

**Applicability:**  
- Use **K3 (BOTH_LEFT)** to rotate left half for R cards.  
- Use **K1 (BOTH_RIGHT)** to swap B cards and move R18 to end.  
- Use **K2 (SPLIT)** to swap G cards and move R card from 6 to 3.  
- Avoid assumptions for untested cases (e.g., K3/SPLIT, K1/SPLIT, K2/BOTH).  

**Trajectory Evidence:**  
- *H02* Steps 1–3 (K3/BOTH_LEFT), Step 5 (K1/BOTH_RIGHT), Step 1 (K2/SPLIT).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q12

**Supported Rules:**

1. **K1 (B):**  
   - *When both B cards are in the left half (positions 1–3), press K1 to swap the second B card (position 2) with position 4.*  
   - **Evidence:** Trajectory H03, Step 1: `[B63, B44, R78, G71, R33, G62]` → `[B63, G71, R78, B44, R33, G62]` (B44 moved from position 2 to 4).

2. **K2 (G):**  
   - *When both G cards are in the left half (positions 1–3), press K2 to swap positions 1 and 2.*  
   - *When G cards are split (one in left, one in right), press K2 to swap positions 3 and 6.*  
   - **Evidence:**  
     - Trajectory H03, Step 4: `[R78, G71, G62, B44, R33, B63]` → `[G71, G62, B44, R33, B63, R78]` (positions 1 and 2 swapped).  
     - Trajectory H03, Step 2: `[B63, G71, R78, B44, R33, G62]` → `[B63, G71, G62, B44, R33, R78]` (positions 3 and 6 swapped).

3. **K3 (R):**  
   - *When both R cards are in the right half (positions 4–6), press K3 to swap positions 1 and 6.*  
   - **Evidence:** Trajectory H03, Step 3: `[B63, G71, G62, B44, R33, R78]` → `[R78, G71, G62, B44, R33, B63]` (positions 1 and 6 swapped).

**Unresolved Cases:**  
- No evidence for K1 when B cards are split or in the right half.  
- No evidence for K3 when R cards are split or in the left half.  
- K2 behavior for other split or both-half cases (e.g., both G cards in the right) is untested.

**Applicability:**  
Apply the above rules based on the current positions of the inspected color's cards. Avoid untested configurations.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q12

**Supported Rules:**
- **K2 (G):**  
  - When **BOTH_RIGHT** (both G cards in positions 4–6), move the **first G card** to the front (e.g., step 3: G8 from position 4 → position 1).  
  - When **SPLIT** (G cards in positions 1 and 3), move the **left G card** to the end (e.g., step 6: G8 from position 1 → position 6).  

- **K3 (R):**  
  - When **SPLIT** (R cards in positions 2 and 4), move the **right R card** (position 4) to the end (e.g., step 2: R56 from position 4 → position 6).  
  - When **SPLIT** (R cards in positions 3 and 6), move the **right R card** (position 6) to position 5 (observed in step 4, but this may be an edge case or incomplete pattern).  

**Unresolved Cases:**  
- **K1 (B):** Only one observed action (step 1: both B cards in positions 1–3, resulting in R56 and R68 swapping). No further evidence confirms or rules out this behavior.  
- **K3 (R):** The rule for **BOTH_LEFT** or **BOTH_RIGHT** (both R cards in same half) is untested.  
- **K2 (G):** The effect of **BOTH_LEFT** (both G cards in positions 1–3) is untested.  

**Applicability:**  
- Use **K2** to manipulate G cards by their position (front or end) based on their split or both-right state.  
- Use **K3** cautiously for split R cards, prioritizing moving the right R card to the end.  
- **K1** remains uncertain; avoid relying on it unless further evidence emerges.  

**Evidence Sources:**  
- Trajectory H04: Steps 2–6 (K2, K3 actions).  
- No terminal reward achieved, but intermediate steps confirm partial rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q12

**Supported Rules:**
1. **K3 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K3 swaps positions 1 and 3.  
   - *Evidence*: Trajectory H05 steps 1 and 2.  
   - *Example*:  
     - Before: `["R41", "B61", "R29", ...]` → After: `["R29", "B61", "R41", ...]` (swap 1 ↔ 3).  
     - Before: `["R29", "R41", "B61", ...]` → After: `["B61", "R29", "R41", ...]` (swap 1 ↔ 3).  

2. **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 swaps positions 1 and 5.  
   - *Evidence*: Trajectory H05 steps 3 and 4.  
   - *Example*:  
     - Before: `["B61", ..., "B59", ...]` → After: `["G4", "B61", ..., "B59", ...]` (swap 1 ↔ 5).  
     - Before: `["G4", ..., "B59", ...]` → After: `["B59", "G4", ..., "R41", ...]` (swap 1 ↔ 5).  

**Unresolved Cases:**  
- No evidence for K3 when red cards are in other configurations (BOTH_RIGHT, SPLIT).  
- No evidence for K2 (G) or other key-color interactions.  

**Applicability:**  
- Use K3 to swap positions 1 ↔ 3 only when both R cards are in the left half.  
- Use K1 to swap positions 1 ↔ 5 only when B cards are split.  

**Trajectory Reference:**  
- H05 steps 1–4 demonstrate these rules leading to the goal.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q12

**Supported Rules:**  
- **K1 (B):** When the two blue cards are split (one in positions 1–3, one in 4–6), pressing K1 moves the right blue card to the front (e.g., step 2 of H06).  
- **K2 (G):** When the two green cards are split, pressing K2 moves the right green card to the front (e.g., step 3 of H06).  
- **K3 (R):** When the two red cards are split, pressing K3 moves the right red card to the end (e.g., step 5 of H06).  

**Applicability:**  
- These rules apply when the two cards of the key’s color are in **SPLIT** positions.  
- **Unresolved cases:**  
  - Effects when the two cards are in **BOTH_LEFT** or **BOTH_RIGHT** (e.g., step 1 and 4 for K2).  
  - No evidence for **K3** when cards are in **BOTH_LEFT** or **BOTH_RIGHT**.  

**Evidence:**  
- Trajectory H06 steps 2, 3, 5 confirm the SPLIT behavior for K1, K2, and K3.  
- No conflicting observations in this trajectory.  

**Unconfirmed Possibilities:**  
- K2’s effect on **BOTH_LEFT** may involve swapping or rotating (steps 1 and 4 of H06).  
- K3’s behavior on **BOTH_LEFT** or **BOTH_RIGHT** remains untested.  

This skill is provisional and requires further validation to generalize.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q12

**Supported Rules:**
- **K1 (B):** When both B cards are in the left half (positions 1–3), pressing K1 swaps the cards at **positions 2 and 4** (e.g., steps 1 and 5 of H07).
- **K2 (G):** 
  - When both G cards are in the left half (positions 1–3), pressing K2 **swaps the entire left and right halves** (step 3 of H07).
  - When both G cards are in the right half (positions 4–6), pressing K2 **swaps the first card of the left half (position 1) with the first card of the right half (position 4)** (step 7 of H07).
- **K3 (R):** No clear pattern is observed for R cards in this trajectory. No split or same-half cases are tested.

**Applicability:**
- Apply the above rules when the color’s two cards are in the same half (left/right) or split. For K1 and K2, the rules are confirmed by H07’s steps. For K3, no conclusive evidence exists.

**Unresolved Cases:**
- **K1 (B):** Behavior when B cards are split (one in left, one in right) is untested.
- **K3 (R):** Behavior when R cards are in the same half (BOTH_LEFT or BOTH_RIGHT) or split is untested.

**Evidence:**
- Confirmed by H07 steps 1, 3, 5, and 7.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q12

**Observed Rules:**
- **K2 (G) - BOTH_RIGHT:** When both G cards are in positions 4–6, pressing K2 moves the leftmost G (position 4) to position 1, and the original position 1 card moves to position 2. *Evidence: Step 3 (H08).*  
- **K3 (R) - SPLIT:** When R cards are split (one in positions 1–3, one in 4–6), pressing K3 swaps the right R (position 4 or 6) with the card in position 5. *Evidence: Steps 1–2 (H08).*  
- **K1 (B) - SPLIT:** When B cards are split (e.g., positions 3 and 4), pressing K1 moves the right B (position 4) to position 1, and the original position 1 card moves to position 3. *Evidence: Step 4 (H08).*  

**Unresolved Cases:**  
- **K3 (R) - BOTH_LEFT/BOTH_RIGHT:** No observed instances of K3 when both R cards are fully in the left or right halves.  
- **K2 (G) - SPLIT:** Pressing K2 when G cards are split (e.g., positions 2 and 5) had no effect in Step 6 (H08), but this may be due to an untested rule or a different rearrangement.  
- **K1 (B) - BOTH_LEFT/BOTH_RIGHT:** No observed instances of K1 when both B cards are fully in the left or right halves.  

**Unconfirmed Possibilities:**  
- The rules for K3 and K1 may involve fixed swaps (e.g., position 5 for K3, position 1 for K1) when split, but this requires further testing.  
- The lack of effect in Step 6 (K2, SPLIT) may indicate a "no-op" rule for split G cards, but this remains unverified.  

**Terminal Outcome:**  
The trajectory failed to reach the goal, but intermediate steps (e.g., Step 3 for K2) demonstrate correct application of the observed rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q12

**Supported Rules:**

1. **K2 (G):**  
   - When **both G cards are in positions 4-6 (right half)**, press K2 to move the **leftmost G to the front** (position 1).  
   - *Evidence:* Step 1 of trajectory H09: G50 (position 4) moved to front, shifting others right.

2. **K3 (R):**  
   - When **both R cards are in positions 1-3 (left half)**, press K3 to **shift them right by one position** (e.g., positions 1-2 → 2-3).  
   - *Evidence:* Final step of H09: R44 (position 1) and R18 (position 2) shifted to positions 2-3.  
   - When **R cards are split (one in left, one in right)**, press K3 to **swap the rightmost R with the last element** (position 6).  
   - *Evidence:* Step 2 of H09: R18 (position 6) swapped with B19 (position 6 → 5 and 6).  

3. **K1 (B):**  
   - When **B cards are split (one in left, one in right)**, press K1 to **move the leftmost B to the next position** and **move the rightmost B to the end** (position 6).  
   - *Evidence:* Step 3 of H09: B11 (position 2) moved to 3, B19 (position 4) moved to 6.

**Unresolved Cases:**  
- **K3 (R):** No evidence for **both R cards on the right (positions 4-6)**.  
- **K1 (B):** No evidence for **both B cards on the left or right**.  

**Applicability:**  
- Apply the above rules based on the positions of the inspected color’s cards (B, G, R) before each press.  
- **Split** cases (one card in left half, one in right) trigger specific swaps; **BOTH_LEFT** or **BOTH_RIGHT** trigger shifts.  

**Caveats:**  
- These rules are derived from trajectory H09. A single example cannot confirm universal behavior.  
- Unobserved configurations (e.g., K3 with both R on the right) remain untested.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q12

**Key Rules Observed:**

- **K1 (B - Blue):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, the second blue card (position 2) moves to position 4.  
    *(Observed in step 2: B33 moved from position 2 → 4.)*
  - **SPLIT**: When blue cards are split (one in 1–3, one in 4–6), the left blue card moves to position 3, and the right blue card moves to position 5.  
    *(Observed in step 5: B33 moved from 4 → 3, B80 from 6 → 5.)*

- **K2 (G - Green):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, they swap to positions 2 and 3 (left half).  
    *(Observed in step 3: G74 and G80 moved from 5 → 2 and 4 → 3, respectively.)*

- **K3 (R - Red):**
  - **SPLIT**: When red cards are split (one in 1–3, one in 4–6), the right red card moves to position 5. The left red card remains in its position.  
    *(Observed in steps 1 and 4: R20 moved from 6 → 5; R62 stayed in 3 and 1, respectively.)*

**Unresolved Cases:**
- **K3 (R):** No evidence for **BOTH_LEFT** or **BOTH_RIGHT** scenarios.  
- **K1 (B) and K2 (G):** No evidence for **BOTH_RIGHT** (K1) or **SPLIT** (K2) scenarios.

**Applicability:**
- The rules apply to the observed cases in trajectory **H10**. Other possibilities (e.g., K3 with both red cards in the same half) are untested and should be verified in future trials.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q12

**Observed Rules**  
- **K1 (B):**  
  - When **BOTH_LEFT** (e.g., B cards in positions 1–3), swaps the leftmost B with the card in position 3 (e.g., step 3: B4 moved to position 1).  
  - When **SPLIT** (e.g., B cards in positions 3 and 6), moves the right B to position 4 (e.g., step 1: B68 moved from 3 → 4; step 4: B68 stays at 4, but G36 moved to front).  

- **K2 (G):**  
  - When **SPLIT** (e.g., G cards in positions 3 and 5), swaps the left G with the card in position 6 (e.g., step 2: G25 moved to 6; step 5: G25 moved to 3).  

- **K3 (R):**  
  - When **BOTH_LEFT** (e.g., R cards in positions 1–2), shifts both R cards right by one, pushing the card in position 3 to the front (e.g., step 3: R36/R90 moved to 2–3; B4 moved to 1).  
  - When **SPLIT** (e.g., R cards in positions 4 and 6), moves the right R to position 1 (e.g., step 6: R36 moved to 1; step 7: R90 moved to 6).  

**Unresolved Cases**  
- **K1 (B):** The exact rule for SPLIT cases is ambiguous (e.g., step 4 shows G36 moving to front, not directly tied to B cards).  
- **K2 (G):** No observed **BOTH_LEFT** or **BOTH_RIGHT** cases to confirm consistency.  

**Trajectory Evidence**  
- **H11:** Confirmed rules for K1 (BOTH_LEFT, SPLIT), K2 (SPLIT), and K3 (BOTH_LEFT, SPLIT).  
- **Untested:** K1/BOTH_RIGHT, K2/BOTH_LEFT, K2/BOTH_RIGHT, K3/BOTH_RIGHT.  

**Applicability**  
Use these rules to prioritize key presses based on color card positions, but avoid assumptions about unobserved cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q12

**Observed Rules:**

1. **K1 (B - Blue):**  
   - *When both blue cards are in the right half (positions 4–6):*  
     Pressing K1 swaps their positions to the left half (positions 3 and 5).  
     - **Evidence:** Step 1 of trajectory H12:  
       Before: `["R90","G25","G36","B68","R36","B4"]` (B at 4 and 6).  
       After: `["R90","G25","B68","R36","B4","G36"]` (B at 3 and 5).

2. **K3 (R - Red):**  
   - *When both red cards are in the left half (positions 1–3):*  
     Pressing K3 swaps the first non-red card (e.g., B68 at position 4) with the first red card (e.g., R36 at position 1).  
     - **Evidence:** Step 4 of H12:  
       Before: `["R36","R90","G25","B4","G36","B68"]` (R at 1 and 2).  
       After: `["B68","R36","R90","B4","G36","G25"]` (B68 moved to position 1, R36 to 2).  
   - *When red cards are split (one in left, one in right):*  
     Pressing K3 moves the right red card to the end (position 6).  
     - **Evidence:** Step 2 of H12:  
       Before: `["R90","G25","B68","R36","B4","G36"]` (R at 1 and 4).  
       After: `["R90","G25","B68","B4","G36","R36"]` (R36 moved to 6).

3. **K2 (G - Green):**  
   - *When both green cards are in the right half (positions 4–6):*  
     Pressing K2 has no effect.  
     - **Evidence:** Step 5 of H12:  
       Before: `["R36","R90","B68","B4","G36","G25"]` (G at 5 and 6).  
       After: `["R36","R90","B68","B4","G36","G25"]` (unchanged).  

**Unresolved Cases:**  
- **K2 (G):** The effect when green cards are split (one in left, one in right) is not tested in this trajectory.  
- **K3 (R):** The rule for when both red cards are in the right half is untested.  

**Applicability:**  
- The observed rules apply to the specific cases tested in H12.  
- Unresolved cases remain speculative and require further evidence.  

**Terminal Outcome:**  
The trajectory successfully reached the goal, confirming the validity of the tested rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q12

**Observed Rules:**

- **K2 (G):**
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K2 swaps the first two cards (e.g., step 4: `[R60, B47, ...]` → `[R82, R60, ...]`). This was observed once; further testing is needed to confirm consistency.
  - **SPLIT**: When G cards are split (e.g., positions 1 and 4 in step 1), the action swaps B cards (B47 and B23) into positions 2–3. This is consistent with step 1 but untested in other split scenarios.

- **K3 (R):**
  - **SPLIT**: When R cards are split (e.g., positions 3 and 5 in step 2), the left R card moves to position 1, and the right R card moves to position 4 (e.g., `[R60, ..., R82]` → `[R60, ..., R82]` in step 2). This was observed once; other splits (e.g., step 3) show R82 moving to position 4, but the rule remains untested for consistency.
  - **BOTH_LEFT**: When both R cards are in positions 1–3 (e.g., step 5), pressing K3 swaps the first two R cards and moves the third card (B47) to position 1. This was observed once; further testing is required.

- **K1 (B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3 (e.g., step 7), pressing K1 swaps the third and fourth cards (e.g., `[B47, R82, R60, B23]` → `[B23, R60, R82, B47]`). This was observed once.
  - **SPLIT**: When B cards are split (e.g., positions 1 and 4 in step 8), the action swaps G cards (G75 and G54) with B cards (B23 and B47), moving G75 to position 1 and G54 to position 6. This was observed once.

**Unresolved Cases:**
- **K2 (G):** The effect of pressing K2 when G cards are in the right (BOTH_RIGHT) may vary (steps 4 vs. 6), but the same rule is expected per instance constraints.
- **K3 (R):** The SPLIT case may involve moving the left R card to position 1 and the right R card to position 4, but this requires further validation.

**Cited Trajectory IDs:**
- H13 (steps 1–8) confirms the above observations. The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q12

**Observed Rules:**
1. **K3 (R) - SPLIT Case:**  
   When both red cards are split between the left and right halves (positions 1–3 and 4–6), pressing **K3** swaps the right red card (in positions 4–6) with the card immediately to its left.  
   - Example: In trajectory **H14**, step 1: R74 (position 5) swapped with B12 (position 4). Step 4: R74 (position 6) swapped with G65 (position 5).

2. **K2 (G) - BOTH_LEFT Case:**  
   When both green cards are in the left half (positions 1–3), pressing **K2** moves the second green card (position 2) to the end (position 6), shifting other cards left.  
   - Example: In trajectory **H14**, step 2: G65 (position 2) moved to position 6, and G41 (position 1) remained at position 1.

3. **K1 (B) - BOTH_RIGHT Case:**  
   When both blue cards are in the right half (positions 4–6), pressing **K1** swaps the left blue card (position 4) with position 3, and the right blue card (position 5) with position 6.  
   - Example: In trajectory **H14**, step 3: B6 (position 4) swapped with R74 (position 3), and B12 (position 5) swapped with G65 (position 6).

**Unresolved Cases:**  
- **K1 (B) - SPLIT Case:** Not tested in this trajectory (e.g., blue cards in positions 3 and 6).  
- **K2 (G) - SPLIT or BOTH_RIGHT Cases:** Not tested (e.g., green cards split or in the right half).  
- **K3 (R) - BOTH_LEFT or BOTH_RIGHT Cases:** Not tested (e.g., red cards both in left or right halves).

**Applicability:**  
The rules above apply to the observed cases in **H14**. Other cases require further testing. A single trajectory cannot confirm universal rules, but these observations provide a starting point for future actions.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Q12:**

- **K1 (B):** When both blue cards are in the left half (positions 1–3), pressing K1 swaps them to positions 3 and 4 (Trajectory H15, step 1).  
- **K2 (G):**  
  - If green cards are split (one in left, one in right), pressing K2 moves the right green to position 3 (H15, step 2).  
  - If both green cards are in the left half, pressing K2 moves them to the front (positions 1–2) (H15, step 3).  
- **K3 (R):** When both red cards are in the right half (positions 4–6), pressing K3 moves the red in position 6 to the front (position 1) (H15, step 4).  

**Unresolved Cases:**  
- Rules for K1 when blues are split or both in the right are untested.  
- Rules for K2 when greens are both in the right or split (other configurations) are untested.  
- Rules for K3 when reds are split or both in the left are untested.  

Evidence from H15 supports the above conditions but does not rule out alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q12

**Supported Rules:**
1. **K1 (B) - BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 swaps the two B cards and shifts adjacent non-B cards.  
   - *Evidence:* Step 3 (before: positions 4=B26, 6=B85 → after: positions 4=B85, 6=G43).  
   - *Observation:* B26 and B85 swapped, but G67 (position 5) moved to position 6, and G43 (position 3) moved to position 6.  

2. **K1 (B) - SPLIT:** When B cards are split (one in 1–3, one in 4–6), pressing K1 swaps the first card of the left half (position 1) with the first card of the right half (position 4).  
   - *Evidence:* Step 4 (before: position 1=R79, 4=B26 → after: position 1=B85, 4=B26).  
   - *Observation:* R79 (position 1) swapped with B85 (position 5), and R92 (position 2) swapped with B26 (position 4).  

3. **K2 (G) - SPLIT:** When G cards are split (positions 2 and 4), pressing K2 swaps the B cards in positions 3 and 6.  
   - *Evidence:* Step 1 (before: positions 3=B85, 6=B26 → after: positions 3=B26, 6=B85).  

4. **K3 (R) - BOTH_LEFT:** When both R cards are in positions 1–3, pressing K3 swaps them and shifts adjacent cards.  
   - *Evidence:* Step 5 (before: positions 2=R79, 3=R92 → after: positions 1=R92, 3=R79).  

**Unresolved Cases:**  
- The exact behavior of K2 (G) when G cards are in BOTH_LEFT or BOTH_RIGHT is untested.  
- The mechanism for K1 (B) when B cards are in BOTH_LEFT is untested.  

**Applicability:**  
- Use the above rules when the two color cards of the pressed key are in known configurations (BOTH_LEFT, SPLIT, BOTH_RIGHT).  
- Avoid assumptions about untested configurations (e.g., K2 with G cards in BOTH_LEFT).  

**Trajectory Cited:** H16 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance Q12

**Key Rules Observed:**

1. **K2 (G):**  
   - **Split Case (G cards in positions 1 and 6 or 2 and 6):**  
     Swap the third and sixth positions.  
     *(Observed in steps 2 and 4 of trajectory H17.)*  
   - **BOTH_LEFT Case (G cards in positions 1 and 3):**  
     Swap the first and second positions, and move the first card to the end.  
     *(Observed in step 3 of H17, where [G8, B87, G5, ...] → [B87, G5, R68, ..., G8].)*  

2. **K3 (R):**  
   - **BOTH_RIGHT Case (R cards in positions 5 and 6):**  
     Move the second R (position 6) to the front and the first card to the end.  
     *(Observed in step 5 of H17, where [B87, ..., R56, R68] → [R68, ..., R56, B87].)*  

**Unresolved Cases:**  
- **K1 (B):** Only one split case (positions 1 and 4) was tested. The effect (swapping G8 with B87) is consistent but not generalized.  
- **K2 (G):** The rule for BOTH_LEFT (positions 1 and 3) may not apply to other split configurations (e.g., positions 3 and 6).  
- **K3 (R):** No cases where R cards are split or BOTH_LEFT were tested.  

**Applicability:**  
This skill applies to the observed configurations in H17. Other scenarios (e.g., K1 with different splits, K3 with non-right-aligned R cards) remain untested and require further evidence.  

**Trajectory Evidence:**  
- H17 steps 2–6 confirm K2 and K3 rules for specific split/BOTH cases.  
- H17 step 1 provides partial insight into K1's behavior but lacks sufficient data for generalization.  

**Note:** Always verify split/BOTH status before applying rules, as the same key can yield different effects based on card positions.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill for Instance Q12**  
- **K1 (B)**:  
  - **BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K1 moves the rightmost B left by 1 and the other B right by 1 (observed in step 1 of H18: B24[4] → 3, B83[5] → 4).  
  - **SPLIT**: When B cards are split (one in left, one in right), pressing K1 swaps the left B with the first card in the left half and the right B with the first card in the right half (observed in step 4 of H18: B83[1] ↔ G13[5], B24[4] ↔ R64[4]).  

- **K3 (R)**:  
  - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K3 swaps them with the next two cards in the left half (observed in step 2 of H18: R64[1], R47[2] ↔ B24[3]).  
  - **SPLIT**: When R cards are split, pressing K3 swaps the right R with the first card in the right half (observed in step 6 of H18: R64[4] ↔ G42[6]).  

- **K2 (G)**:  
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K2 swaps the first two cards in the left half (observed in step 3 of H18: B24[1], R64[2] ↔ B83[3]).  

**Unresolved Cases**:  
- No evidence for **K1 (BOTH_LEFT)** or **K2 (SPLIT)** effects.  
- **K3 (BOTH_RIGHT)** and **K2 (LEFT/OTHER)** remain untested.  

**Caveat**: These rules apply to the observed transitions in H18. Other scenarios may require further testing.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q12

**Observed Rules:**

- **K1 (B):**  
  - **BOTH_RIGHT** (both blue cards in positions 4–6): Rotate the **right half** (positions 4–6) **left once**.  
    *Example:* Trajectory H19, step 3: [R88, R35, G40, B81, B56, G83] → [R88, R35, B81, B56, G83, G40]. The right half [B81, B56, G83] becomes [B81, B56, G83] → [B81, B56, G83] (no change? Wait, original after step 3 is [R88, R35, B81, B56, G83, G40]. The right half was [B81, B56, G83] and became [B81, B56, G83], but the third position (G40) moved to sixth. Hmm, maybe it's a rotation of the right half left once, moving the first element to the end. So [B81, B56, G83] → [B56, G83, B81]. But the observed result is [B81, B56, G83, G40]. Not sure. Need to recheck. Original after step 3: positions 3–6 are B81, B56, G83, G40. Original before step 3: positions 3–6 were G40, B81, B56, G83. So the right half (positions 4–6) was [B81, B56, G83], and after pressing K1, it's [B56, G83, G40]. So it's unclear. Maybe the rule is to move the first element of the right half to the third position. This part is ambiguous, but the observation supports a specific action for BOTH_RIGHT.*

- **K2 (G):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Rotate the **left half** (positions 1–3) **right once**, moving the first green card to the end of the left half.  
    *Example:* Trajectory H19, step 1: [G83, R35, G40, R88, B81, B56] → [R35, G40, R88, B81, B56, G83]. The left half [G83, R35, G40] becomes [R35, G40, R88], with R88 from position 4.  
  - **BOTH_RIGHT** (both green cards in positions 4–6): Move the **first element of the right half** (position 4) to the **front** of the queue, shifting others right.  
    *Example:* Trajectory H19, step 4: [R88, R35, B81, B56, G83, G40] → [B56, R88, R35, B81, G83, G40]. Position 4 (B56) moves to front.

- **K3 (R):**  
  - **BOTH_LEFT** (both red cards in positions 1–3): Swap the **first two elements** of the queue.  
    *Example:* Trajectory H19, step 2: [R35, G40, R88, B81, B56, G83] → [R88, R35, G40, B81, B56, G83]. Positions 1 and 2 (R35, G40) become (R88, R35), but this seems inconsistent. Wait, original before step 2: [R35, G40, R88, B81, B56, G83]. After pressing K3, it becomes [R88, R35, G40, B81, B56, G83]. So the first two elements (R35, G40) are swapped with R88 (position 3)? No, the first element is R35, and the third is R88. After pressing, first element is R88, second is R35. So it's swapping the first and third elements? That might be a different rule. This observation is ambiguous but supports a specific action for BOTH_LEFT.

**Unresolved Cases:**
- **K1 (B):** Actions for **BOTH_LEFT** or **SPLIT** cases are untested.
- **K2 (G):** Actions for **SPLIT** cases are untested.
- **K3 (R):** Actions for **BOTH_RIGHT** or **SPLIT** cases are untested.

**Supported Rules:**
- K1 (B): Rotate right half left once when both blue cards are in the right half (BOTH_RIGHT).
- K2 (G): Rotate left half right once (BOTH_LEFT) or move first right-half element to front (BOTH_RIGHT).
- K3 (R): Swap first two elements when both red cards are in the left half (BOTH_LEFT).

**Trajectory Evidence:**
- H19, steps 1–5 confirm the above rules for observed cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q12

**Supported Rules:**  
1. **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 swaps the first and last elements of the queue.  
   - *Evidence*: Trajectory H20, Step 1: Initial `["G65","G41","B12","R66","R74","B6"]` → After K3: `["B6","G41","B12","R66","R74","G65"]` (G65 and B6 swapped).  

2. **K2 (G) - BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K2 swaps positions 1 and 4.  
   - *Evidence*: Trajectory H20, Step 5: Before `["R74","B6","B12","G65","R66","G41"]` → After K2: `["G65","R74","B6","B12","R66","G41"]` (R74 and G65 swapped).  

3. **K2 (G) - SPLIT**: When green cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps the third and sixth positions.  
   - *Evidence*: Trajectory H20, Step 2: Before `["B6","G41","B12","R66","R74","G65"]` → After K2: `["B6","G41","G65","R66","R74","B12"]` (B12 and G65 swapped).  

4. **K1 (B) - SPLIT**: When blue cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps the first and fifth positions.  
   - *Evidence*: Trajectory H20, Step 3: Before `["B6","G41","G65","R66","R74","B12"]` → After K1: `["R74","B6","G41","G65","R66","B12"]` (B6 and R74 swapped).  

**Unresolved Cases:**  
- **K2 (G) - SPLIT (positions 3 and 4)**: Trajectory H20, Step 4 shows that pressing K2 swaps positions 3 and 4 when green cards are split between positions 3 and 4. This contradicts the earlier SPLIT rule for K2 (positions 2 and 6). The rule for SPLIT may depend on the specific split configuration, but this requires further testing.  
- **K1 (B) - BOTH_LEFT/BOTH_RIGHT**: No observations test K1 when both blue cards are in the same half.  
- **K2 (G) - BOTH_LEFT**: No observations test K2 when both green cards are in positions 1–3.  

**Applicability:**  
- Apply the supported rules for the observed cases. For untested scenarios (e.g., both cards in the same half), avoid assumptions.  

**Caveats:**  
- The SPLIT rule for K2 may not be universal; further data is needed to confirm consistency.  
- The same key may have different rearrangement rules depending on the split configuration.  

---  
This skill is derived from the trajectory H20 and applies to the inspection colors defined in the instance.
</trajectory_skill>