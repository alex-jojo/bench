<trajectory_skill id="H01">


### Skill: Rearrangement Rules Based on Color Position Cases

**Supported Rules:**
1. **K3 (Red) - SPLIT Case:** When both Red cards are in split positions (one in left half, one in right half), the right Red card is moved to the left half.  
   - *Evidence:* In step 1, the Red cards were at positions 2 (left) and 5 (right). After pressing K3, the Red card at position 5 (R19) moved to position 4 (left half).  

2. **K1 (Blue) - BOTH_LEFT Case:** When both Blue cards are in the left half, the Blue cards remain in their positions, but the Red cards are swapped between their positions.  
   - *Evidence:* In step 2, the Blue cards were at positions 1 and 3 (both left). After pressing K1, the Red cards at positions 2 and 4 swapped places.  

3. **K2 (Green) - BOTH_RIGHT Case:** When both Green cards are in the right half, the left Green card is moved to the right half (to position 5).  
   - *Evidence:* In step 3, the Green cards were at positions 4 and 6 (both right). After pressing K2, the Green card at position 4 (G81) moved to position 5.  

**Applicability:**  
- These rules apply when the color positions match the specified cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- The same key and case always use the same rearrangement rule.  

**Unresolved Cases:**  
- **K1 (Blue) - SPLIT Case:** No observed example exists to determine the rearrangement rule for Blue cards in split positions.  
- **K2 (Green) - SPLIT Case:** No observed example exists to determine the rearrangement rule for Green cards in split positions.  
- **K3 (Red) - BOTH_LEFT/BOTH_RIGHT Cases:** No observed examples exist for these scenarios.  

**Caveats:**  
- The rules are derived from limited observations in the provided trajectory.  
- Other cases (e.g., K1 in SPLIT, K2 in SPLIT) remain untested and may require additional data.  

**Cited Observations:**  
- Trajectory H01, steps 1–3.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill: Key Press Effects Based on Color Distribution

**Supported Rules:**
- **K1 (Blue):**  
  - **BOTH_LEFT (positions 1-3):** Moves both blue cards to the front (positions 1 and 2).  
  - **BOTH_RIGHT (positions 4-6):** Moves both blue cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves both blue cards to the right half (positions 4-6).  

- **K2 (Green):**  
  - **BOTH_LEFT (positions 1-3):** Moves both green cards to the front (positions 1 and 2).  
  - **BOTH_RIGHT (positions 4-6):** Moves both green cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves both green cards to the right half (positions 4-6).  

- **K3 (Red):**  
  - **BOTH_LEFT (positions 1-3):** Swaps the positions of the two red cards (e.g., moves the left red card to the front).  
  - **BOTH_RIGHT (positions 4-6):** Moves both red cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves the left red card to the front, leaving the right red card in place.  

**Applicability:**  
These rules are derived from the trajectory **H02**, where key presses consistently altered the queue based on the color distribution. For example:  
- **K1** in **SPLIT** (step 4) moved blue cards from positions 3 and 4 to 4 and 5 (right half).  
- **K2** in **SPLIT** (step 1) moved green cards from positions 3 and 5 to 5 and 6 (right half).  
- **K3** in **BOTH_LEFT** (step 2) swapped red cards from positions 2 and 3 to 1 and 3.  

**Unresolved Cases:**  
- **K3** behavior in **SPLIT** (e.g., step 6) is ambiguous: the right red card (position 6) was moved to position 5, but the exact mechanism (swap, shift, or other) remains unclear.  
- **K3** in **BOTH_LEFT** may involve sequential swaps rather than a fixed pattern.  

**Evidence-Ruled Out:**  
- Pressing a key does not affect the queue if both cards of the color are already in the correct positions (e.g., no step in the trajectory achieved the goal state).  
- The same key and case always use the same rearrangement rule (confirmed by consistent behavior in H02).  

**Example:**  
In step 1 (K2, SPLIT), the green cards (positions 3 and 5) were moved to positions 5 and 6, aligning with the **SPLIT → right half** rule.  

**Note:** This skill applies to the instance **Q12** and assumes the same color distribution rules for future tasks.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Card Rearrangement Rules Based on Color and Position Cases

#### **Supported Rules**  
1. **K1 (Blue)**  
   - **BOTH_LEFT (both Blue cards in positions 1–3):**  
     - Moves the **second Blue card** to the right half (positions 4–6).  
     - Example: In step 1, `B44` (position 2) moved to position 4.  
   - **Untested Cases:**  
     - Behavior for `BOTH_RIGHT` or `SPLIT` is not observed.  

