<trajectory_skill id="H01">


### Provisional Skill: Color-Specific Swap Rule

**Supported Rule:**  
Pressing a key with color **C** swaps the two cards of color **C** with the two cards of the **paired color** (e.g., K1: G ↔ R, K2: R ↔ B, K3: B ↔ G). This rule applies when both cards of color **C** are in the **left half** (positions 1–3). If both are in the **right half** (positions 4–6), the same swap occurs but with the right half's paired color cards. If split, the rule is untested.

**Applicability:**  
- **K1 (G):** Swaps G with R.  
- **K2 (R):** Swaps R with B.  
- **K3 (B):** Swaps B with G.  
- **BOTH_LEFT:** Observed in steps 1–2 (K2/R), step 3 (K3/B), and step 6 (K1/G).  
- **BOTH_RIGHT:** Unobserved in this trajectory.  
- **SPLIT:** Unobserved in this trajectory.  

**Evidence from Trajectory H01:**  
- **Step 1 (K2/R):** Initial R cards (positions 1–2) swapped with B cards (positions 5–6), moving B48 to front and B52 to end.  
- **Step 2 (K2/R):** R cards (positions 2–3) swapped with B cards (positions 1 and 6), reordering B52 and B48.  
- **Step 3 (K3/B):** B cards (positions 1–2) swapped with G cards (positions 3–4), moving G17 to position 3.  
- **Step 6 (K1/G):** G cards (positions 3–4) swapped with R cards (positions 2–3), moving R82 to front.  

**Unresolved Cases:**  
- **BOTH_RIGHT:** No steps in the trajectory involved both cards of a color in the right half.  
- **SPLIT:** No steps involved split positions (one card in left, one in right).  
- **Alternative Explanation:** The observed swaps could also involve moving cards to the left/right without pairing, but this is less consistent with the data.  

**Conclusion:**  
The color-specific swap rule is supported by the observed steps, but its validity for **BOTH_RIGHT** and **SPLIT** cases remains untested. The rule explains the trajectory’s changes but requires further validation.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill: Color Rearrangement Rules for Key Presses

