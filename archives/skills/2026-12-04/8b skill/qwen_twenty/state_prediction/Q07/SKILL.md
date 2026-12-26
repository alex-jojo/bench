<trajectory_skill id="H01">


```markdown
## Provisional Skill: Color-Based Rearrangement Rules

### Supported Rules
- **K1 (Blue)**:
  - **BOTH_LEFT** → Move cards to **SPLIT** (one in left, one in right).
  - **SPLIT** → Move cards to **BOTH_RIGHT**.
  - **BOTH_RIGHT** → No change (untested; observed no effect in trajectory).
- **K2 (Red)**:
  - **BOTH_RIGHT** → Move left card to **LEFT_HALF** (e.g., position 5 → 4).
  - **BOTH_LEFT** → No change (untested; observed no effect in trajectory).
- **K3 (Green)**:
  - **SPLIT** → Move right card to **LEFT_HALF** (e.g., position 6 → 3).
  - **BOTH_RIGHT** → No change (untested; observed no effect in trajectory).

### Applicability
- Rules apply based on the **positions of the color's cards** before the key press.
- **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** are determined by the initial queue state.
- The same key and case use **consistent rearrangement rules** (e.g., K1's BOTH_LEFT always triggers SPLIT).

### Unresolved Cases
- **K1 in SPLIT** (other configurations): Untested (e.g., cards in positions 2 and 5).
- **K2 in SPLIT**: Untested (e.g., cards in positions 2 and 5).
- **K3 in SPLIT** (other configurations): Untested (e.g., cards in positions 2 and 5).

### Observations
- Trajectory H01 (steps 1–8) confirms the rules for **K1 (BOTH_LEFT → SPLIT)**, **K3 (SPLIT → LEFT_HALF)**, and **K2 (BOTH_RIGHT → LEFT_HALF)**.
- No evidence of **BOTH_LEFT** or **BOTH_RIGHT** effects for K1, K2, or K3 beyond the tested cases.
- The terminal reward (0) indicates the goal was not achieved within the budget, but the skill focuses on **observed transitions** rather than the final outcome.
```
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Blue):**
   - **BOTH_LEFT (cards in positions 1–3):** Pressing K1 swaps the two blue cards with the third and fourth positions.  
     *Example:* In step 3, blue cards (positions 1 and 3) moved to positions 2 and 4.  
   - **SPLIT (cards in positions 2–4):** Pressing K1 swaps the two blue cards with the third and fifth positions.  
     *Example:* In step 5, blue cards (positions 3 and 4) moved to positions 3 and 4 (no change), but earlier steps suggest this rule may not fully apply.  

2. **K2 (Red):**
   - **SPLIT (cards in positions 2–4):** Pressing K2 swaps the two red cards with the first and fifth positions.  
     *Example:* In step 1, red cards (positions 2 and 4) moved to positions 1 and 5.  

3. **K3 (Green):**
   - **SPLIT (cards in positions 2–4):** Pressing K3 swaps the two green cards with the third and sixth positions.  
     *Example:* In step 2, green cards (positions 2 and 4) moved to positions 3 and 6.  

**Applicability:**  
These rules apply based on the observed trajectory (H02). They are consistent with the steps taken to reach the goal within the budget.  

**Unresolved Cases:**  
- **BOTH_RIGHT (cards in positions 4–6):** No examples exist in the trajectory to determine the rule for this case.  
- **Generalization:** The rules may not apply universally; further testing is required.  

**Evidence:**  
- Steps 1–6 demonstrate the effects of K1, K2, and K3 under split cases.  
- The terminal reward (1) confirms the sequence of actions led to the goal.  

**Caveats:**  
- The rules are provisional and derived from a single trajectory.  
- Other scenarios (e.g., BOTH_LEFT for K3) may require additional observations.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Card Rearrangement via Key Presses Based on Color Positioning

**Supported Rules:**
1. **K1 (Blue, B)**:
   - **SPLIT Case (one card in left half, one in right half)**: Moves both B cards to the **right half**.  
     *Example*: In trajectory H03, pressing K1 when B24 (position 3) and B8 (position 6) were split (SPLIT) resulted in both B cards being in the right half (positions 5 and 6).  
   - **Unresolved**: No evidence for other cases (BOTH_LEFT/BOTH_RIGHT) for K1.