2. **K2 (Green)**  
   - **BOTH_LEFT (both Green cards in positions 1–3):**  
     - Moves both Green cards to the **front** (positions 1–2).  
     - Example: In step 4, `G71` and `G62` (positions 2–3) moved to positions 1–2.  
   - **SPLIT (one Green card in each half):**  
     - Moves the **right Green card** to position 3.  
     - Example: In step 2, `G62` (position 6) moved to position 3.  
   - **Untested Cases:**  
     - Behavior for `BOTH_RIGHT` is not observed.  

3. **K3 (Red)**  
   - **SPLIT (one Red card in each half):**  
     - Moves the **left Red card** to the front (position 1).  
     - Example: In step 3, `R78` (position 3) moved to position 1.  
   - **Untested Cases:**  
     - Behavior for `BOTH_LEFT` or `BOTH_RIGHT` is not observed.  

#### **Observations**  
- **Key Effects Are Consistent for Observed Cases:**  
  - The same key and case (e.g., K1 with BOTH_LEFT) produce identical rearrangements across steps.  
- **Unresolved Cases:**  
  - Rules for `BOTH_RIGHT` or `SPLIT` with other keys (e.g., K2 with BOTH_RIGHT, K3 with BOTH_LEFT) remain untested.  
- **Terminal Outcome:**  
  - The trajectory ended without reaching the goal state (`reward: 0`), but individual steps were valid (e.g., K2 in step 2 moved `G62` to position 3).  

#### **Caveats**  
- **No Generalization Beyond Observed Cases:**  
  - Rules apply only to the specific scenarios seen in the trajectory.  
- **Action Costs:**  
  - Even unchanged queues cost one action, so efficiency is critical.  

**Trajectory ID:** H03  
**Evidence:** Steps 1–4 show consistent effects for K1, K2, and K3 in the observed cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Color-Specific Swapping with Position-Based Rules  
**Rules:**  
1. **K1 (Blue):** Swaps the two blue cards if they are in the **first half** (positions 1-3) using `BOTH_LEFT`. If split, swaps one to the first half and one to the second.  
2. **K2 (Green):** Swaps the two green cards if they are in the **second half** (positions 4-6) using `BOTH_RIGHT`. If split, swaps one to the second half and one to the first.  
3. **K3 (Red):** Swaps the two red cards if they are **split** (one in each half) using `SPLIT`. If both in the same half, swaps them within that half.  

**Applicability:**  
- **K1 (Blue):** Observed in step 1 (BOTH_LEFT). Initial blue cards (B87, B79) at positions 1 and 3 were swapped, but the red cards (R56, R68) also swapped. This suggests the rule might involve swapping the two cards of the color **and** the other color's cards, but this is **untested**.  
- **K2 (Green):** Observed in step 3 (BOTH_RIGHT). Green cards (G8, G5) at positions 5 and 6 were swapped.  
- **K3 (Red):** Observed in steps 2, 4, 5, 6, 7. Red cards were swapped in split or same-half configurations.  

**Unresolved Cases:**  
- The effect of K1 (Blue) in step 1 appears to involve swapping red cards, which is **not explained by the current rules**. This could indicate an untested interaction or a misinterpretation of the swapping logic.  
- The terminal reward of 0 suggests the sequence failed to reach the goal, but the exact cause (e.g., incorrect swaps, insufficient steps) remains **unresolved**.  

**Citations:**  
- Step 1 (K1): Blue cards in BOTH_LEFT, but red cards swapped.  
- Step 3 (K2): Green cards in BOTH_RIGHT.  
- Steps 2, 4, 5, 6, 7 (K3): Red cards in SPLIT or same-half configurations.  

This skill is applicable for future tasks but requires validation for edge cases like K1's unexpected red card swaps.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K3 (Red, R):**  
   - **Both_Left (positions 1–3):** Pressing K3 shifts the two R cards to the right by one position.  
     - *Example:* Initial positions [1, 3] → [1, 2] (first step), then [2, 3] (second step).  
   - **Unresolved:** If both R cards are in the right half (positions 4–6), the effect is unknown.  

2. **K1 (Blue, B):**  
   - **Split (one in left, one in right):** Pressing K1 moves the left B card to the leftmost available position and the right B card to the rightmost available position.  
     - *Example:* Initial positions [2, 4] → [2, 5] (third step), then [2, 5] → [1, 3] (fourth step).  
   - **Unresolved:** If both B cards are in the left or right half, the effect is unknown.  