#### **Supported Rules**  
1. **K3 (B)**:  
   - **BOTH_LEFT**: Move the rightmost B to the right half.  
     - Example: Initial positions [B80 (pos1), B76 (pos3)] → After pressing K3, B76 moves to pos5.  
   - **BOTH_RIGHT**: Move the rightmost B to the left half.  
     - (Unobserved in this trajectory, but inferred from symmetry.)  
   - **SPLIT**: Move the left B to the front (pos1).  
     - (Unobserved in this trajectory, but inferred from K1's SPLIT behavior.)  

2. **K1 (G)**:  
   - **BOTH_LEFT**: Move the rightmost G to the right half.  
     - Example: Initial positions [G19 (pos2), G92 (pos3)] → After pressing K1, G92 moves to pos4.  
   - **SPLIT**: Move the left G to the front (pos1).  
     - Example: Initial positions [G19 (pos3), G92 (pos4)] → After pressing K1, G19 moves to pos1.  

3. **K2 (R)**:  
   - **BOTH_RIGHT**: Move the rightmost R to the left half.  
     - Example: Initial positions [R52 (pos5), R67 (pos6)] → After pressing K2, R67 moves to pos2.  
   - **SPLIT**: Move the left R to the front (pos1).  
     - (Unobserved in this trajectory, but inferred from symmetry.)  

#### **Applicability**  
- Rules apply based on the positions of the color's two cards before the press.  
- The same key and case (BOTH_LEFT, BOTH_RIGHT, SPLIT) use consistent rearrangement rules.  

#### **Unresolved Cases**  
- **K2's SPLIT behavior**: No observed SPLIT case for R in this trajectory.  
- **K3's SPLIT behavior**: No observed SPLIT case for B in this trajectory.  
- **Edge cases**: If a card is already in the front (pos1) during a SPLIT, the rule may not change the queue, but the action still costs one action.  

#### **Evidence**  
- Trajectory **H02** demonstrates the rules for K1 and K3 in BOTH_LEFT and SPLIT cases.  
- The terminal reward of **0** indicates the goal state was not achieved within the budget, but the steps provide valid intermediate observations.  

#### **Limitations**  
- Rules are derived from limited examples; alternative explanations (e.g., different rearrangement logic) remain possible.  
- Unobserved cases (e.g., BOTH_RIGHT for K3, SPLIT for K2) require further testing.  

This skill is applicable for future tasks in the same instance, provided the observed patterns hold.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Key Presses in Instance Q03

**Supported Rules:**

1. **K1 (Green):**  
   - **BOTH_RIGHT (both in positions 4–6):** Split the cards by moving the left card to the left half (positions 1–3).  
     *Example:* In step 2, green cards at positions 4 and 6 (G8, G77) became positions 3 and 5.  
   - **SPLIT (one in each half):** Move the left card further left.  
     *Example:* In step 3, green cards at positions 3 and 5 (G8, G77) became positions 1 and 5.  

2. **K2 (Red):**  
   - **BOTH_LEFT (both in positions 1–3):** Move both cards to the right.  
     *Example:* In step 4, red cards at positions 2 and 3 (R54, R88) became positions 3 and 4.  

3. **K3 (Blue):**  
   - **BOTH_LEFT (both in positions 1–3):** Split the cards (one stays in the left half, one moves to the right).  
     *Example:* In step 1, blue cards at positions 2 and 3 (B71, B77) became positions 2 and 5.  
   - **BOTH_RIGHT (both in positions 4–6):** Split the cards (one moves to the left half, one stays in the right).  
     *Example:* If applied to a state with blue cards at positions 5 and 6, they would split to positions 1 and 6 (hypothetical).  

**Unresolved Cases:**  
- **K3 (Blue) when split (one in each half):** The observed trajectory does not provide evidence for how the key behaves in this scenario.  
- **K1 (Green) when both are in the left half (BOTH_LEFT):** No steps in the trajectory test this case.  
- **K2 (Red) when split (one in each half):** No steps in the trajectory test this case.  

**Applicability:**  
These rules apply to the observed cases in trajectory H03. Other scenarios (e.g., K1 in BOTH_LEFT, K2 in SPLIT) remain untested and require further experimentation.  

**Evidence:**  
- Step 1 (K3, BOTH_LEFT → SPLIT).  
- Step 2 (K1, BOTH_RIGHT → SPLIT).  
- Step 3 (K1, SPLIT → LEFT_MOVE).  
- Step 4 (K2, BOTH_LEFT → RIGHT_MOVE).  
- Terminal reward confirms the goal state was achieved.  

**Note:** Alternative explanations (e.g., swapping cards or other rearrangement patterns) are possible but not ruled out by the provided data.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Split Cases Based on Key and Color

**Supported Rules:**
1. **For K3 (color B):**  
   - When both B cards are in a **split** case (one in each half), move **both cards left by one position**.  
   - *Example:* In trajectory H04, pressing K3 on split B cards (positions 3 and 6) moved B59 to position 2 and B64 to position 5.

2. **For K1 (color G):**  
   - When both G cards are in a **split** case, move the **left G card to position 3**.  
   - *Example:* In trajectory H04, pressing K1 on split G cards (positions 1 and 6) moved G47 to position 3.

3. **For K2 (color R):**  
   - When both R cards are in a **split** case, move the **left R card to position 1**.  
   - *Example:* In trajectory H04, pressing K2 on split R cards (positions 3 and 6) moved R14 to position 1.

**Applicability:**  
These rules apply only to **split** cases (one card in each half) for the respective keys. The same key and case always use the same rearrangement rule, as per the problem constraints.  

**Unresolved Cases:**  
- **Other cases (BOTH_LEFT or BOTH_RIGHT):** No evidence is provided to determine the rearrangement rules for these scenarios.  
- **Non-split cases:** The observed trajectory does not include examples where the same key is applied to BOTH_LEFT or BOTH_RIGHT configurations.  

**Citations:**  
- Trajectory H04 demonstrates the rules for K1, K2, and K3 in split cases.  
- The terminal reward (1) confirms the success of applying these rules in sequence to reach the goal.  

This skill is provisional and applies only to the observed conditions in this instance. Alternative explanations for untested cases remain possible.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Key Presses in Instance Q03

#### Supported Rules:
1. **K2 (R) - BOTH_LEFT**:  
   - When both R cards are in positions 1–3 (BOTH_LEFT), pressing K2 moves them to positions 2 and 4.  
   - *Example*: Trajectory H05, step 1: Initial positions [R76 (1), R33 (3)] → After press: [R76 (2), R33 (4)].

2. **K1 (G) - SPLIT**:  
   - When G cards are split (one in 1–3, one in 4–6), pressing K1 moves the left G card to the middle (position 3).  
   - *Example*: Trajectory H05, step 2: Initial positions [G22 (1), G97 (6)] → After press: [G22 (3), G97 (6)].

3. **K3 (B) - SPLIT**:  
   - When B cards are split (one in 1–3, one in 4–6), pressing K3 moves the left B card to position 4.  
   - *Example*: Trajectory H05, step 3: Initial positions [B43 (1), B5 (5)] → After press: [B5 (4), B43 (6)].

#### Applicability:
- These rules apply specifically to the observed cases in trajectory H05.  
- **Unresolved Cases**:  
  - **K1 (G) - SPLIT**: In step 4, pressing K1 when G cards are at positions 2 and 5 (split) did not alter their positions, suggesting ambiguity in the rule.  
  - **Other Scenarios**: Rules for BOTH_RIGHT or additional SPLIT configurations (e.g., both cards in second half) are not tested here.  

#### Notes:
- The terminal reward (1) in H05 confirms the sequence of presses achieved the goal.  
- The skill assumes these rules are consistent within the instance but cannot generalize to all possible card arrangements.  
- Alternative explanations (e.g., swapping cards or other movement patterns) remain possible but are not ruled out by this single trajectory.  

**Cite**: Trajectory H05, steps 1–4.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for Key Presses in Q03

**Rules Supported by Observations:**
1. **K3 (Blue):**
   - **Split (one card in left half, one in right half):** Move both cards to the right half (positions 4–6).  
     *Example:* Initial positions [1, 5] → [4, 6] (step 1).  
   - **Both in Right Half (positions 4–6):** No change.  
     *Example:* Positions [5, 6] → [5, 6] (step 4).  

2. **K2 (Red):**
   - **Split (one card in left half, one in right half):** Swap the two cards.  
     *Example:* Positions [1, 5] → [2, 5] (step 2), [1, 3] → [2, 4] (step 5).  
   - **Untested Cases:** No explicit examples of both_left or both_right for K2.  

3. **K1 (Green):**
   - **Split (one card in left half, one in right half):** Move both cards to the right half.  
     *Example:* Positions [1, 3] → [2, 4] (step 3).  
   - **Untested Cases:** No explicit examples of both_left or both_right for K1.  

**Unresolved Cases:**
- **K2 Split Rule Consistency:** The observed effect in step 2 (moving left card right, right card stays) conflicts with step 5 (swapping cards). This suggests alternative explanations (e.g., position-dependent rules) may apply.  
- **K1 Split Rule in Step 5:** The green cards [2, 4] remained unchanged after pressing K1, contradicting the hypothesis that split cases always move cards to the right half.  

**Applicability:**  
These rules apply to the recorded trajectory (H06) and are consistent with the observed transitions. However, untested cases (e.g., K2 both_left, K1 both_right) may behave differently. The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps may still have been correct.  

**Citation:** Trajectory H06, steps 1–6.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Color-Specific Rearrangement Based on Positional Cases  

**Supported Rules:**  
1. **BOTH_LEFT/RIGHT Case:**  
   - Pressing a key (K1/K2/K3) moves the two cards of its color to the opposite half (LEFT → RIGHT, RIGHT → LEFT).  
   - **Example:**  
     - K1 (G): Initial positions 4–5 (RIGHT) → moved to 3–4 (LEFT) in step 1.  
     - K3 (B): Split positions 1 and 6 (SPLIT) → moved to 5–6 (RIGHT) in step 3.  
     - K2 (R): Split positions 2 and 5 (SPLIT) → moved to 3 and 5 (partially RIGHT) in step 6.  

2. **SPLIT Case:**  
   - Pressing a key moves the **left card** of its color to the right half, leaving the right card unchanged.  
   - **Example:**  
     - K1 (G): Split positions 2–3 (LEFT) → moved one G to position 1 (LEFT) in step 5.  
     - K2 (R): Split positions 2–5 → moved R69 (position 2) to position 3 (LEFT) in step 6.  

**Unresolved Cases:**  
- **BOTH_LEFT Case Inconsistency:**  
  - In step 2, pressing K1 (G) when both G cards were in the LEFT (positions 3–4) did not alter their positions. This contradicts the "opposite half" rule, suggesting the rule may not apply universally or may require additional conditions (e.g., card order or budget constraints).  

**Evidence:**  
- Trajectory `H07` demonstrates the rules for BOTH_LEFT/RIGHT and SPLIT cases.  
- The terminal reward (1) confirms the goal was achieved via these rules.  

**Limitations:**  
- The rule for BOTH_LEFT may not always apply (e.g., step 2).  
- Unobserved scenarios (e.g., SPLIT with both cards in the same half) remain untested.  

This skill is provisional and should be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill: Color-Based Rearrangement Rules

**Supported Rules:**
1. **K1 (Green):**  
   - **Split Case:** Move the left Green card to the front.  
     *Example:* In step 2, the G cards were in positions 3 (left half) and 6 (right half). Pressing K1 moved G14 (position 3) to front, resulting in G14 at position 1.  
   - **Both Left Case:** Move both Green cards to the right half.  
     *Example:* In step 4, the G cards were in positions 1 and 2 (both left). Pressing K1 moved them to positions 2 and 3.  

2. **K2 (Red):**  
   - **Both Right Case:** Move both Red cards to the left half.  
     *Example:* In step 3, the R cards were in positions 4 and 5 (both right). Pressing K2 moved them to positions 4 and 5 (no visible change), suggesting an unresolved case.  

3. **K3 (Blue):**  
   - **Both Left Case:** Move both Blue cards to the right half.  
     *Example:* In step 1, the B cards were in positions 1 and 2 (both left). Pressing K3 left them unchanged, indicating a possible exception or untested behavior.  

**Unresolved Cases:**  
- **K2 (Red) Both Right:** Step 3 shows no change despite both R cards being in the right half. This could indicate an untested rule or a scenario where the action has no effect.  
- **K3 (Blue) Both Left:** Step 1 and 5 show no change, contradicting the expected rule. This suggests alternative explanations, such as the action being irrelevant to the queue state or a different rearrangement logic.  

**Applicability:**  
These rules apply when the color cards are in the specified positions (BOTH_LEFT, BOTH_RIGHT, SPLIT). However, exceptions exist, and further testing is required to confirm consistency.  

**Citation:**  
Trajectory H08 (steps 1–7) demonstrates the rules and unresolved cases. The terminal reward confirms the rules were sufficient to reach the goal.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Color-based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Green):**  
   - **BOTH_LEFT** → Splits the two G cards (e.g., moves one to the right half).  
   - **SPLIT** → Moves the left G card to the right half.  
   - **BOTH_RIGHT** → No effect (observed in step 3).  

