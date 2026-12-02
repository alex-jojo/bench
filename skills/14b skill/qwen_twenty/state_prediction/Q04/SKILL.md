<trajectory_skill id="H01">


### Provisional Skill for Instance Q04

**Supported Rules:**
- **K3 (B - Blue):**  
  When both blue cards are in the **left half** (positions 1–3), pressing **K3** moves the **rightmost blue card** to the **front** (position 1), and the other blue card shifts to the **end of the left half** (position 3).  
  - *Evidence:* Trajectory **H01**, steps 1–2.  
    - Step 1: `[R59, B54, B18, ...]` → `[B18, R59, B54, ...]` (B18 moves from position 3 to 1; B54 moves to 3).  
    - Step 2: `[B18, R59, B54, ...]` → `[B54, B18, R59, ...]` (B54 moves from position 3 to 1; B18 moves to 2).  

- **K2 (G - Green):**  
  When both green cards are in the **right half** (positions 4–6), pressing **K2** moves the **rightmost green card** to the **front** (position 1), and the other green card shifts to the **end of the right half** (position 5).  
  - *Evidence:* Trajectory **H01**, step 3.  
    - `[..., G23, R53, G93]` → `[G93, ..., G23, ...]` (G93 moves from position 6 to 1; G23 moves to 5).  

**Unresolved Cases:**  
- **K3 (B):** Behavior when blue cards are **split** (one in left, one in right) or both in the **right half**.  
- **K2 (G):** Behavior when green cards are **split** or both in the **left half**.  

**Applicability:**  
- Use the confirmed rules for **K3** (B) and **K2** (G) in states where their target colors are in the left or right halves, respectively.  
- Avoid assumptions about untested cases (e.g., split positions or cross-half scenarios).  

**Note:** The terminal reward in **H01** confirms that these rules, when applied sequentially, can achieve the goal. Further testing is required to validate edge cases.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q04

**Observed Rules:**
1. **K2 (Green):** When both green cards are in the right half (positions 4–6), pressing **K2** moves the rightmost green card to the front (position 1).  
   - *Evidence:* Trajectory H02, Step 1: Initial queue `[R83, B23, R99, G27, B98, G98]` → After K2: `[G98, R83, B23, R99, G27, B98]` (G98, originally at position 6, moves to position 1).

2. **K3 (Blue):** When blue cards are split (one in left half, one in right half), pressing **K3** swaps the right blue card with the green card in position 4.  
   - *Evidence:* Trajectory H02, Step 2: Initial queue `[G98, R83, B23, R99, G27, B98]` → After K3: `[G98, R83, B23, B98, G27, R99]` (B98, originally at position 6, swaps with G27 at position 4).  
   - *Repetition:* Step 4: Same swap occurs (B23 at position 6 swaps with G27 at position 4).

3. **K1 (Red):** When red cards are split (one in left half, one in right half), pressing **K1** swaps the right red card with the blue card in position 3.  
   - *Evidence:* Trajectory H02, Step 3: Initial queue `[G98, R83, B23, B98, G27, R99]` → After K1: `[G98, R83, B98, G27, R99, B23]` (R99, originally at position 6, swaps with B23 at position 3).

**Unresolved Cases:**
- **K2 (Green):** No evidence for actions when greens are in `BOTH_LEFT` or `SPLIT` configurations.
- **K1 (Red):** No evidence for actions when reds are in `BOTH_LEFT` or `BOTH_RIGHT` configurations.
- **K3 (Blue):** No evidence for actions when blues are in `BOTH_LEFT` or `BOTH_RIGHT` configurations.

**Applicability:**  
Use the observed rules for their specific conditions. Avoid assuming they apply to untested cases (e.g., K2 with split greens). Prioritize tested configurations to achieve the goal efficiently.  

**Trajectory Reference:**  
- H02: Steps 1–4 demonstrate the rules above.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q04

**Observed Rules:**

1. **K1 (Red Inspection):**  
   - When both red cards are in the left half (positions 1–3), pressing **K1** reverses the right half (positions 4–6).  
   - *Evidence:* Trajectory H03, step 1:  
     - Before: `[R27, G75, R67, G19, B83, B81]`  
     - After: `[R27, G75, R67, B83, B81, G19]`  
     - Right half `G19, B83, B81` → reversed to `B83, B81, G19`.