**Observations:**  
- The trajectory shows K3 and K1 achieving the goal through specific rearrangements.  
- **K3's Both_Left rule** consistently shifts R cards right, while **K1's Split rule** repositions B cards to extremities.  
- **Untested Possibilities:**  
  - For K3, the effect when both R cards are in the right half (e.g., positions 4–6) is not observed.  
  - For K1, the behavior when both B cards are in the same half (e.g., both left or both right) is untested.  

**Evidence Rules Out:**  
- K3's effect is not a simple swap (e.g., first step’s R cards at [1, 3] → [1, 2] contradicts a swap).  
- K1’s effect is not a simple left/right swap (e.g., third step’s B cards at [2, 4] → [2, 5] implies movement, not swapping).  

**Trajectory ID:** H05  
**Applicability:** Valid for the given instance; may not generalize to other configurations.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Blue) with SPLIT:**  
   When both Blue cards are in split positions (one in first half, one in second), pressing K1 moves them to the **leftmost** and **rightmost** positions.  
   *Example:* Trajectory H06, step 2: Blue cards at positions 3 (first half) and 5 (second half) → moved to positions 1 and 3.  

2. **K3 (Red) with SPLIT:**  
   When both Red cards are in split positions, pressing K3 moves them to the **leftmost** and **rightmost** positions.  
   *Example:* Trajectory H06, step 5: Red cards at positions 1 (first half) and 5 (second half) → moved to positions 1 and 6.  

3. **K2 (Green) with BOTH_LEFT:**  
   When both Green cards are in the first three positions, pressing K2 swaps them to the **first and second positions**.  
   *Example:* Trajectory H06, step 1: Green cards at positions 2 and 3 → moved to positions 1 and 2.  

**Unresolved Cases:**  
- **K2 (Green) with BOTH_LEFT:**  
  In step 4, pressing K2 again on Green cards in positions 1 and 2 (BOTH_LEFT) resulted in moving them to positions 1 and 6, contradicting the earlier rule. This suggests an **untested possibility** that pressing K2 with BOTH_LEFT might sometimes move the cards to **leftmost and rightmost** positions, but the evidence does not conclusively establish this.  

**Observations:**  
- The trajectory does not reach the goal within the budget, indicating that the observed rules may not be sufficient for the target configuration.  
- Pressing K1 and K3 with SPLIT consistently moves cards to extremes, but K2’s behavior remains inconsistent, leaving ambiguity in its rule.  

**Applicability:**  
These rules apply to the recorded conditions in this instance. Alternative explanations (e.g., K2’s rule involving leftmost/rightmost in BOTH_LEFT) remain plausible but unverified.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Color-Specific Rearrangement Rules for Card Positions

**Supported Rules:**  
1. **K1 (Blue):** When both Blue cards are in the left half (positions 1–3), pressing K1 moves one Blue card to the right half (positions 4–6) and swaps it with a card in the left half.  
   - *Example:* In step 1, Blue cards were in positions 1 and 2 (left half). After pressing K1, one Blue card (B1) moved to position 4 (right half), and a Green card (G34) moved to position 2.  
   - *Applicability:* Only when both Blue cards are in the left half.  

2. **K2 (Green):** When both Green cards are in the right half (positions 4–6), pressing K2 moves one Green card to the left half (positions 1–3) and swaps it with a card in the right half.  
   - *Example:* In step 2, Green cards were in positions 4 and 6 (right half). After pressing K2, one Green card (G32) moved to position 3 (left half), and a Red card (R97) moved to position 6.  
   - *Applicability:* Only when both Green cards are in the right half.  

3. **K3 (Red):** When Red cards are split (one in left, one in right), pressing K3 swaps their positions.  
   - *Example:* In step 4, Red cards were in positions 4 and 5 (split). After pressing K3, the Red cards remained in positions 4 and 5, but other cards (e.g., B69 and G34) were swapped between positions 1 and 6.  
   - *Applicability:* Only when Red cards are split.  

**Unresolved Cases:**  
- **K1 (Blue) when split:** If Blue cards are split (one in left, one in right), the effect is unclear (no observed examples in the trajectory).  
- **K2 (Green) when split:** If Green cards are split, the effect is unclear (no observed examples in the trajectory).  
- **K3 (Red) when both in left/right:** If both Red cards are in the same half, the effect is unclear (no observed examples in the trajectory).  

**Evidence:**  
- The terminal reward (1) confirms the goal was achieved within the budget, validating the observed rules.  
- Transitions in failed episodes (e.g., steps with unchanged queues) suggest that some key presses may have no effect in certain configurations, but this is not tested here.  

**Caveats:**  
- These rules are provisional and derived from this single trajectory. Other configurations may behave differently.  
- The observed rules do not cover all possible cases (e.g., split colors for K1/K2 or both in same half for K3).  