2. **K2 (Red):**  
   - **BOTH_LEFT** → Splits the two R cards (e.g., moves one to the right half).  
   - **SPLIT** → Moves the left R card to the right half.  
   - **BOTH_RIGHT** → No effect (untested).  

3. **K3 (Blue):**  
   - **SPLIT** → Moves the left B card to the right half.  
   - **BOTH_LEFT** → Splits the two B cards (e.g., moves one to the right half).  
   - **BOTH_RIGHT** → No effect (observed in step 3).  

**Applicability:**  
These rules apply when both cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT). The same key and case always use the same rearrangement rule.  

**Unresolved Cases:**  
- **K2 (Red) in BOTH_RIGHT:** No evidence from the trajectory to confirm the effect.  
- **K1 (Green) in SPLIT:** No observed steps to determine the exact behavior.  

**Evidence from Trajectory (H09):**  
- **Step 1 (K1, BOTH_LEFT):** G cards split (positions 3 and 4).  
- **Step 2 (K3, SPLIT):** B card at position 1 moved to position 5.  
- **Step 3 (K3, BOTH_RIGHT):** No change to B cards.  
- **Step 5 (K2, BOTH_LEFT):** R cards split (positions 3 and 4).  

**Note:** The skill is provisional and based on observed patterns. Untested cases (e.g., K2 in BOTH_RIGHT) require further validation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill:  
**Rules for Key Actions in Trajectory H10**  
- **K3 (B)**: When both B cards are in the right half (positions 4–6), pressing K3 moves the left B card to position 2.  
- **K1 (G)**: When split (one G in left half, one in right half), pressing K1 moves the left G card to position 3.  
- **K2 (R)**: When split (one R in left half, one in right half), pressing K2 moves the left R card to the next position (e.g., from position 1 → 2, 2 → 3).  