2. **K2 (Green Inspection):**  
   - When green cards are **SPLIT** (one in left, one in right), pressing **K2** swaps the right green card with the card in position 3.  
   - *Evidence:* Trajectory H03, steps 2–4:  
     - Step 2: Green in positions 2 (left) and 6 (right). After K2: G19 (position 6) moves to 5, and R67 (position 3) moves to 6.  
     - Step 3: Green in positions 2 (left) and 5 (right). After K2: G19 (position 5) moves to 3, and B83 (position 3) moves to 5.  
     - Step 4: Green in positions 2 (left) and 4 (right). After K2: G19 (position 4) moves to 3, and B81 (position 3) moves to 4.  

**Unresolved Cases:**  
- **K3 (Blue Inspection):** No actions involving K3 are recorded in this trajectory. Its behavior is untested.  
- **K1 (BOTH_RIGHT/SPLIT):** Only one case of K1 with BOTH_LEFT is observed. Effects for BOTH_RIGHT or SPLIT are untested.  
- **K2 (BOTH_LEFT/BOTH_RIGHT):** No cases of K2 with green cards in BOTH_LEFT or BOTH_RIGHT are observed.  

**Applicability:**  
- Use K1 to reverse the right half when both red cards are in the left half.  
- Use K2 to swap the right green card with position 3 when green is split.  

**Unconfirmed Possibilities:**  
- K3’s effect is unknown.  
- K1 and K2 may have additional rules for other card distributions (e.g., K1 with BOTH_RIGHT, K2 with BOTH_LEFT/BOTH_RIGHT).  

**Note:** This skill is derived from the single trajectory H03 and does not guarantee success in other scenarios.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q04

**Supported Rules:**
- **When the two cards of the inspected color are split (one in positions 1-3, one in 4-6), pressing the key moves the right card to the left half (positions 1-3), bringing it closer to the left card.**  
  - **K1 (R):** In step 1, the split reds (positions 1 and 4) → right red (R67) moved to position 3. In step 3, split reds (positions 1 and 6) → right red (R67) moved to position 5 (still in the second half, but closer to the left red).  
  - **K2 (G):** In step 2, split greens (positions 2 and 6) → right green (G19) moved to position 5.  
  - **K3 (B):** In step 4, split blues (positions 3 and 6) → right blue (B83) moved to position 4 (adjacent to the left blue at position 3).  

**Applicability:**  
- This rule applies when the two inspected cards are split. The movement of the right card to the left half is consistent across keys, though the exact position depends on current configuration.  

**Unresolved Cases:**  
- **BOTH_LEFT and BOTH_RIGHT scenarios:** No observations in the trajectory test what happens when the two cards are both in the left or right half.  
- **Consistency of movement:** While the right card is moved leftward in most cases, step 3 (K1) shows the right red moving from position 6 to 5 (still in the second half), which may suggest a more nuanced rule or exception.  

**Trajectory Evidence:**  
- **H04, step 1:** K1 pressed on split R → R67 moved from 4 → 3.  
- **H04, step 2:** K2 pressed on split G → G19 moved from 6 → 5.  
- **H04, step 4:** K3 pressed on split B → B83 moved from 6 → 4.  

**Conclusion:** The key actions prioritize moving the right card of the inspected color toward the left half when split, but further data is needed to confirm rules for non-split states or exact positional shifts.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Key-Color Position Swap Rules for Q04

**Observed Rules:**  
- **K1 (R)**:  
  - When both red cards are in **BOTH_RIGHT** (positions 4–6), **swap positions 1 and 6** (e.g., H05 Step 1 and Step 4).  
  - *Unconfirmed cases*: BOTH_LEFT or SPLIT for R.  

- **K2 (G)**:  
  - When green cards are **SPLIT** (one in left, one in right), **move the right green card to position 1** (e.g., H05 Step 2).  
  - *Unconfirmed cases*: BOTH_LEFT or BOTH_RIGHT for G.  

- **K3 (B)**:  
  - When blue cards are **SPLIT**, **move the left blue card to position 3** and the right blue card to **position 5** (e.g., H05 Step 3).  
  - *Unconfirmed cases*: BOTH_LEFT or BOTH_RIGHT for B.  