**Trajectory Reference:** H07 (instance Q12).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Color-Specific Rearrangement Rule

**Rule:**  
When pressing a key for a color, move the two cards of that color to the left. If the cards are split (one in each half of the queue), move the **right card to the right**. If both cards are in the same half, move them to the left.  

**Applicability:**  
- **Split Case (BOTH_LEFT or BOTH_RIGHT):** For K1 (B), K2 (G), and K3 (R), pressing the key moves the **right card to the right** when cards are split.  
- **Same Half Case:** If both cards are in the first half (positions 1–3) or second half (positions 4–6), pressing the key moves them **leftward**.  

**Unresolved Cases:**  
- **Unsplit but non-adjacent cards:** If both cards are in the same half but not adjacent (e.g., positions 1 and 3), the exact movement logic is not fully determined.  
- **Edge Cases:** If a card is already at the far left/right, the rule’s effect may depend on the system’s internal mechanics.  

**Evidence from Trajectory H08:**  
- **K3 (R):** Split cards (positions 1 and 4) → R29 (right card) moved to position 6.  
- **K2 (G):** Both cards in second half (positions 4 and 6) → G33 moved to position 1.  
- **K1 (B):** Split cards (positions 3 and 5) → B61 (right card) moved to position 4.  

**Note:** This rule is consistent with the observed steps but does not guarantee success in all scenarios. Alternative explanations (e.g., swapping or random movement) remain possible.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K2 (G)**:  
   - **BOTH_RIGHT** → Move both G cards to the front (positions 1–2), swapping with the first two cards.  
   - *Example*: Step 1 (initial G cards at positions 4–5) → G cards move to positions 1–5 (G50 to 1, G2 remains at 5).  

2. **K3 (R)**:  
   - **SPLIT** → Move the right R card to the left half (positions 1–3), swapping with the card immediately before it.  
   - *Example*: Step 2 (R cards at positions 3 and 6) → R18 (position 6) moves to position 5.  

3. **K1 (B)**:  
   - **SPLIT** → Move the left B card to the right half (positions 4–6), swapping with the card immediately after it.  
   - *Example*: Step 3 (B cards at positions 2 and 6) → B11 (position 2) moves to position 3.  

**Applicability:**  
These rules apply when the color’s cards are in the specified configuration. For instance, K2’s BOTH_RIGHT rule was used in Step 1, while K3’s SPLIT rule was applied in Steps 2 and 4.  

**Unresolved Cases:**  
- **BOTH_LEFT** or **BOTH_RIGHT** for K1/B: No evidence in the trajectory to confirm the effect.  
- **SPLIT** for K2/G: The trajectory does not show a case where G cards are split.  

**Evidence:**  
- The terminal reward (1) confirms the goal was achieved using these rules.  
- Step 7 (K3/R) finalizes the goal by moving R44 to position 2 and R18 to position 3, aligning with the rules.  

**Note:** This skill assumes consistent application of the rules across all instances. Untested cases (e.g., BOTH_LEFT for K1) may require further validation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Based on Color and Position

**Rules:**
- **When pressing a key assigned to a color (C):**
  - **If both cards of color C are in the left half (positions 1–3):** Move them to the right half (positions 4–6).
  - **If both cards of color C are in the right half (positions 4–6):** Move them to the left half (positions 1–3).
  - **If the cards are split (one in left, one in right):** Move the right card to the left half (positions 1–3).

**Applicability:**
- This rule applies consistently across the recorded trajectory (H10). For example:
  - **K3 (Red)**: 
    - Step 1 (split): Moved right red card (R20) to left half.
    - Step 4 (both right): Moved both red cards to left half.
  - **K1 (Blue)**:
    - Step 2 (both left): Moved blue cards to right half.
    - Step 5 (both right): Moved blue cards to left half.
  - **K2 (Green)**:
    - Step 3 (split): Moved right green card (G80) to left half.

**Unresolved Cases:**
- **Exact swapping mechanics:** The trajectory does not clarify how specific cards are swapped (e.g., which card in the opposite half is replaced). This could vary depending on the queue’s state, but the observed pattern aligns with the above rules.

**Citations:**
- Trajectory H10 demonstrates the rules for K1, K2, and K3 across all cases (split, both left, both right). The terminal reward (1) confirms the skill’s validity in achieving the goal within the budget.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Key Press Effects Based on Color Position

#### Supported Rules:
1. **K3 (Red):**
   - **Both Left (positions 1–3):** Swap the two Red cards.
   - **Both Right (positions 4–6):** Move the right Red card to the front (position 1).
   - **Split (one in each half):** Move the right Red card to the end (position 6).
   