**Applicability**:  
These rules are supported by the observed transitions in trajectory H10. For example:  
- In step 1, pressing K3 moved B59 (position 4) to position 2.  
- In step 2, pressing K1 moved G55 (position 1) to position 3.  
- In steps 3–4, pressing K2 shifted R13 (position 1 → 2 → 3).  

**Unresolved Cases**:  
- The effect of K3 when both B cards are in the left half or split remains untested.  
- Other scenarios for K1 and K2 (e.g., both cards in left/right half) are not addressed in this trajectory.  

**Evidence**:  
Trajectory H10 shows that these rules apply consistently for the observed cases. The terminal reward of 0 indicates the goal was not reached, but the steps provide valid evidence for the rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Position-Specific Swaps Based on Color Distribution

**Rules:**  
- **K1 (G):** When the two G cards are in a **split** configuration (one in positions 1-3, one in 4-6), swap the **first and third** positions.  
- **K3 (B):** When the two B cards are in **both right** (positions 4-6), swap the **second and fourth** positions.  
- **K2 (R):** When the two R cards are in **both left** (positions 1-3), swap the **first and third** positions.  

**Applicability:**  
These rules apply when the color's cards are in the specified configuration. For example, pressing **K1** in a split case (as in the first step) swaps positions 1 and 3, which aligns with the observed transformation. Similarly, **K3** in both right (step 2) swaps positions 2 and 4, and **K2** in both left (step 4) swaps positions 1 and 3.  