**Applicability**:  
- Apply the above rules based on the **inspection color** and the **relative positions** of the two cards of that color.  
- **Unresolved cases**: No evidence for BOTH_LEFT or SPLIT rules for R, G, or B.  

**Evidence**:  
- H05 Steps 1–4 demonstrate the effects for K1 (R), K2 (G), and K3 (B) in specific position cases.  
- No contradictions in the observed transitions.  

**Note**: These rules are provisional and may require further testing for completeness.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q04

**Supported Rules:**
- **K1 (R):** When both red cards are in the left half (positions 1–3), pressing **K1** rotates the right half (positions 4–6) **left by one**.  
  - *Evidence:* Trajectory H06 steps 1 and 2 show the right half [G44, B65, B34] → [B65, B34, G44] → [B34, G44, B65] after two K1 presses.  
- **K2 (G):** When both green cards are in the right half (positions 4–6), pressing **K2** moves the **first green** (position 4) to the front and the **second green** (position 6) to position 5.  
  - *Evidence:* Trajectory H06 step 5: [R82, R18, B34, G5, B65, G44] → [G44, R82, R18, B34, G5, B65].  
- **K3 (B):** When blue cards are split (one in left, one in right), pressing **K3** moves the **right blue** to the end and swaps it with the card in position 4.  
  - *Evidence:* Trajectory H06 step 4: [R82, R18, B34, G44, B65, G5] → [R82, R18, B34, G5, B65, G44].  

**Unresolved Cases:**
- **K1 (R):** Effects when both reds are in the right half (BOTH_RIGHT) or split (SPLIT) are untested.  
- **K2 (G):** Effects when greens are split or both in the left are untested.  
- **K3 (B):** Effects when both blues are in the left or right are untested.  

**Applicability:**  
The rules apply only to the observed configurations in H06. Other scenarios require further testing.  

**Terminal Outcome:**  
The trajectory failed to reach the goal, indicating the rules may not fully align with the target state.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q04

**Observed Rules:**

- **K1 (Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6): Swap the **first and last** elements of the queue.  
  - *Evidence:* Trajectory H07, steps 1 and 3.  

- **K3 (Blue):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3): Swap **positions 1 and 2**.  
    - *Evidence:* Trajectory H07, step 2 (before: `[G25, B59, B49]` → after: `[B49, G25, B59]`).  
  - **SPLIT** (one blue card in positions 1–3, the other in 4–6): Swap **positions 4 and 6**.  
    - *Evidence:* Trajectory H07, steps 5 and 7 (e.g., before: `[G99, R35, B59, G25, R54, B49]` → after: `[G99, R35, B59, B49, R54, G25]`).  

- **K2 (Green):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Swap **positions 2 and 4**.  
    - *Evidence:* Trajectory H07, step 4 (before: `[G99, G25, B59, R35, ...]` → after: `[G99, R35, B59, G25, ...]`).  
  - **SPLIT** (green cards split across halves): *Unobserved in this trajectory.*  

**Unresolved Cases:**  
- **K2 (Green):** No evidence for **SPLIT** or **BOTH_RIGHT** behavior.  
- **K3 (Blue):** No evidence for **BOTH_RIGHT** behavior.  

**Applicability:**  
Use the above rules for their respective cases. Avoid assuming effects for unobserved configurations (e.g., K2 with SPLIT, K3 with BOTH_RIGHT).  

**Trajectory ID:** H07.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q04

**Observed Rules:**
- **K1 (R):**  
  - **BOTH_LEFT** (both R cards in positions 1–3):  
    - Move the B card in position 4 to the end (position 6).  
    - Swap G cards in positions 4 and 5.  
    *(Observed in steps 4 and 6 of trajectory H08.)*  

- **K2 (G):**  
  - **SPLIT** (one G in positions 1–3, one in 4–6):  
    - Swap the two G cards.  
    *(Observed in step 3 of H08, where G93 and G23 swapped positions 3 and 6.)*  

- **K3 (B):**  
  - **SPLIT** (one B in positions 1–3, one in 4–6):  
    - Swap the B card in the right half (position 4) with the G card in the right half (position 5).  
    *(Observed in step 1 of H08, where B18 and G93 swapped positions 4 and 5.)*  