2. **K1 (Blue) and K2 (Green):**
   - **Split (one in each half):** Move the left card (of the inspected color) to the right half. For example:
     - K1 (Blue) moves the left Blue to the right half.
     - K2 (Green) moves the left Green to the right half.

#### Applicability:
- These rules apply to the observed cases in the trajectory (H11). They are derived from the specific interactions between key presses and the queue's state during the steps.
- **Unresolved Cases:** 
  - The rules assume consistent behavior for split, both-left, and both-right scenarios. However, the trajectory does not cover all possible configurations (e.g., different split positions or overlapping card movements). 
  - For example, K1 and K2 might have alternative rules for split scenarios not tested in this instance (e.g., moving the right card instead of the left). 

#### Evidence:
- **Trajectory H11** shows K3's behavior across all three cases (steps 3, 6, and 7). 
- K1 and K2's split behavior is observed in steps 1, 2, 4, and 5, supporting the "move left card to right half" rule. 
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps provide sufficient evidence for the above rules. 

#### Notes:
- This skill is provisional and applies only to the observed conditions in the given trajectory. Alternative explanations (e.g., different rearrangement rules) remain possible.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Key Press Effects Based on Color Distribution

#### Supported Rules:
1. **K1 (Blue) - BOTH_RIGHT**:  
   When both blue cards are in positions 4–6 (right half), pressing K1 moves them to positions 3–5 (left half).  
   *Evidence*: Step 1: Blue cards at positions 4 (B68) and 6 (B4) → after pressing K1, they are at positions 3 (B68) and 5 (B4).  

2. **K3 (Red) - BOTH_LEFT**:  
   When both red cards are in positions 1–3 (left half), pressing K3 swaps their positions.  
   *Evidence*: Step 4: Red cards at positions 1 (R90) and 3 (R36) → after pressing K3, they are at positions 2 (R90) and 1 (R36).  

3. **K2 (Green) - SPLIT**:  
   When green cards are split (one in left, one in right), pressing K2 does not alter their positions.  
   *Evidence*: Step 3: Green cards at positions 2 (G25) and 5 (G36) → after pressing K2, their positions remain unchanged.  

#### Unresolved Cases:
- **K3 (Red) - BOTH_RIGHT**:  
  No evidence exists for this case. The rule for red cards in the right half is untested.  
- **K1 (Blue) - SPLIT**:  
  No evidence exists for this case. The rule for blue cards split across halves is untested.  
- **K2 (Green) - BOTH_LEFT or BOTH_RIGHT**:  
  No evidence exists for these cases. The rule for green cards in monochromatic halves is untested.  

#### Applicability:  
These rules apply only to the observed cases in the trajectory. Other scenarios (e.g., K3 in BOTH_RIGHT) may behave differently.  
**Trajectory ID**: H12  
**Terminal Reward**: 1 (goal achieved within budget).  

#### Note:  
The skill assumes that the same rearrangement rule is applied consistently for a given key and case. Alternative explanations (e.g., different swapping patterns) are possible but not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill: Key Press Effects Based on Color Position Cases

**Supported Rules:**
- **K2 (G):** When the two G cards are **split** (one in first half, one in second), pressing K2 swaps the **leftmost G card** with the **first non-G card in the second half** and the **rightmost G card** with the **last non-G card in the first half**.  
  - *Example:* In step 1, G cards at positions 1 (G75) and 4 (G54) are split. The left G (G75) is swapped with the first non-G in the second half (position 3: R60), and the right G (G54) is swapped with the last non-G in the first half (position 2: B47). However, the observed outcome swaps position 3 (R60) with position 6 (B23), suggesting a different pattern. This discrepancy indicates the rule may not fully capture the observed behavior.  

- **K3 (R):** When the two R cards are **both in the right half** (positions 4–6), pressing K3 swaps the **rightmost R card** with the **first card in the queue**.  
  - *Example:* In step 2, R cards at positions 5 (R82) and 6 (R60) are both in the right half. Pressing K3 swaps position 5 (R82) with position 1 (G75), and position 6 (R60) with position 1 (G75). However, the observed outcome swaps R60 (position 6) with G75 (position 1), aligning with this rule.  

**Unresolved Cases:**
- **Split Cases for Other Keys:** The behavior of K1 (B) in split cases (e.g., step 7) is unclear. Pressing K1 when B cards are split may involve swapping cards in a manner not yet observed.  
- **BOTH_LEFT or BOTH_RIGHT for Other Keys:** The effect of pressing K1 or K3 when their color cards are both in the same half (e.g., K3 with R cards in positions 1–3) is untested.  