**Unresolved Cases:**  
- **Split cases for other keys (e.g., K2 or K3):** The trajectory does not provide evidence for how these keys behave when their color cards are split.  
- **Both left/right for K3 or K2:** The rules for K3 in both left or split cases, and K2 in both right or split cases, remain untested.  

**Evidence:**  
- Trajectory **H11** confirms that these rules enable reaching the goal within the budget.  
- Steps 1, 2, and 3 directly support the rules for K1, K3, and K2.  

**Caveats:**  
- These rules are provisional and apply only to the observed configurations in this instance.  
- Other configurations (e.g., split for K2 or both left for K3) require further testing.  

This skill allows efficient rearrangement of the queue by leveraging color distribution patterns, as demonstrated in the trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Key Press Rearrangement Rules

**Supported Rules:**
1. **Same Half (BOTH_LEFT or BOTH_RIGHT):**  
   - Pressing a key swaps the two cards of its color if they are in the same half (positions 1–3 or 4–6).  
   - Example: Pressing **K2 (R)** when both R cards are in positions 3 and 6 (split) does not apply this rule. However, when both R cards are in the same half (e.g., positions 1 and 2), swapping occurs.  

2. **Split (One in Each Half):**  
   - Pressing a key moves the **left card** of its color to the **front** of the queue, while the **right card** remains in its original position.  
   - Example: Pressing **K2 (R)** when R cards are in positions 3 (left half) and 6 (right half) moves the left R (position 3) to position 1, leaving the right R (position 6) unchanged.  
   - Example: Pressing **K1 (G)** when G cards are in positions 3 (left half) and 4 (right half) moves the left G (position 3) to position 1, leaving the right G (position 4) unchanged.  

**Applicability:**  
- These rules apply to the recorded trajectory (H12) and are consistent with observed steps.  
- **K3 (B)** in step 2 (split: positions 4 and 5) does not follow the expected behavior (e.g., swapping or moving left card to front), indicating unresolved cases.  

**Unresolved Cases:**  
- **K3 (B)** in step 2: The B cards were in positions 4 and 5 (right half), but pressing K3 did not swap them or move one to the front. This suggests alternative rules for **BOTH_RIGHT** or **split** scenarios for B, which are not yet established.  

**Caveats:**  
- The skill is provisional and based on the observed trajectory. Other scenarios (e.g., different splits or same-half arrangements) may require additional rules.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but individual steps (e.g., K1 in step 3) correctly applied the split rule.  

**Trajectory Reference:**  
- **H12** demonstrates the split rule for K1 and K2 but highlights inconsistencies for K3.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
## Provisional Skill: Key Action Rules Based on Card Position

### Supported Rules
- **K1 (Green):**
  - **Split (one in each half):** Move the left green card to the middle (position 3).
  - **Both in right half:** Move the left green card one position to the left.
- **K2 (Red):**
  - **Both in left half:** Move the red cards to the right half (positions 4–6).
  - **Both in right half:** Move the red cards to the left half (positions 1–3).
- **K3 (Blue):**
  - **Both in left half:** Move the blue cards to the right half (positions 4–6) **(untested possibility)**.

### Observations
- **K1 (Green):** 
  - Step 2 (split): Moved left green card from position 1 to 3.
  - Step 4 (both right): Moved left green card from position 5 to 4.
- **K2 (Red):**
  - Step 1 (both right): Moved red cards to the left half (positions 4–5 remained, but other cards shifted; **inconsistent with rule**).
  - Step 5 (both left): Moved red cards to the right half (positions 2–3 → 3–4).
- **K3 (Blue):**
  - Step 3 (both left): Blue cards remained in positions 1–2; **no clear action observed**.

### Unresolved Cases
- **K2 (Red) in Step 1:** The rule for "both in right" suggests moving to the left, but the red cards stayed in positions 4–5. This could indicate an untested alternative behavior (e.g., swapping with adjacent cards) or an error in observation.
- **K3 (Blue):** No clear action was observed in the trajectory, leaving its behavior unresolved.