**Unresolved Cases:**  
- **K1 (R):** Effects for **SPLIT** or **BOTH_RIGHT** cases are untested.  
- **K3 (B):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** cases are untested.  
- **K2 (G):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** cases are untested.  

**Notes:**  
- The rules are derived from transitions in H08, where the goal was not reached.  
- The observed behavior for K1 and K3 involves indirect swaps (e.g., B and G cards) when their colors are split.  
- No evidence rules out alternative explanations for untested cases.  

**Applicability:**  
- Apply the observed rules when the key’s assigned color matches the case (BOTH_LEFT/SPLIT/BOTH_RIGHT).  
- Use trajectory H08 as a reference for consistent behavior.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q04

**Observed Rules (Split Case):**  
- **K1 (R):** When both red cards are split (one in positions 1–3, one in 4–6), move the left red to position 6 and the right red to position 4.  
  - *Evidence:* Trajectory H09, Step 1: R35 (pos 3) → pos 6; R54 (pos 5) → pos 4.  
  - *Evidence:* Trajectory H09, Step 4: R54 (pos 3) → pos 6; R35 (pos 5) → pos 4.  

- **K3 (B):** When both blue cards are split, move the right blue to position 1 and the left blue to position 3.  
  - *Evidence:* Trajectory H09, Step 2: B49 (pos 4) → pos 1; B59 (pos 2) → pos 3.  

- **K2 (G):** When both green cards are split, move the right green to position 4 and leave the left green unchanged.  
  - *Evidence:* Trajectory H09, Step 3: G25 (pos 6) → pos 4; G99 (pos 2) remains in pos 2.  

**Unresolved Cases:**  
- **BOTH_LEFT/BOTH_RIGHT:** No evidence in this trajectory for when both cards of the inspected color are in the same half.  
- **Other Key Cases:** No evidence for non-split scenarios (e.g., K1 with both reds in positions 1–3 or 4–6).  

**Action Applicability:**  
- Apply the above rules only when the inspected color cards are split.  
- Avoid assuming these rules apply to untested cases (e.g., non-split configurations).  

**Caveats:**  
- A single trajectory cannot confirm these rules are universal; further testing is required.  
- The observed effects may vary if other configurations are encountered.  

**Trajectory Reference:**  
- Trajectory H09 (steps 1–4) demonstrates the split-case behavior for K1, K2, and K3.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance Q04

**Supported Rules:**
- **Splitting Rule:** Pressing a key when both cards of its inspected color are in the **same half** (BOTH_LEFT or BOTH_RIGHT) will **split** them (move one to the opposite half). This is observed in:
  - **K2 (G)**: Step 1 (BOTH_LEFT → SPLIT), Step 5 (BOTH_RIGHT → SPLIT).
  - **K1 (R)**: Step 8 (BOTH_LEFT → SPLIT).
- **No-Effect Rule:** Pressing a key when the inspected color is **split** (one card in each half) has **no effect**. This is observed in:
  - **K2 (G)**: Step 6 (SPLIT → no change).
  - **K3 (B)**: Step 2 (SPLIT → no change).

**Unresolved Cases:**
- **K1 (R)**: Pressing when both cards are in the left (Step 4) had **no effect**, conflicting with Step 8 (BOTH_LEFT → SPLIT). This suggests the splitting rule may depend on additional factors (e.g., card positions within the half or key-specific behavior).
- **K3 (B)**: Pressing when both cards are in the left (Step 7) had **no effect**, unlike K2’s behavior in Step 1. This implies the splitting rule may not apply uniformly across keys or may require further data.

**Applicability:**
- Use the **Splitting Rule** when both inspected cards are in the same half.
- Avoid pressing keys when the inspected color is split (no effect).
- **Unconfirmed**: Whether the splitting direction (e.g., left→right or right→left) depends on the key or card positions. Further data is needed to resolve this. 

**Trajectory Evidence:**
- **Splitting**: H10 Steps 1, 5, 8.
- **No-Effect**: H10 Steps 2, 6, 7.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q04

**Key Rules:**