2. **K3 (Green, G)**:
   - **BOTH_LEFT Case (both cards in left half)**: Moves both G cards to the **right half**.  
     *Example*: In trajectory H03, pressing K3 when G59 (position 1) and G79 (position 2) were in the left half (BOTH_LEFT) resulted in both G cards being in the right half (positions 6 and 5).  
   - **Unresolved**: No evidence for other cases (BOTH_RIGHT/SPLIT) for K3.

3. **K2 (Red, R)**:
   - **BOTH_LEFT Case (both cards in left half)**: Swaps the two R cards with cards in the **right half**.  
     *Example*: In trajectory H03, pressing K2 when R51 (position 2) and R17 (position 3) were in the left half (BOTH_LEFT) resulted in R51 and R17 remaining in the left half but with B24 (a non-R card) moved to the front.  
     *Note*: The exact mechanism (e.g., swapping with specific cards) remains unclear and requires further testing.

**Unresolved Cases:**
- **K2 in BOTH_RIGHT/SPLIT**: No observations to determine the effect.
- **K1 in BOTH_LEFT/BOTH_RIGHT**: No observations to determine the effect.
- **K3 in BOTH_RIGHT/SPLIT**: No observations to determine the effect.

**Terminal Outcome**:  
The trajectory failed to reach the goal within the budget (reward 0). However, individual steps (e.g., K1 in SPLIT, K3 in BOTH_LEFT) followed the observed rules. The skill assumes the rules apply consistently but may require refinement for untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Color-Specific Rearrangement Rules

**Supported Rules:**
1. **BOTH_RIGHT (Color R):** Pressing **K2** swaps the two R cards from positions 4-6 to positions 3-5.  
   - *Example:* Initial R cards at positions 4 and 6 → after K2, they move to 3 and 5.  
   - *Applicability:* When both R cards are in the right half (positions 4-6).  

2. **SPLIT (Color B):** Pressing **K1** moves the right B card to the left half, swapping it with the card in position 3.  
   - *Example:* B cards at positions 1 and 4 → after K1, the B at position 4 moves to 3.  
   - *Applicability:* When one B card is in the left half (positions 1-3) and the other in the right half (positions 4-6).  

3. **SPLIT (Color G):** Pressing **K3** moves the right G card to the left half, swapping it with the card in position 3.  
   - *Example:* G cards at positions 2 and 6 → after K3, the G at position 6 moves to 3.  
   - *Applicability:* When one G card is in the left half (positions 1-3) and the other in the right half (positions 4-6).  