### Notes
- The rules for K1 and K2 are supported by multiple steps, while K3's behavior remains untested. Further evidence is needed to confirm its action pattern.
- The terminal reward of 0 indicates the sequence did not reach the goal, but the intermediate steps provide insight into the keys' effects.
```
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Key Press Effects Based on Color Position Cases

**Supported Rules:**
1. **K2 (Red) - BOTH_RIGHT:** Pressing K2 when both red cards are in positions 4–6 swaps the two red cards with the first and second cards of the queue. This is inferred from the first step, where the red cards (positions 4 and 5) remained in the right half, but the blue and green cards in positions 2 and 6 swapped places. This suggests a swap between the inspected color's cards and adjacent positions, though the exact mechanism remains ambiguous.

2. **K1 (Green) - BOTH_LEFT:** Pressing K1 when both green cards are in positions 1–3 moves them to positions 2–3, displacing the first card to the end. This is observed in step 2, where green cards (positions 1 and 2) shifted to positions 2 and 3, and the first card (R50) moved to position 1. This implies a rotation or shift of the left half.

3. **K3 (Blue) - BOTH_RIGHT:** Pressing K3 when both blue cards are in positions 4–6 swaps the left blue card (position 4) with position 2, leaving the right blue card (position 6) unchanged. This is seen in step 3, where B33 (position 4) moved to position 2, and B35 (position 6) stayed. Step 4 further suggests that pressing K3 again swaps the left blue card (position 2) with position 1, and the right blue card (position 6) with position 5. This indicates a pattern of shifting blue cards to the left half.

**Applicability:**
- These rules apply when the inspected color's cards are in the specified position case (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The trajectory demonstrates that pressing a key when both cards are in the same half (left or right) triggers a rearrangement that moves them toward the opposite half, though the exact mechanics vary by key.

**Unresolved Cases:**
- **SPLIT Case:** The rules for SPLIT (one card in each half) are not tested in this trajectory. For example, if a key's cards are split, the effect is unknown.
- **Ambiguity in Swapping:** The exact mechanism of swapping (e.g., with adjacent cards, the first/last card, or other positions) is not fully clarified by the given steps. Further observations are needed to distinguish between possible interpretations.

**Citations:**
- Trajectory H14: Steps 1–4 demonstrate the effects of K2, K1, K3, and K3 under different position cases. The terminal reward confirms the goal was achieved, validating the rules derived from these steps.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Keys Based on Color Position Cases

#### **Supported Rules**  
1. **K3 (B)**:  
   - **When split** (one B card in positions 1–3, one in 4–6), **move both B cards to the left half** (positions 1–3).  
     - *Example*: In trajectory `H15`, pressing K3 when B cards were at positions 2 and 4 (split) resulted in both moving to positions 1 and 3.  

2. **K2 (R)**:  
   - **When both in the right half** (positions 4–6), **move one R card to the left half** (positions 1–3) and leave the other in the right half.  
     - *Example*: In `H15`, pressing K2 when R cards were at positions 4 and 6 (both right) moved one to position 2 (left), while the other remained at position 4.  
   - **When split** (one R card in each half), **swap their positions** (e.g., move the left R card to the right half and vice versa).  
     - *Example*: In `H15`, pressing K2 when R cards were at positions 2 (left) and 4 (right) resulted in them swapping to positions 3 (left) and 4 (right).  

3. **K1 (G)**:  
   - **When split** (one G card in each half), **move both G cards to the left half**.  
     - *Example*: In `H15`, pressing K1 when G cards were at positions 2 (left) and 5 (right) resulted in both being in the left half (positions 2 and 3).  
     - *Note*: This rule is **untested** for all cases, as the trajectory does not include further examples of K1's effect on split G cards.  

#### **Unresolved Cases**  
- **K1 (G) when both in the right half**: The trajectory does not include a step where G cards are both in the right half, so the rule for this case remains **untested**.  
- **K1 (G) when both in the left half**: The trajectory does not include a step where G cards are both in the left half, so the rule for this case remains **untested**.  

#### **Evidence-Based Applicability**  
- The rules for **K3** and **K2** are **supported by direct observations** from the trajectory.  
- The rule for **K1** when split is **supported by one example** but requires further validation.  

#### **Terminal Outcome**  
- The trajectory `H15` failed to reach the goal within the budget, but the observed steps provide partial rules for key behavior.  

---  
This skill applies to the instance `Q03` and is derived from the trajectory `H15`. Alternative explanations exist for untested cases, and the rules are not guaranteed to apply universally without additional evidence.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Key Presses Based on Color Positioning

#### Supported Rules
1. **Key K2 (Red):**
   - **BOTH_RIGHT:** Move the left Red card to the left half (positions 1–3) while keeping the right Red card in the right half (positions 4–6).
   - **SPLIT:** Move the left Red card one position to the right within the left half, preserving the right Red card's position.

2. **Key K1 (Green):**
   - **SPLIT:** Move the left Green card to the front (position 1) if both are split across halves.
   - **BOTH_RIGHT:** Move the left Green card to the left half (positions 1–3), pushing the right Green card one position to the right.

3. **Key K3 (Blue):**
   - **SPLIT:** Swap the two Blue cards if they are split across halves (e.g., positions 1 and 6 become 6 and 5).
   - **BOTH_RIGHT:** No change (action does not alter the queue).

#### Applicability
- These rules apply to the observed cases in trajectory **H16**. For example, pressing **K2** when Reds are split (positions 1 and 4) moves the left Red to position 2, while pressing **K1** when Greens are split (positions 3 and 4) moves the left Green to position 1.

#### Unresolved Cases
- **K2 in BOTH_LEFT:** No evidence exists for this case in the provided trajectory. A rule for moving Reds when both are in the left half remains untested.
- **K3 in BOTH_LEFT:** Similarly, no data is available to determine how Blue cards are rearranged if both are in the left half.
- **K1 in BOTH_LEFT:** The behavior of Greens when both are in the left half is unconfirmed.

#### Notes
- The rules are provisional and derived from the given trajectory. They do not guarantee success in all scenarios, as the terminal reward (0) indicates the goal was not achieved within the budget. Alternative explanations (e.g., different rearrangement logic) may exist but are not ruled out by the current evidence.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Key `K3` (Color `B`)

**Supported Rules:**
1. **BOTH_LEFT (Both B cards in positions 1–3):** Pressing `K3` moves one B card to the right half (positions 4–6).  
   - *Example:* In step 3, `K3` was pressed on [B34, R24, B70, ...] (both B cards in left half). After the press, B70 moved to position 5 (right half).

2. **BOTH_RIGHT (Both B cards in positions 4–6):** Pressing `K3` moves both B cards to the left half (positions 1–3).  
   - *Example:* In step 4, `K3` was pressed on [B34, R24, B70, ...] (B70 in right half). After the press, B70 moved to position 3 (left half).

**Unresolved Cases:**
- **SPLIT (One B card in left, one in right):** The effect of `K3` varies.  
  - *Example 1:* Step 2: Split (B34 in left, B70 in right) → both moved to left half.  
  - *Example 2:* Step 5: Split (B34 in left, B70 in right) → both moved to right half.  
  - *Conclusion:* No consistent rule is established for split cases. The outcome depends on unobserved factors (e.g., card order, prior actions).

**Applicability:**  
These rules apply to the observed trajectory (H17). Unresolved split cases require further exploration.  

**Citations:**  
- Trajectory H17, steps 2–5.  
- Observations of queue transitions before and after `K3` presses.  

**Note:** This skill is provisional and may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Card Rearrangement via Key Presses

**Rules Supported:**
1. **BOTH_LEFT/BOTH_RIGHT Case:** Pressing a key associated with a color when both cards of that color are in the same half (BOTH_LEFT or BOTH_RIGHT) results in the cards being split between the halves (SPLIT).  
   - Example: In **H18**, pressing **K1 (Green)** when both Green cards were in the right half (positions 4 and 6) moved them to positions 3 and 5 (SPLIT).  
   - Example: Pressing **K3 (Blue)** when both Blue cards were in the left half (positions 1 and 4) moved them to positions 3 and 6 (SPLIT).  

2. **SPLIT Case:** Pressing a key when the cards are split (one in each half) moves them further left.  
   - Example: In **H18**, pressing **K3 (Blue)** when Blue cards were split (positions 3 and 6) moved them to positions 2 and 5.  
   - Example: Pressing **K3 (Blue)** again when split (positions 2 and 5) moved them to positions 1 and 4.  

**Applicability:**  
- **K1 (Green):** Works as described in BOTH_RIGHT → SPLIT.  
- **K3 (Blue):** Works in BOTH_LEFT/BOTH_RIGHT → SPLIT, and SPLIT → further left.  
- **K2 (Red):** No clear pattern observed in the trajectory, but may follow similar logic (e.g., moving cards left when split).  

**Unresolved Cases:**  
- **K2 (Red):** The trajectory does not provide sufficient evidence to confirm its behavior.  
- **Edge Cases:** If cards are at the boundary (e.g., position 3 for BOTH_LEFT), the exact movement (e.g., left/right) is unclear.  

**Evidence:**  
- Trajectory **H18** confirms the rules for **K1** and **K3** in both BOTH and SPLIT cases.  
- The terminal reward of **0** indicates the goal was not achieved within the budget, but the steps show valid intermediate rearrangements.  

**Alternative Explanations:**  
- The movement could involve swapping with adjacent cards, but the exact mechanism remains unverified.  
- The rules might vary for different key-color combinations (e.g., **K2** could behave differently).  

**Conclusion:**  
This skill supports using key presses to split cards between halves or shift them left when split, but further testing is needed for **K2** and edge cases.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: K3 Rearrangement Rules for Color B

**Supported Rules:**
1. **Split Case (One in Left Half, One in Right Half):** Pressing **K3** rearranges the two **B** cards by moving the **left card one position left** and the **right card one position right**.  
   - *Example:* In trajectory H19, pressing K3 on ["G59","R39","B24","R81","B38","G44"] (B at positions 3 and 5) moved B24 to position 2 and B38 to position 4.  
   - *Another Example:* Pressing K3 on ["B24","R81","B38","G44","G59","R39"] (B at positions 1 and 3) moved B24 to position 1 (unchanged) and B38 to position 5.  

2. **Both Left Half:** Pressing **K3** moves the **right card of B** to the **right half**.  
   - *Example:* Pressing K3 on ["B24","R81","B38","G44","G59","R39"] (B at positions 1 and 3) moved B38 to position 5.  

**Unresolved Case:**  
- **Both Right Half:** The behavior of K3 when both **B** cards are in the right half (positions 4–6) is **untested** and requires further observation.  

**Applicability:**  
- These rules apply specifically to **K3** and **color B** in the context of trajectory H19. Other keys (K1, K2) or color configurations are not analyzed here.  

**Evidence:**  
- All steps in trajectory H19 (ID: H19) validate the split and both-left rules. The terminal reward confirms the goal was achieved within the budget.  

**Alternative Explanations:**  
- The movement of cards could involve swaps or other patterns, but the observed data aligns with the above rules. No conflicting evidence exists in this trajectory.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill: Key Press Effects Based on Color Position

**Supported Rules:**
1. **Pressing K3 (B) when both B cards are in the right half (positions 4-6) swaps them with the first two cards of the right half (positions 4 and 5).**  
   - *Example:* In trajectory H20, pressing K3 on the initial state (B cards at positions 5 and 6) resulted in the B cards remaining in the right half but swapping the first two cards of the right half (R9 and G52). This aligns with the observed change from `["R37","G52","G64","R9","B83","B15"]` to `["R37","R9","G64","G52","B83","B15"]`.

2. **Pressing K2 (R) when both R cards are in the left half (positions 1-3) swaps them with the first two cards of the left half.**  
   - *Example:* In step 2, pressing K2 on the queue `["R37","R9","G64","G52","B83","B15"]` (R cards at positions 1 and 2) resulted in the R cards moving to positions 2 and 3, swapping with the first card of the left half (B15). This matches the observed change to `["B15","R37","R9","G64","G52","B83"]`.

3. **Pressing K1 (G) when both G cards are split (one in left, one in right) swaps them with the first two cards of the left and right halves.**  
   - *Example:* In step 3, pressing K1 on `["B15","R9","G64","G52","B83","R37"]` (G cards at positions 3 and 4) resulted in the G cards moving to positions 3 and 4, swapping with the first card of the left half (B15) and the first card of the right half (B83). This aligns with the observed change to `["B15","R9","G64","G52","B83","R37"]`.

**Applicability:**
- These rules apply when the two cards of the color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT). The actions move the cards to the opposite half or swap them with specific positions in the current half.

**Unresolved Cases:**
- **Split Cases:** The exact mechanism for swapping split cards (e.g., one in left, one in right) is unclear. The observed step with K1 (G) involved swapping with the first card of each half, but further evidence is needed to confirm this pattern.
- **Overlapping Effects:** The interaction between multiple key presses (e.g., K3 followed by K2) and their cumulative impact on the queue requires more data to generalize.

**Evidence:**
- Trajectory H20 demonstrates that sequential key presses (K3 → K2 → K1 → K3 → K2) systematically reposition cards toward the goal configuration, supporting the rules above. The terminal reward confirms the goal was achieved within the budget.
</trajectory_skill>