- **K1 (R):**  
  - *When both R cards are in the right half (positions 4–6), pressing K1 swaps the rightmost R to the front (position 1) and moves the original first card (position 1) to the end (position 6).*  
  - *Observation:* In trajectory H11, the initial R cards were in positions 4 (R18) and 6 (R82). Pressing K1 moved R82 to position 1 and B65 (originally position 1) to position 6.

- **K2 (G):**  
  - *When both G cards are in the left half (positions 1–3), pressing K2 swaps them to positions 3 and 4.*  
  - *When G cards are split (one in left, one in right), pressing K2 moves the right G to the left half (position 3) and the left G to the end (position 6).*  
  - *Observation:* In H11, pressing K2 on split G cards (positions 3 and 4) moved G44 to position 3 and G5 to position 6. Pressing K2 on split G cards (positions 2 and 5) moved G5 to position 4 and B65 (position 4) to position 3, aligning with the split rule.

- **K3 (B):**  
  - *When both B cards are in the right half (positions 4–6), pressing K3 shifts them to the left half (positions 3 and 4), maintaining their order.*  
  - *Observation:* In H11, B34 (position 5) and B65 (position 6) were moved to positions 3 and 4 after pressing K3.

**Unresolved Cases:**  
- No evidence yet for K1 when R cards are in the left half or split.  
- No evidence for K3 when B cards are in the left half or split.  
- The K2 rule for split G cards in H11 (step 5) involved swapping a B card (B65) with G5, which may indicate an additional edge case or interaction not yet observed.

**Applicability:**  
These rules are supported by trajectory H11's successful execution. They apply to the observed conditions but require further testing for untested scenarios (e.g., K1 with split R cards, K3 with left-half B cards).
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q04

**Observed Rules:**
- **K2 (G):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K2 moves the *first* green card to the front and the *second* to the end, shifting the rest left (e.g., H12 Step 1: G24→1, G17→6).
  - **SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K2 swaps the two non-green cards in the middle (e.g., H12 Step 2: R26 and R48 swapped).
- **K1 (R):**
  - **BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K1 moves the *first* red card to the front and the *second* to position 5, while the first blue card (if in position 1) moves to the end (e.g., H12 Step 5: R48→1, R26→5, B97→6).
  - **SPLIT**: When red cards are split, pressing K1 swaps the red cards and moves the blue card from position 5 to position 3 (e.g., H12 Step 3: R26 and R48 swapped, B97→3).
- **K3 (B):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K3 swaps the first blue card with the first non-blue card (e.g., H12 Step 4: G24 and B10 swapped, B97→1).

**Unresolved Cases:**
- No evidence for K2's effect when green cards are in the left half (BOTH_LEFT) or for K3's effect when blue cards are split.
- K1's behavior when red cards are in the left half (BOTH_LEFT) is untested.

**Applicability:**
- These rules align with the trajectory H12's transitions. They are provisional and require further validation to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q04

**Observed Rules:**
- **K1 (Red):**  
  - **BOTH_RIGHT**: Move the rightmost red to the front (position 1), and the left red stays in position 4.  
  - **SPLIT**: Move the right red (position 4) to position 3.  
  *(Evidence: Trajectory H13, steps 4–5.)*  

- **K2 (Green):**  
  - **BOTH_RIGHT**: Move the rightmost green to the front (position 1), and the left green moves to position 5.  
  *(Evidence: Trajectory H13, step 2.)*  

- **K3 (Blue):**  
  - **BOTH_LEFT**: Move the rightmost blue to the front (position 1), and the left blue moves to position 2.  
  *(Evidence: Trajectory H13, steps 1–3.)*  

**Unresolved Cases:**  
- **K3 (Blue)**: Effects when cards are **SPLIT** (one in left, one in right) are untested.  
- **K2 (Green)**: Effects when cards are **SPLIT** are untested.  

**Applicability:**  
These rules apply to the observed configurations in the successful trajectory H13. They align with the terminal reward of 1, confirming the goal was reached within the budget. Alternative explanations (e.g., different rearrangement rules) are not ruled out by this single trajectory.  

**Caveat:**  
A single example cannot establish universal rules. Further testing is needed to confirm consistency across all configurations.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q04

**Supported Rules:**