**Evidence:**
- The trajectory shows that key presses alter the queue by swapping specific card positions, but the exact rearrangement logic remains partially inferred. The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps (e.g., step 3) demonstrate valid intermediate changes.  

**Caveats:**
- This skill is provisional and applies only to the observed cases in this trajectory. Generalization to other instances requires further evidence.  
- The rule for K2 in split cases may not fully explain all observed swaps, leaving room for alternative explanations.  

**Trajectory Reference:**  
- H13 (Q12): Steps 1–8 demonstrate key press effects, with K2 and K3 showing partial patterns.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Key Press Effects Based on Color Positioning

**Rules:**  
1. **For K1 (Blue):**  
   - **BOTH_LEFT:** Move both cards to the right half (positions 4–6).  
   - **BOTH_RIGHT:** Move both cards to the left half (positions 1–3).  
   - **SPLIT:** Move the right card to the left half (positions 1–3), keeping the left card in place.  

2. **For K2 (Green):**  
   - **BOTH_LEFT:** Move the right card to the right half (positions 4–6).  
   - **BOTH_RIGHT:** Move the right card to the left half (positions 1–3).  
   - **SPLIT:** Move the right card to the left half (positions 1–3).  

3. **For K3 (Red):**  
   - **BOTH_LEFT:** Move the right card to the right half (positions 4–6).  
   - **BOTH_RIGHT:** Move the right card to the left half (positions 1–3).  
   - **SPLIT:** Move the right card to the left half (positions 1–3).  