**Unresolved Cases:**  
- **BOTH_LEFT (Color R):** No evidence provided for this scenario.  
- **SPLIT (Other Color Combinations:** For example, if a color has one card in the left half and the other in the right, but not B or G.  
- **BOTH_LEFT (Other Colors):** Untested.  

**Evidence Basis:**  
- Trajectory **H04** demonstrates the effects of K1, K2, and K3 under BOTH_RIGHT and SPLIT conditions.  
- The terminal reward confirms the goal state is achieved via these rules.  

**Caveats:**  
- Rules assume consistent rearrangement logic for each color.  
- Unobserved cases (e.g., BOTH_LEFT for R or G) may behave differently.  

**Applicability:**  
Use these rules when the color of the key (K1: B, K2: R, K3: G) matches the target color, and the card positions fall into the specified cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q07

**Supported Rules:**
1. **K3 (G) - BOTH_LEFT**:  
   - *Applicability*: When both G cards are in positions 1–3 (left half).  
   - *Effect*: Pressing K3 moves both G cards to the front (positions 1 and 2), pushing other cards to the right.  
   - *Example*: Trajectory `H05` (Step 1): Initial queue `["R81","G40","G72","B75","B87","R22"]` → After K3: `["G40","G72","B75","B87","R22","R81"]`.  

2. **K1 (B) - SPLIT**:  
   - *Applicability*: When one B card is in the left half (positions 1–3) and one in the right half (positions 4–6).  
   - *Effect*: Pressing K1 swaps the left B card to the end and the right B card to the left.  
   - *Example*: Trajectory `H05` (Step 2): Initial queue `["G40","G72","B75","B87","R22","R81"]` → After K1: `["G40","G72","B87","R22","R81","B75"]`.  

3. **K2 (R) - BOTH_RIGHT**:  
   - *Applicability*: When both R cards are in positions 4–6 (right half).  
   - *Effect*: Pressing K2 moves both R cards to the left half (positions 3 and 4).  
   - *Example*: Trajectory `H05` (Step 3): Initial queue `["G40","G72","B87","R22","R81","B75"]` → After K2: `["G40","B87","R22","R81","B75","G72"]`.  

4. **K2 (R) - SPLIT**:  
   - *Applicability*: When one R card is in the left half (positions 1–3) and one in the right half (positions 4–6).  
   - *Effect*: Pressing K2 moves the left R card to the right half (position 4–5) and the right R card to the left half (position 3–4).  
   - *Example*: Trajectory `H05` (Step 4): Initial queue `["G40","B87","R22","R81","B75","G72"]` → After K2: `["B75","G40","B87","R22","R81","G72"]` (goal state).  

**Unresolved Cases:**  
- **K1 (B) - BOTH_LEFT or BOTH_RIGHT**: No observations in the trajectory.  
- **K3 (G) - BOTH_RIGHT**: No observations in the trajectory.  
- **K2 (R) - BOTH_LEFT**: No observations in the trajectory.  

**Key Observations:**  
- The terminal reward (`reward: 1`) confirms the sequence of key presses achieved the goal state within the budget.  
- Each key press’s effect is consistent with the observed cases, but untested scenarios (e.g., K1 in BOTH_LEFT) may yield different outcomes.  

**Caveats:**  
- A single example (e.g., `H05`) cannot establish rules for all possible configurations.  
- Alternative explanations for untested cases (e.g., K3 in BOTH_RIGHT) are possible but not ruled out by this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Card Rearrangement Rules Based on Key and Position Configuration

**Supported Rules:**
1. **K1 (Blue):**  
   - **Split Configuration (one card in first half, one in second):** Move the right card (from the second half) to the end of the first half.  
   - *Example:* In trajectory `H06`, pressing K1 when B cards were at positions 1 (B41) and 4 (B57) moved B57 from position 4 to 3, leaving B41 at 1.  

2. **K2 (Red) and K3 (Green):**  
   - **Split Configuration:** Swap the two cards.  
   - *Examples:*  
     - Pressing K3 (G) when G cards were at positions 3 (G22) and 6 (G77) swapped them to positions 3 (G77) and 6 (G22).  
     - Pressing K2 (R) when R cards were at positions 2 (R77) and 4 (R30) swapped them to positions 3 (R77) and 5 (R30).  

**Unresolved Cases:**  
- **Both Left/Both Right Configurations:** No evidence is provided to determine the rearrangement rules for these cases. The observed steps only involve split configurations.  
- **Key-Specific Variations:** While K1 follows a distinct rule for splits, K2 and K3 share a swap rule. Further testing would clarify if other keys have unique behaviors.  

**Citations:**  
- Trajectory `H06` steps 1–4 demonstrate the rules for split configurations.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but the rules are based on observed transitions, not the final outcome.  

**Applicability:**  
These rules are valid for the given instance and trajectory. They describe the consistent behavior of keys under split configurations, as observed in the provided data. Alternative explanations (e.g., different rules for other configurations) remain untested.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill:  
**Key Press Rules for Split Cases**  
- **K1 (B)**: When the two B cards are split (one in left half, one in right half), the **right B card moves to the left half**.  
- **K2 (R)**: When the two R cards are split, the **left R card moves to the right half**.  

**Applicability**:  
- These rules apply only when the color's cards are in a **split** configuration (one in left half, one in right half).  
- **Unresolved Cases**:  
  - If both cards are in the same half (BOTH_LEFT or BOTH_RIGHT), the effect is unspecified in this trajectory.  
  - The terminal reward (0) indicates the goal was not reached within the budget, but this does not confirm or refute the rules for non-split cases.  

**Evidence**:  
- **Trajectory H07** shows K1 (B) and K2 (R) actions resolving split configurations as described. For example, pressing K1 on split B cards (positions 1 and 4) moved B13 (right B) to position 3 (left half). Similarly, pressing K2 on split R cards (positions 2 and 6) moved R50 (left R) to position 3 (right half).  
- **Untested Possibility**: Rules for BOTH_LEFT/BOTH_RIGHT configurations remain unverified.  

**Notes**:  
- The skill does not address cases where both cards are in the same half.  
- The terminal reward (0) does not invalidate these rules but highlights the need for further exploration.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Color-based Rearrangement via Key Presses  
**Applicability**:  
- **K1 (Blue)**:  
  - **Both_LEFT**: Move both cards to the front (positions 1–2).  
  - **Both_RIGHT**: Move one card to the left half (position 2), leaving the other in the right.  
  - **SPLIT**: Swap positions (e.g., move one card to the left half and the other to the right).  
- **K2 (Red)**:  
  - **Both_LEFT**: Move one card to the right half (position 4–6), swapping positions.  
  - **Both_RIGHT**: Move both cards to the left half (positions 1–3).  
  - **SPLIT**: Swap positions (e.g., move one card to the left half and the other to the right).  
- **K3 (Green)**:  
  - **Both_LEFT**: Move one card to the right half (position 6), swapping positions.  
  - **Both_RIGHT**: Move both cards to the left half (positions 1–2).  
  - **SPLIT**: Move one card to the front (position 1) and the other to the back (position 6).  

**Unresolved Cases**:  
- **K1 (Blue)**: When both cards are in the left half, the observed effect in step 1 (move to front) differs from step 5 (swap positions). This suggests variability in the rule for **Both_LEFT**, requiring further evidence.  
- **K2 (Red)**: The effect in step 4 (split → both in right half) contradicts the hypothesis of a strict swap, indicating potential ambiguity in **SPLIT** cases.  

**Evidence**:  
- Trajectory **H08** confirms that key presses alter positions based on color and half placement, with **K3** consistently moving Green cards to the front or back depending on their initial placement.  
- The terminal reward of **0** indicates the sequence did not reach the goal, but intermediate steps validate the observed rearrangement rules.  

**Caveats**:  
- The skill assumes fixed rules for each key and case, but **untested possibilities** (e.g., **K1** in **Both_LEFT** consistently swapping vs. moving) may exist.  
- The **SPLIT** case for **K3** (step 5) moves one card to the front and the other to the back, which is distinct from other keys' behavior.  

This skill is applicable for future tasks in the same instance but requires validation against additional trajectories to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Color-Specific Rearrangement via Split/Unified Cases  
**Rules:**  
- **When both cards of the color are split (one in each half):** Pressing the key swaps the left card with the right card of the same color.  
- **When both cards are in the same half:** Pressing the key swaps the two cards with the two cards of the same color in the opposite half.  
- **Unresolved:** If the cards are in positions that do not align with these cases (e.g., overlapping swaps or ambiguous states), further observations are needed.  

**Applicability:**  
- **K1 (B):** In step 2, the two B cards were split (positions 3 and 5). Pressing K1 swapped them with the G cards in positions 2 and 4 (observed in step 2).  
- **K3 (G):** In step 1, the two G cards were split (positions 2 and 4). Pressing K3 swapped them with the B cards in positions 5 and 6 (observed in step 1).  
- **K2 (R):** In step 3, the two R cards were split (positions 1 and 3). Pressing K2 swapped them with the B cards in positions 5 and 6 (observed in step 3).  

**Unresolved Cases:**  
- The rule assumes no overlapping or ambiguous states (e.g., when cards are in positions that don't fit the split/unified categories). Further testing is required.  

**Citations:**  
- Trajectory H09: Steps 1–5 demonstrate consistent application of the split/unified rules. The terminal reward (reward:1) confirms the rule's effectiveness in achieving the goal.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Card Rearrangement Rules for K1, K2, and K3

**Supported Rules:**
- **K1 (B) - BOTH_LEFT**: Shift both cards to the right by one position.  
  *Observed in Trajectory H10, Steps 2 and 3.*  
  - *Before*: B cards at positions 1–2 → *After*: shifted to 2–3.  
  - *Before*: B cards at positions 2–3 → *After*: shifted to 3–4.  

- **K2 (R) - SPLIT**: Move the left card to the right half (positions 4–6).  
  *Observed in Trajectory H10, Steps 1 and 6.*  
  - *Before*: R cards split (e.g., positions 3 and 6) → *After*: left card (position 3) moves to position 4.  
  - *Before*: R cards split (positions 3 and 4) → *After*: left card (position 3) moves to position 5.  

- **K3 (G) - SPLIT**: No change.  
  *Observed in Trajectory H10, Step 4.*  
  - *Before*: G cards split (positions 1 and 5) → *After*: queue remains unchanged.  

**Unresolved Cases:**  
- **K1 (B) - BOTH_RIGHT**: Unclear effect (e.g., Step 5, where B cards at positions 4–6 shifted to 2–6).  
- **K2 (R) - BOTH_LEFT or BOTH_RIGHT**: No observed examples.  
- **K3 (G) - BOTH_LEFT/BOTH_RIGHT**: No observed examples.  

**Applicability:**  
These rules apply to the observed cases in Trajectory H10. Other scenarios require further testing.  

**Note:** The terminal reward of 0 indicates the goal was not achieved within the budget, but the recorded steps provide evidence of key effects.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
## Skill: Color-based Rearrangement Rules for K1 and K2

**Supported Rules:**
- **K1 (Blue):** When both Blue cards are in the right half (positions 4–6), the left Blue card is moved to the left half (position 2), while the right Blue card remains in its original position.  
  *Example:* Trajectory H11, step 1: Blue cards at positions 4 (B36) and 6 (B99) → B36 moves to position 2, B99 stays at 6.  

- **K2 (Red):** When both Red cards are in the left half (positions 1–3), they are swapped to the right half (positions 4–5).  
  *Example:* Trajectory H11, step 4: Red cards at positions 1 (R68) and 3 (R35) → R68 moves to position 4, R35 moves to position 5.  

**Unresolved Cases:**  
- **K1 (Blue):** Behavior when both Blue cards are in the left half (BOTH_LEFT) or split (SPLIT) is untested.  
- **K2 (Red):** Rules for SPLIT or BOTH_RIGHT scenarios (e.g., step 2, step 5) are not confirmed.  
- **K3 (Green):** No observations in this trajectory; its behavior remains unknown.  

**Applicability:**  
These rules apply specifically to the observed conditions in trajectory H11. Other cases (e.g., different color distributions or key presses) require further testing.  
```
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill: Card Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
1. **K1 (Blue):**  
   - **BOTH_LEFT** → **SPLIT**  
     *Observed in H12: Blue cards initially at positions 1 and 3 (BOTH_LEFT) were split to positions 2 and 4 (SPLIT).*  

2. **K2 (Red):**  
   - **BOTH_LEFT** → **SPLIT**  
     *Observed in H12: Red cards at positions 1 and 3 (BOTH_LEFT) were split to positions 3 and 5 (SPLIT).*  
   - **SPLIT** → **SPLIT** (untested pattern)  
     *Unresolved: Pressing K2 on split positions (e.g., 3 and 5) resulted in further splits (e.g., positions 1 and 4), but the exact rearrangement logic is not confirmed.*  

3. **K3 (Green):**  
   - **BOTH_RIGHT** → **BOTH_RIGHT** (ambiguous)  
     *Observed in H12: Green cards at positions 5 and 6 (BOTH_RIGHT) were moved to positions 4 and 5 (still BOTH_RIGHT), but the rule is unclear. Could involve shifting left, swapping, or other untested behavior.*  

**Key Observations:**  
- The trajectory H12 achieved the goal using these rules, confirming their effectiveness in this context.  
- **Unresolved Cases:**  
  - K3’s behavior on BOTH_RIGHT requires further testing.  
  - K2’s effect on SPLIT positions is not fully characterized.  

**Applicability:**  
- These rules apply to the observed cases in H12. Other scenarios (e.g., K3 on BOTH_LEFT, K2 on BOTH_RIGHT) are untested and may require additional data.  

**Citation:**  
- Trajectory H12 demonstrates the validity of the rules for K1 and K2, while K3’s behavior remains ambiguous.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Color-Specific Rearrangement Based on Positional Cases

**Rules:**
- **For a key's color (e.g., K3 for green):**
  - **If both cards are in the right half (positions 4–6):** Move the **leftmost card** one position to the **left**.
  - **If split (one card in left half, one in right):** Move the **left card** one position to the **right**.

**Applicability:**
- This rule applies to the keys **K1 (blue)**, **K2 (red)**, and **K3 (green)** as per the `inspection_colors` mapping.
- Validated by **trajectory H13** (ID: H13), where pressing K3 (green) and K2 (red) followed these rules to achieve the goal.

**Unresolved Cases:**
- **Both cards in the left half (positions 1–3):** The effect is untested and could vary (e.g., moving cards to the right or swapping). Further evidence is needed to determine the exact behavior.

**Evidence:**
- **Step 1 (K3, green):** Both greens in positions 4 and 6 (BOTH_RIGHT) → moved leftmost green (pos 4) to pos 5.
- **Step 2 (K3, green):** Both greens in positions 5 and 6 (BOTH_RIGHT) → moved leftmost green (pos 5) to pos 4.
- **Step 3 (K2, red):** Split (pos 2 and 6) → moved left red (pos 2) to pos 3.
- **Step 4 (K2, red):** Split (pos 3 and 6) → moved left red (pos 3) to pos 4.

**Outcome:**  
The trajectory achieved the goal within the budget (reward 1), confirming the rules' validity for the observed cases.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Card Rearrangement Rules for Key Presses

**Supported Rules:**

1. **K2 (R) - BOTH_LEFT (positions 1-3):**  
   - **Rule:** Swap the first and fifth elements.  
   - **Applicability:** When both R cards are in positions 1–3.  
   - **Evidence:** Trajectory H14, Step 1. Initial state: R cards at positions 2 and 3. After pressing K2, the first element (G16) is swapped with the fifth (B80).  

2. **K1 (B) - SPLIT (one in each half):**  
   - **Rule:** Swap the fifth and sixth elements.  
   - **Applicability:** When B cards are split (one in 1–3, one in 4–6).  
   - **Evidence:** Trajectory H14, Step 2. Initial state: B cards at positions 1 and 6. After pressing K1, the fifth (G16) and sixth (B91) elements are swapped.  

3. **K3 (G) - SPLIT (one in each half):**  
   - **Rule:** Move the left G to the sixth position and the right G to the fifth.  
   - **Applicability:** When G cards are split (one in 1–3, one in 4–6).  
   - **Evidence:** Trajectory H14, Step 3. Initial state: G cards at positions 3 and 4. After pressing K3, the left G (position 3) moves to 6, and the right G (position 4) moves to 5.  

4. **K3 (G) - BOTH_RIGHT (positions 4–6):**  
   - **Rule:** Move the left G (position 4) to the fifth position.  
   - **Applicability:** When both G cards are in positions 4–6.  
   - **Evidence:** Trajectory H14, Step 4. Initial state: G cards at positions 4 and 6. After pressing K3, the left G (position 4) moves to 5.  

**Unresolved Cases:**  
- **K1 (B) - BOTH_LEFT/BOTH_RIGHT:** No evidence in H14.  
- **K3 (G) - BOTH_LEFT:** No evidence in H14.  
- **K2 (R) - SPLIT:** No evidence in H14.  

**Note:** The terminal reward of 0 indicates the goal state was not achieved within the budget, but intermediate steps may contain valid rearrangements. This skill applies to the observed cases in H14 and should be tested against new scenarios.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill: Color-Based Rearrangement Rules

**Rules Supported by Trajectory H15:**

1. **K1 (Blue):**
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K1 moves them to the right half (positions 4–6).  
     *Example:* Step 3 (before: B20, G17, B27, G88, R94, R13 → after: G88, B20, G17, B27, R94, R13). Blue cards moved from positions 1–3 to 2–4.  
   - **SPLIT**: When one blue card is in the left half and one in the right, pressing K1 moves both to the right half.  
     *Example:* Step 5 (before: G88, G17, B27, R94, R13, B20 → after: G88, G17, R94, R13, B20, B27). Blue cards moved from positions 3 and 6 to 5 and 6.  

2. **K2 (Red):**
   - **BOTH_LEFT**: Moves red cards to the right half.  
     *Example:* Step 1 (before: R94, G17, R13, G88, B20, B27 → after: B20, G17, R13, G88, R94, B27). Red cards moved from positions 1–3 to 3–5.  
   - **BOTH_RIGHT**: Moves red cards to the left half.  
     *Example:* Step 4 (before: G88, B20, G17, B27, R94, R13 → after: G88, G17, B27, R94, R13, B20). Red cards moved from positions 5–6 to 4–5.  
   - **SPLIT**: Moves red cards to the right half.  
     *Example:* Step 6 (before: G88, G17, R94, R13, B20, B27 → after: B20, G88, G17, R94, R13, B27). Red cards moved from positions 3–4 to 4–5.  

3. **K3 (Green):**
   - **BOTH_LEFT**: Moves green cards to the front (positions 1–2).  
     *Example:* Step 7 (before: B20, G88, G17, R94, R13, B27 → after: G88, G17, R94, R13, B27, B20). Green cards moved from positions 2–3 to 1–2.  
   - **SPLIT**: No observed effect in this trajectory (step 2: green cards remained in positions 2–4). *Unresolved case; may require further testing.*  

**Unresolved Cases:**  
- **K3 (Green) in SPLIT**: Step 2 showed no change, contradicting potential expectations. This could indicate an exception, alternative rule, or a misinterpretation of the effect.  
- **Generalization**: Rules apply to the observed cases but may not cover all scenarios (e.g., K3 in SPLIT).  

**Applicability:**  
Use these rules for future tasks in the same instance. Avoid applying them to untested cases (e.g., K3 in SPLIT) without additional evidence.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Card Rearrangement Rules for K1 and K2 in Instance Q07

**Supported Rules:**

1. **K1 (Color B):**  
   - **Case:** *Split* (one B card in left half, one in right half).  
     **Effect:** Pressing K1 moves both B cards to the right half.  
     **Evidence:** In trajectory H16, pressing K1 when B cards were in positions 3 (left) and 6 (right) resulted in both B cards being in positions 5 and 6 (right).  

2. **K2 (Color R):**  
   - **Case:** *Both Left* (both R cards in left half).  
     **Effect:** Pressing K2 moves one R card to the right half, creating a *Split* configuration.  
     **Evidence:** In step 2 of H16, pressing K2 when R cards were in positions 1 and 2 (both left) resulted in positions 2 (left) and 5 (right).  
   - **Case:** *Split* (one R card in left half, one in right half).  
     **Effect:** Pressing K2 moves one R card to the left half, creating *Both Left* configuration.  
     **Evidence:** In step 3 of H16, pressing K2 when R cards were in positions 2 (left) and 5 (right) resulted in positions 1 and 3 (both left).  

**Unresolved Cases:**  
- **K1 (Color B):** Behavior when both B cards are initially in the right half (e.g., positions 4–6) is untested.  
- **K2 (Color R):** Behavior when both R cards are initially in the right half (positions 4–6) is untested.  

**Applicability:**  
These rules apply to the observed cases in trajectory H16. Other scenarios (e.g., both cards in left/right halves for K1 or K2) require further testing.  

**Note:** The terminal reward of 0 indicates the goal was not achieved within the budget, but the steps provide evidence of the keys’ effects.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearranging Cards Based on Inspected Color's Position

**Supported Rules:**
1. **When both cards of the inspected color are in the same half (BOTH_LEFT or BOTH_RIGHT):**  
   - Press the key to swap the two cards of the **other color** (not the inspected one) to move them toward split positions.  
   - Example:  
     - **K1 (B)**: If B cards are both in the right (positions 4–6), pressing K1 swaps **R cards** (positions 2 and 4) to split them.  
     - **K3 (G)**: If G cards are both in the left (positions 1–3), pressing K3 swaps **B cards** (positions 5 and 6) to split them.  

2. **When the inspected color is split (one in each half):**  
   - Press the key to move the **inspected color's cards** to the opposite half.  
   - Example:  
     - **K1 (B)**: If B cards are split (positions 1 and 4), pressing K1 moves them to the left (positions 1 and 3).  
     - **K2 (R)**: If R cards are split (positions 2 and 6), pressing K2 moves them to the left (positions 2 and 5).  

**Applicability:**  
- This rule applies during the trajectory in **H17**, where each key press systematically rearranges the queue by swapping the other color's cards or repositioning the inspected color's cards.  
- The final step (pressing **K2** when R cards are split) completes the goal by placing R cards in positions 2 and 6, aligning with the target configuration.  

**Unresolved Cases:**  
- The exact mechanism for swapping the other color's cards (e.g., K1 swaps R cards when B is in the right) is not explicitly defined. Alternative explanations (e.g., swapping the inspected color's cards directly) are ruled out by the observed outcomes.  
- The rule assumes that the same key and case always use the same rearrangement rule, but the specific logic for splitting or moving cards remains implicit.  

**Evidence:**  
- Trajectory **H17** successfully reaches the goal using these rules, confirming their validity in this instance.  
- Failed episodes (not shown here) may contain correct steps but lack the full sequence needed to reach the goal.  

**Note:** This skill is provisional and applies only to the observed conditions in this instance. Alternative behaviors may exist in other contexts.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
# Skill: Rearrangement Rules for Key Presses

## Supported Rules
1. **K1 (Blue) in SPLIT case**: Move both blue cards to the right half.  
   - *Applicability*: When both blue cards are in positions 1-3 and 4-6 (e.g., positions 3 and 5 in H18's second step).  
   - *Effect*: Transfers both blue cards to the right half (positions 4-6).  

2. **K2 (Red) in BOTH_RIGHT case**: Move one red card to the left half.  
   - *Applicability*: When both red cards are in positions 4-6 (e.g., positions 4 and 5 in H18's fourth step).  
   - *Effect*: Swaps one red card to the left half (e.g., moves R97 to position 3).  

3. **K3 (Green) in BOTH_LEFT case**: Move one green card to the right half.  
   - *Applicability*: When both green cards are in positions 1-3 (e.g., positions 1 and 2 in H18's fifth step).  
   - *Effect*: Transfers one green card to the right half (e.g., moves G84 to position 6).  

## Unresolved Cases
- **K3 in SPLIT case (e.g., H18's first step)**: The observed action did not alter the green cards' positions, suggesting either no effect or an untested rule.  
- **K2 in BOTH_LEFT case (e.g., H18's sixth step)**: Pressing K2 had no observable effect, indicating possible idempotency or alternative rules.  

## Evidence
- Trajectory H18: Steps 2, 4, and 5 demonstrate consistent rule application for K1, K2, and K3.  
- Terminal reward 0 confirms the goal state was not achieved, but intermediate steps validate the rules.  

## Notes
- Rules apply only to the specified cases; other configurations (e.g., SPLIT for K3) require further testing.  
- Pressing a key may leave the queue unchanged, which is allowed but not guaranteed.  
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Color-Specific Rearrangement Rules for K1, K2, K3  
**Applicability:**  
- **K3 (G):**  
  - **Split (one G in first half, one in second):** Move the right G to the first half (e.g., from position 6 to 3).  
  - **Both in right half:** Move both G cards left by one position (e.g., from positions 5 and 6 to 4 and 5).  
  - **Both in left half:** Swap G cards and move the right G to the second half (e.g., from positions 1 and 2 to 1 and 6).  
- **K2 (R):**  
  - **Both in right half:** Swap R cards with B cards in the left half (e.g., move B51 from position 2 to 5).  
  - **Both in left half:** Swap R cards with B cards in the right half (e.g., move B61 from position 5 to 4).  

**Unresolved Cases:**  
- **K1 (B):** No observations in this trajectory.  
- **Split cases for K2 and K3:** Untested. For example, if K2 (R) has one R in each half, the rearrangement rule is unknown.  

**Evidence:**  
- Trajectory **H19** shows K3 and K2 effects across split, both-left, and both-right scenarios. The final goal was achieved using these rules.  
- **Note:** This skill applies only to the instance and assumes consistent rules for the same key and case. Other instances may require additional testing.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Color-Specific Rearrangement Rules

**Supported Rules:**  
1. **Splitting on Same-Half Cards:**  
   - When both cards of a color are in the same half (BOTH_LEFT or BOTH_RIGHT), pressing the corresponding key **splits** them (one in each half).  
   - Example: Pressing **K1 (B)** on ["B62", "R25", "B67", ...] (B in positions 1 and 3) splits them to positions 2 and 4.  

2. **Merging Split Cards:**  
   - When cards of a color are split (one in each half), pressing the key **moves them to the same half**.  
   - For **K3 (G)**: Split cards are moved to the **right half** (e.g., from positions 1 and 5 to 1 and 6).  
   - For **K2 (R)**: Split cards are moved to the **right half** (e.g., from positions 3 and 6 to 4 and 6).  

**Unresolved Cases:**  
- **Direction of Merge for Split Cards:**  
  - The trajectory does not clarify whether **K1 (B)** or other keys move split cards to the **left** or **right**. For example, pressing **K1** on ["G62", "B62", "R25", "B67", ...] (B in positions 2 and 4) leaves them unchanged, suggesting possible ambiguity or context-dependent behavior.  
- **Edge Cases:**  
  - If both cards are in the **middle** (positions 3 and 4), the rule for merging is untested.  

**Applicability:**  
- These rules apply to the observed trajectory (H20) and the inspection_colors mapping. They are **not universally guaranteed** but are supported by the evidence.  

**Citations:**  
- Trajectory H20: Steps 1–5 demonstrate splitting and merging behavior for K1, K2, and K3.  
- Unresolved cases (e.g., K1 merging direction) are not ruled out by the provided data.
</trajectory_skill>