- **K1 (Red):**  
  When both red cards are in positions 1–3 (**BOTH_LEFT**), the right half (positions 4–6) is **rotated left once**.  
  *Evidence:* Trajectory H14, Step 1: Initial right half `[G43, B96, B33]` → `[B96, B33, G43]` after K1 press.

- **K3 (Blue):**  
  When both blue cards are in positions 4–6 (**BOTH_RIGHT**), the **right half is modified** by swapping the first blue card into the left half (position 3) and the second blue card into position 5, while the red card from position 2 moves to position 6.  
  *Evidence:* Trajectory H14, Step 2: Blue cards `[B96, B33]` in positions 4–5 → `[B96` in position 3, `B33` in position 5, and `R70` moves to position 6.

  When blue cards are **split** (one in positions 1–3, one in 4–6), the **right half is reversed**.  
  *Evidence:* Trajectory H14, Step 3: Right half `[B33, G43, R70]` → `[R70, G43, B33]` after K3 press.

**Unresolved Cases:**
- **K1 (Red) with SPLIT** (e.g., red cards in positions 1 and 4): The effect on the queue is not fully determined (only one example). The right half changes unpredictably, and further data is needed to confirm a pattern.
- **K2 (Green):** No actions involving K2 are recorded in this trajectory, so its behavior remains untested.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q04

**Observed Rules:**

- **K1 (R):**  
  - *BOTH_RIGHT* (both R cards in positions 4–6): Swap **positions 1 and 6**.  
    - *Evidence*: Step 3 (before: [B4, G39, G7, R55, R57, B24] → after: [B24, G39, G7, R55, R57, B4]), Step 5 (before: [B24, G39, G7, B4, R57, R55] → after: [R55, G39, B4, R57, B24, G7]).  
  - *SPLIT* (R cards in both halves): Unconfirmed behavior (Step 6: no change, but this may be an edge case or require more data).  

- **K2 (G):**  
  - *SPLIT* (one G in positions 1–3, one in 4–6): Swap **positions 3 and 4**.  
    - *Evidence*: Step 1 (before: [B4, G39, R55, G7, B24, R57] → after: [B4, G39, G7, B24, R57, R55]).  

- **K3 (B):**  
  - *SPLIT* (one B in positions 1–3, one in 4–6):  
    - If the right B is in **position 4**, swap **positions 4 and 6**.  
      - *Evidence*: Step 2 (before: [B4, G39, G7, B24, R57, R55] → after: [B4, G39, G7, R55, R57, B24]).  
    - If the right B is in **position 6**, swap **positions 1 and 6**.  
      - *Evidence*: Step 3 (before: [B4, G39, G7, R55, R57, B24] → after: [B24, G39, G7, R55, R57, B4]).  
  - *BOTH_RIGHT* or *BOTH_LEFT*: Unconfirmed (no observed steps with this condition).  

**Unresolved Cases:**  
- K1 (R) with *SPLIT* (e.g., R cards in positions 1 and 5).  
- K3 (B) with *BOTH_LEFT* or *BOTH_RIGHT*.  
- K2 (G) with *BOTH_LEFT* or *BOTH_RIGHT*.  

**Trajectory IDs Cited:** H15 (steps 1–6).  

**Conclusion:** Apply the confirmed rules for *BOTH_RIGHT* (K1), *SPLIT* (K2, K3), and note untested conditions.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q04

**Supported Rules:**

1. **K1 (R) - BOTH_LEFT:**  
   When both red cards are in positions 1–3, pressing K1 swaps the **first and third elements** of the right half (positions 4–6).  
   - *Evidence:* Trajectory H16, step 2:  
     Before: `["R83","B23","R99","B98","G98","G27"]` → After: `["R83","B23","R99","G98","G27","B98"]`  
     (Swapped positions 4 and 6: `B98` ↔ `G27`).

2. **K2 (G) - SPLIT:**  
   When green cards are split (one in left, one in right), pressing K2 moves the **left green card to the end of the queue** and the **right green card to position 5**.  
   - *Evidence:* Trajectory H16, step 1:  
     Before: `["R83","B23","G27","R99","B98","G98"]` → After: `["R83","B23","R99","B98","G98","G27"]`  
     (Moved `G27` from position 3 to 6 and `G98` from 6 to 5).