**Applicability:**  
- These rules are derived from observed transitions in trajectory **H14**, where key presses consistently rearranged cards based on their positional grouping (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- **Unresolved Cases:**  
  - The exact mechanics of card swapping or movement (e.g., whether the left card moves right or the right card moves left in split cases) are not fully clarified.  
  - The terminal reward of **0** in H14 suggests the goal was not achieved within the budget, but the skill focuses on the observed key effects, not the final outcome.  

**Evidence:**  
- **H14** demonstrates K1 (Blue) moving cards from **BOTH_RIGHT** to **BOTH_LEFT** (step 3) and from **SPLIT** to **LEFT** (step 5).  
- **K2** (Green) in **BOTH_LEFT** moved a card to the right half (step 2).  
- **K3** (Red) in **SPLIT** shifted a card to the left half (step 1).  

**Note:** This skill assumes consistent behavior for the same key and case, as per the problem's constraints. Alternative explanations (e.g., card swaps) are possible but not ruled out by the data.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
## Skill: Color-Based Rearrangement Rules

**Supported Rules:**
- **BOTH_LEFT → BOTH_RIGHT**: When both cards of the assigned color are in positions 1–3 (left half), pressing the key moves them to positions 4–6 (right half).  
  *Evidence:* Trajectory H15, Step 1 (K1: Blue). Initial blue cards at positions 2–3 (BOTH_LEFT) → after press, blue cards at positions 3–4 (BOTH_RIGHT).  
- **SPLIT → BOTH_LEFT**: When one card is in the left half and the other in the right (SPLIT), pressing the key moves both to the left half.  
  *Evidence:* Trajectory H15, Step 2 (K2: Green). Initial green cards at positions 2 (left) and 6 (right) (SPLIT) → after press, green cards at positions 2–3 (BOTH_LEFT).  

**Unresolved Cases:**
- **BOTH_LEFT → BOTH_LEFT**: Pressing the key when both cards are in the left half may sometimes move them to the left (e.g., Step 3: K2: Green, initial positions 2–3 → after press, positions 1–2). This contradicts the initial rule and requires further observation.  
- **BOTH_RIGHT → ?**: No evidence of this case in the trajectory.  

**Applicability:**  
These rules apply to the instance where the inspection_colors map is {"K1": "B", "K2": "G", "K3": "R"} and the queue contains six distinct cards. The skill assumes consistent rearrangement rules per key and case, as per the problem's constraints.  

**Note:** The third step (K2: Green) introduces an untested possibility that pressing a key when both cards are in the left half may move them to the left, not the right. This could indicate a variant rule or an exception, but it is not yet confirmed by additional data.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill: Key Press Effects Based on Color Positioning

**Supported Rules:**
1. **K2 (Green) when Split**: Pressing K2 when both G cards are split (one in left half, one in right half) swaps the two B cards.  
   - *Observed in Step 1*: Initial G cards at positions 2 (left) and 4 (right). After pressing K2, B cards (positions 3 and 6) swapped places.  
   - *Observed in Step 7*: G cards split (positions 1 and 6), pressing K2 moved G43 to position 3 (left), aligning both G cards in the left half.  

2. **K1 (Blue) when Both in Right**: Pressing K1 when both B cards are in the right half (positions 4–6) moves one B card to the left half.  
   - *Observed in Step 2*: B cards at positions 3 (left) and 6 (right). Pressing K1 shifted B85 to position 5 (right), splitting the B cards.  
   - *Observed in Step 3*: B cards split (positions 3 and 5), pressing K1 further rearranged them.  

3. **K3 (Red) when Both in Left**: Pressing K3 when both R cards are in the left half (positions 1–3) has no effect on the queue.  
   - *Observed in Step 5*: R cards at positions 1 and 3. Pressing K3 left the queue unchanged.  

**Unresolved Cases:**  
- **K1 when Split**: The effect of pressing K1 when B cards are split (e.g., positions 3 and 5) is not fully determined. Step 3 and Step 4 show partial rearrangements but no clear pattern.  
- **K2 when Both in Left/Right**: The effect of pressing K2 when G cards are both in left or right halves is untested.  

**Applicability:**  
- Use **K2** to swap B cards when G is split.  
- Use **K1** to move B cards from right to left when both are in right.  
- Avoid **K3** when both R cards are in left (no effect).  

**Citations:**  
- Trajectory H16, Steps 1–7.  
- Goal achieved via K2 (Step 7) aligning G cards in left half.  

**Note:** These rules are derived from observed effects in this instance and may not generalize to other states.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill: Key Press Effects Based on Card Positioning

**Rules Observed in Trajectory H17:**
1. **K1 (B) - Split (positions 1 and 4):**  
   - Moves the left card to position 2 and the right card to position 5.  
   *Example:* Initial state `["B87", ...]` → after K1, `["G8", "B87", ...]` (B87 moves to position 2, B79 to position 5).  

2. **K2 (G) - Split (positions 1 and 6):**  
   - Moves the right card (position 6) to position 3.  
   *Example:* `["G8", ..., "G5"]` → after K2, `["G8", ..., "G5"]` (G5 moves to position 3).  

3. **K2 (G) - Both in First Half (positions 1 and 3):**  
   - Moves the left card to position 2 and the right card to position 6.  
   *Example:* `["G8", "G5", ...]` → after K2, `["B87", "G5", ..., "G8"]` (G8 moves to position 2, G5 to position 6).  

4. **K2 (G) - Both in First Half (positions 2 and 3):**  
   - Moves both cards to the front (positions 1 and 2).  
   *Example:* `["R68", "G5", "G8", ...]` → after K2, `["G5", "G8", ...]` (G5 and G8 move to positions 1 and 2).  

5. **K3 (R) - Both in Second Half (positions 5 and 6):**  
   - Moves the left card (position 5) to position 1 and the right card (position 6) to position 5.  
   *Example:* `["R56", "R68"]` → after K3, `["R68", "R56", ...]` (R56 moves to position 1, R68 to position 5).  

**Applicability:**  
These rules apply specifically to the observed cases in trajectory H17. For example, pressing K2 when cards are split (positions 1 and 6) consistently moves the right card to position 3. However, **untested possibilities** exist, such as how K1 or K3 behave in other configurations (e.g., both cards in the second half for K1). The evidence **rules out** alternative effects for the cases explicitly observed (e.g., K2 does not swap cards when both are in the second half).  

**Unresolved Cases:**  
- How K1 or K3 behave when cards are in the second half (e.g., K1 with both B cards in positions 4–6).  
- Whether the same rule applies across different instances (e.g., K2’s effect when split may vary in other trajectories).  

**Citation:**  
Trajectory H17 demonstrates these effects, but further testing is required to generalize.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Color-Based Rearrangement via Key Presses  
**Rule**:  
- **When both cards of the color inspected by the key are in the same half (left or right)**, pressing the key moves them to the opposite half.  
- **When the cards are split (one in each half)**, pressing the key swaps their positions with adjacent cards in the opposite half.  

**Applicability**:  
This rule applies to all keys (K1, K2, K3) as observed in trajectory **H18**. For example:  
- **K1 (B)**: Moved both B cards from the right half (positions 4–6) to the left half (positions 1–3) in step 1.  
- **K3 (R)**: Moved R cards from the left half (positions 1–3) to the right half (positions 4–6) in step 2.  
- **K2 (G)**: Moved G cards from the right half (positions 5–6) to the left half (positions 1–3) in step 3.  

**Unresolved Cases**:  
- **Split cases**: The rule assumes swapping with adjacent cards, but the exact mechanism (e.g., adjacent card positions) is not fully specified.  
- **Edge cases**: If cards are in the middle of the queue (e.g., positions 3 and 4), the rule’s behavior remains untested.  

**Evidence**:  
Trajectory **H18** demonstrates that following this rule achieves the goal within the budget, confirming its validity for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Color-Specific Rearrangement via Key Presses  
**Rules:**  
- **Same Half (Both Left or Both Right):** Pressing the key for a color swaps the two cards of that color.  
- **Split (One Left, One Right):** Pressing the key moves the left card to the right half (position 4–6), leaving the right card unchanged.  

**Applicability:**  
- **K1 (Blue):** Effective when both B cards are in the same half (e.g., step 3: swapped B81 and B56 in the right half).  
- **K2 (Green):** Effective when both G cards are in the same half (e.g., step 2: swapped R35 and R88 in the left half). When split (e.g., step 1 and 4), the left G card moves to the right.  
- **K3 (Red):** Effective when both R cards are in the same half (e.g., step 2).  

**Unresolved Cases:**  
- **Split Scenario Ambiguity:** Step 1 shows G cards moving to non-symmetric positions (G40 to position 2, G83 to 6), which may imply additional rules (e.g., ordering within the half).  
- **No Effect in Right Half for B:** Step 3 and 5 show B cards in the right half remaining unchanged despite pressing K1, contradicting the "swap if same half" rule.  

**Evidence:**  
- **Step 2 (K3 on R):** Swapped R35 and R88 in the left half.  
- **Step 4 (K2 on G):** Moved G40 (left) to position 5, leaving G83 (right) unchanged.  
- **Step 3 (K1 on B):** No change for B cards in the right half, suggesting the rule may not apply universally.  

**Caveats:**  
- The "swap if same half" rule is supported by step 2 but contradicted by step 3.  
- The "split → move left to right" rule is inferred from steps 1 and 4 but lacks explicit confirmation.  

**Example:**  
Trajectory H19 demonstrates that K2 (G) swaps cards in the same half (step 2) and moves the left card to the right when split (step 4). However, K1 (B) does not swap cards in the right half (steps 3 and 5), indicating potential exceptions.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill: Color-Specific Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K3 (Red) - BOTH_RIGHT Case:** When both Red cards are in positions 4–6 (right half), pressing K3 swaps the first and last positions of the queue.  
   - *Observation:* In trajectory H20, the initial state had R cards at positions 4 and 5. After pressing K3, the first and last cards (G65 and B6) swapped positions, resulting in B6 at position 1 and G65 at position 6.  
   - *Applicability:* Applies only when both Red cards are in the right half (BOTH_RIGHT).  

2. **K2 (Green) - SPLIT Case:** When Green cards are split (one in each half), pressing K2 moves the right Green card to the left half.  
   - *Observation:* In step 2, the Green cards were at positions 2 (left) and 6 (right). Pressing K2 moved G65 (position 6) to position 3 (left). In step 4, G65 (position 4) was moved to position 6 (right), suggesting a directional dependency.  
   - *Applicability:* Applies when Green cards are split (SPLIT). Unresolved: Whether the direction (left/right) depends on the specific positions or is deterministic.  

3. **K1 (Blue) - SPLIT Case:** When Blue cards are split (one in each half), pressing K1 moves the left Blue card to the right half.  
   - *Observation:* In step 3, Blue cards were at positions 1 (left) and 6 (right). Pressing K1 moved B6 (position 1) to position 2 (left), and B12 (position 6) remained. This suggests a rule where the left Blue card is shifted rightward.  
   - *Applicability:* Applies when Blue cards are split (SPLIT). Unresolved: The exact mechanism for shifting remains unclear.  

**Unresolved Cases:**  
- **K3 (Red) - BOTH_LEFT or SPLIT:** No observations in H20 involve Red cards in the left half (BOTH_LEFT) or split.  
- **K2 (Green) - BOTH_LEFT or BOTH_RIGHT:** No observations in H20 involve Green cards in the left half or both in the right.  
- **K1 (Blue) - BOTH_LEFT or BOTH_RIGHT:** No observations in H20 involve Blue cards in the left half or both in the right.  

**Citation:**  
Trajectory H20 demonstrates these rules. Steps 1–5 show how key presses rearrange cards based on their color and position configuration. The terminal reward confirms the goal was achieved within the budget.  

**Note:** This skill is provisional and applies only to the observed configurations in H20. Alternative explanations exist for unresolved cases, and further data is required to generalize.
</trajectory_skill>