3. **K3 (B) - SPLIT:**  
   When blue cards are split, pressing K3 moves the **right blue card to position 4** and swaps the **two green cards** in the right half.  
   - *Evidence:* Trajectory H16, step 3:  
     Before: `["R83","B23","R99","G98","G27","B98"]` → After: `["R83","B23","R99","B98","G27","G98"]`  
     (Moved `B98` from position 6 to 4 and swapped `G98` ↔ `G27` in positions 5 and 6).

**Unresolved Cases:**  
- No evidence for K1 when R cards are in BOTH_RIGHT or SPLIT.  
- No evidence for K2 when G cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 when B cards are BOTH_LEFT or BOTH_RIGHT.  

**Note:** These rules are provisional and based on the observed trajectory. They may not apply universally without further testing.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q04

**Supported Rules:**

1. **K1 (R color):**
   - **SPLIT (one R in left half, one in right):** Swaps the two R cards to positions 4 and 6.  
     *Observed in H17 step 1: R98 (pos 3) → pos 6; R21 (pos 5) → pos 4.*
   - **BOTH_RIGHT (both R cards in right half):** Swaps the first and last elements of the queue.  
     *Observed in H17 step 5: G40 (pos 1) ↔ B42 (pos 6).*

2. **K2 (G color):**
   - **BOTH_LEFT (both G cards in left half):** Swaps positions 2 and 4.  
     *Observed in H17 step 2: B58 (pos 2) ↔ R21 (pos 4).*

3. **K3 (B color):**
   - **BOTH_LEFT (both B cards in left half):** Swaps positions 1 and 2.  
     *Observed in H17 step 6: B42 (pos 1) ↔ B58 (pos 3) → but only positions 1 and 2 swapped.*
   - **SPLIT (one B in left, one in right):** Swaps positions 4 and 6.  
     *Observed in H17 step 4: B42 (pos 6) ↔ R21 (pos 4).*
   - **BOTH_RIGHT (both B cards in right half):** Unclear; no consistent rule identified.  
     *H17 step 3 shows a shift in middle elements but lacks sufficient data to confirm a pattern.*

**Unresolved Cases:**
- **K3 (B color) when BOTH_RIGHT:** No definitive rule established. The observed shift in H17 step 3 may involve a different mechanism (e.g., rotating positions 2–6), but this remains untested.

**Applicability:**
- Use the above rules for the tested scenarios. Avoid assuming rules for untested cases (e.g., K3 with BOTH_RIGHT).  

**Citations:**
- H17 steps 1, 2, 4, 5, 6 for observed effects.  
- No terminal reward achieved, but intermediate steps confirm partial rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q04

**Supported Rules:**
- **K1 (R):**  
  - *BOTH_LEFT*: When both R cards are in positions 1–3, pressing K1 swaps the rightmost card in the right half (position 6) with the leftmost card in the right half (position 4). Example: Trajectory H18, step 4: `[B4, R55, R57, B24, G39, G7]` → `[B4, R55, R57, G39, G7, B24]`.  
  - *SPLIT*: When R cards are split (one in left, one in right), pressing K1 swaps the right R card with the left G card. Example: Trajectory H18, step 3: `[B4, R55, G7, R57, B24, G39]` → `[B4, R55, R57, B24, G39, G7]`.  

- **K2 (G):**  
  - *BOTH_LEFT*: When both G cards are in positions 1–3, pressing K2 swaps the first G with the first R in the right half. Example: Trajectory H18, step 1: `[B4, G39, G7, R55, B24, R57]` → `[B4, R55, G7, G39, B24, R57]`.  

- **K3 (B):**  
  - *SPLIT*: When B cards are split (one in left, one in right), pressing K3 swaps the rightmost non-B card in the right half with the rightmost G card. Example: Trajectory H18, step 2: `[B4, R55, G7, G39, B24, R57]` → `[B4, R55, G7, R57, B24, G39]`.  

**Unresolved Cases:**  
- Effects of K1 when both R cards are in the right half (BOTH_RIGHT).  
- Effects of K2 when both G cards are in the right half or split.  
- Effects of K3 when both B cards are in the left or right half.  

**Cited Trajectory:** H18.  
**Note:** These rules are derived from a single trajectory and may not generalize without further testing.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q04

**Key Actions and Observed Effects:**

1. **K1 (Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Swaps the first non-red card in the right half (positions 4–6) with the last position (position 6).  
     *Example:* In step 5, red cards were in positions 1 and 2. Pressing K1 swapped G46 (position 4) with B88 (position 6).
   - **SPLIT (one red in left, one in right):** Moves the left red to position 1 and the right red to position 6.  
     *Example:* In step 3, red cards were in positions 3 (left) and 5 (right). Pressing K1 moved R44 to position 1 and R58 to position 6.

2. **K2 (Green):**
   - **SPLIT (one green in left, one in right):** Moves the right green to position 3 (left half) and swaps the card previously in position 3 to position 6.  
     *Example:* In step 2, green cards were in positions 2 (left) and 4 (right). Pressing K2 moved G29 to position 3 and R44 (position 3) to position 6.
   - **BOTH_LEFT (both green in positions 1–3):** Swaps the first non-green in the right half (position 4) with position 2.  
     *Example:* In step 4, green cards were in positions 2 and 3. Pressing K2 swapped G46 (position 2) with R58 (position 4).

3. **K3 (Blue):**
   - **SPLIT (one blue in left, one in right):** Moves the right blue to position 6 (end).  
     *Example:* In step 1, blue cards were in positions 1 (left) and 4 (right). Pressing K3 moved B27 to position 6.
   - **BOTH_RIGHT (both blue in positions 4–6):** Swaps the first non-blue in the left half (position 1) with position 3.  
     *Example:* In step 6, blue cards were in positions 4 and 5. Pressing K3 moved G29 (position 3) to position 2 and B27 (position 4) to position 3.

**Unresolved Cases:**
- **K1 (BOTH_RIGHT):** No observed case where both red cards are in the right half.
- **K2 (BOTH_RIGHT):** No observed case where both green cards are in the right half.
- **K3 (BOTH_LEFT):** No observed case where both blue cards are in the left half.

**Applicability:**  
These rules apply to the observed cases in trajectory **H19**. Other scenarios (e.g., K1 with both red in the right, K2 with both green in the right, or K3 with both blue in the left) are untested and may follow different rules.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q04

**Key Rules Observed:**

- **K2 (inspects G):**
  - **BOTH_LEFT**: When both G cards are in positions 1–3, swap positions 2 and 4.  
    *(Observed in step 3: [G15, B79, G12, R79, R42, B35] → [G15, R79, G12, B79, R42, B35])*  
  - **SPLIT**: When one G is in positions 1–3 and the other in 4–6, move the right G to position 3 and the card at position 3 to position 6.  
    *(Observed in step 2: [B79, B35, G15, G12, ...] → [G15, B79, G12, ...] with B35 moving to position 6)*

- **K3 (inspects B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3, swap position 1 with position 3.  
    *(Observed in step 1: [B79, B35, G15, ...] → [G15, B79, B35, ...])*  
  - **BOTH_RIGHT**: When both B cards are in positions 4–6, swap positions 3 and 4, and positions 5 and 6.  
    *(Observed in step 4: [B79, R79, B35, ...] → [B79, R79, B35, ...] with adjustments in positions 3–6)*  
  - **SPLIT**: When B cards are split between halves, **no observable effect**.  
    *(Observed in step 5: Pressing K3 left the queue unchanged.)*

**Unresolved Cases:**  
- The **SPLIT** case for K3 (B cards in both halves) is untested beyond this trajectory. The lack of change may indicate a rule (no action), but further evidence is needed to confirm.  
- The **BOTH_LEFT** rule for K3 (B cards in left half) and **BOTH_RIGHT** rule for K3 (B cards in right half) are supported by observations but not yet proven to be universal.  

**Applicability:**  
Use the above rules for K2 and K3 based on the positions of their inspected colors. Avoid assumptions about untested cases (e.g., K3 on SPLIT B).  

**Trajectory Evidence:**  
- **H20** (steps 1–5) confirms the rules for K2 (BOTH_LEFT/SPLIT) and K3 (BOTH_LEFT/BOTH_RIGHT).  
- The terminal reward of 0 indicates the goal was not reached within the budget, but intermediate steps align with the derived rules.
</trajectory_skill>