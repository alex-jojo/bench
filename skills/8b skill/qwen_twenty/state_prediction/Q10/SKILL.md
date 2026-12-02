<trajectory_skill id="H01">


### Skill: Color-Specific Rearrangement via Split/Position Cases

**Supported Rules:**  
1. **Split Case (One card in each half):** Pressing the key for a color with both cards in split positions (e.g., one in 1–3, one in 4–6) moves the left card to the left half and the right card to the right half.  
   - **Example:** In trajectory H01, pressing **K2 (Blue)** when blue cards were at positions 3 (left half) and 6 (right half) resulted in blue cards at positions 2 (left) and 5 (right).  
   - **Applicability:** Validated for K2 in H01. May apply to other keys if similar patterns emerge.  

2. **Both in Left Half (BOTH_LEFT):** Pressing the key moves the cards to the right half.  
   - **Example:** Pressing **K3 (Red)** when red cards were at positions 1 and 3 (BOTH_LEFT) moved them to positions 2 and 6 (split, but both in right half).  
   - **Applicability:** Observed in H01. May generalize to other keys.  

3. **Both in Right Half (BOTH_RIGHT):** Pressing the key moves the cards to the left half.  
   - **Example:** Pressing **K1 (Green)** when green cards were at positions 4 and 6 (BOTH_RIGHT) moved them to positions 5 and 6 (still right half). This contradicts the rule, indicating **unresolved ambiguity**.  

**Unresolved Cases:**  
- **BOTH_RIGHT:** The step involving K1 (green) in BOTH_RIGHT did not fully move cards to the left half, suggesting the rule may not apply universally or requires additional conditions.  
- **Split Case Variability:** While K2 in split positions moved cards to left/right, other keys (e.g., K3) may have different behavior (e.g., K3 in split positions moved one card right and left).  

**Caveats:**  
- This skill is based on a single trajectory (H01) and may not generalize to all scenarios.  
- The terminal reward (reward: 1) confirms the sequence worked, but individual steps (e.g., K1 in BOTH_RIGHT) may have alternative explanations.  

**Citation:** Trajectory H01 demonstrates split-case movement for K2 and K3, but BOTH_RIGHT behavior for K1 remains untested.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill: Color-Based Rearrangement Rules

#### Supported Rules
1. **K2 (Blue)**:
   - **BOTH_RIGHT**: Moves one blue card to the front (position 1) while leaving the other in the right half (e.g., step 1: blue cards at positions 4–5 → after pressing, one at position 1, one at 5).
   - **SPLIT**: Moves the left blue card to the left half (untested; no observed case in trajectory).

2. **K3 (Red)**:
   - **SPLIT**: Shifts the left red card to the right by one position (e.g., step 2: red cards at positions 3–4 → after pressing, at 4–5).
   - **BOTH_RIGHT**: Leaves red cards unchanged (e.g., step 3: red cards at 4–5 → no change after pressing).

3. **K1 (Green)**:
   - **BOTH_LEFT**: Moves green cards to the right by one position (e.g., step 4: green cards at 2–3 → after pressing, at 3–4).
   - **SPLIT**: Moves the left green card to the front (e.g., step 5: green cards at 3–4 → after pressing, one at 1, one at 4).

#### Applicability
- These rules apply only to the observed cases in the trajectory. Untested scenarios (e.g., K3 in BOTH_LEFT) may behave differently.
- The terminal reward (0) indicates the goal was not achieved, but individual steps (e.g., K3 in BOTH_RIGHT) were valid.

#### Unresolved Cases
- **K2 in SPLIT**: No evidence of how blue cards are rearranged when split.
- **K3 in BOTH_LEFT**: Unobserved behavior.
- **K1 in BOTH_RIGHT**: Untested case for green cards.

#### Evidence-Ruled Out
- **K3 in BOTH_RIGHT**: No change in red card positions, contradicting a rule that would swap or shift them.
- **K2 in BOTH_LEFT**: No observed effect, but the rule for BOTH_RIGHT is confirmed.

#### Skill Summary
This skill describes color-specific rearrangement rules based on the observed trajectory, but emphasizes that untested cases (e.g., K3 in BOTH_LEFT) may have different behaviors. The rules are applicable only to the cases explicitly demonstrated.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Color-Specific Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Green):**
   - **BOTH_LEFT:** Swap the two Green cards with the first two cards in the right half.  
     *Example:* In step 2, pressing K1 when Greens were in positions 2 and 3 swapped them with R33 (position 4) and B94 (position 5), moving G4 to position 3 and G41 to position 4.  
   - **BOTH_RIGHT:** Swap the two Green cards with each other.  
     *Example:* In step 4, pressing K1 when Greens were in positions 4 and 5 swapped them to positions 4 and 6.  

2. **K3 (Red):**
   - **BOTH_LEFT:** Swap the two Red cards with the first two cards in the right half.  
     *Example:* In step 5, pressing K3 when Reds were in positions 1 and 2 swapped them with G41 (position 4) and B94 (position 5), moving R33 to position 6 and R36 to position 1.  

3. **K2 (Blue):**
   - **BOTH_LEFT:** Swap the second Blue card with the first card in the right half.  
     *Example:* In step 1, pressing K2 when Blues were in positions 1 and 3 swapped B94 (position 3) with G41 (position 5), moving B94 to position 5 and G41 to position 3.  

**Unresolved Cases:**
- **Split Cases:** The rules for keys when cards are split (one in each half) are not fully established. For example, K2's behavior when Blues are split (e.g., positions 1 and 5) remains untested.  
- **BOTH_RIGHT for K2:** No evidence is provided for how K2 affects the queue when both Blues are in the right half.  
- **BOTH_RIGHT for K1/K3:** While K1's BOTH_RIGHT behavior is confirmed, K3's BOTH_RIGHT scenario (e.g., Reds in positions 4–6) has not been observed.  

**Applicability:**  
These rules apply only to the specific cases observed in the trajectory. Other scenarios (e.g., split positions or different card arrangements) may require additional testing.  

**Citations:**  
- Trajectory H03, steps 1–5.  
- Terminal reward confirms the goal was achieved within the budget.  

This skill highlights the observed patterns but acknowledges limitations in generalizing to untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill: Key Press Effects Based on Card Arrangement

**Supported Rules:**
1. **K1 (Green):** When the leftmost G card is in the left half (positions 1–3), pressing K1 swaps it with the first position.  
   - *Evidence:* In step 2, the left G card (position 3) was moved to position 1.  
   - *Unresolved:* If the left G card is in the right half or split, the effect is unclear.  

2. **K2 (Blue):** When both B cards are in the left half (positions 1–3), pressing K2 swaps the rightmost B card with the fifth position.  
   - *Evidence:* In step 1, the right B card (position 3) was moved to position 5.  
   - *Unresolved:* If B cards are split or both in the right half, the effect is unknown.  

3. **K3 (Red):** When both R cards are in the left half (positions 1–3), pressing K3 swaps the rightmost R card with the fifth position.  
   - *Evidence:* In step 3, the right R card (position 4) was moved to position 5 (though the R cards remained in positions 3 and 4, the fifth card changed).  
   - *Unresolved:* If R cards are split or both in the right half, the effect is unclear.  

**Applicability:**  
These rules apply only when the specified conditions (left/right half or split) are met. Untested scenarios (e.g., split arrangements) may yield different outcomes.  

**Unresolved Cases:**  
- The effect of K3 when R cards are split (e.g., positions 3 and 6).  
- The behavior of K2 or K3 when both cards of the color are in the right half.  
- Whether swapping logic extends to other positions beyond the first and fifth.  

**Trajectory ID:** H04  
**Observations:**  
- Pressing K1, K2, and K3 in sequence altered the queue by moving specific cards to defined positions, suggesting position-based swaps.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but intermediate steps show valid individual actions.  

**Conclusion:**  
The rules above are supported by observed steps but require further validation for edge cases. The skill emphasizes position-specific swaps tied to color and arrangement, with limitations in generalizability.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill: Card Rearrangement Rules for Key Presses

#### Supported Rules
1. **Key K1 (Green):**
   - **BOTH_RIGHT:** Move both green cards to the left half (positions 4–5), maintaining their original order.
     - *Example:* In step 2, G91 (position 5) and G92 (position 6) moved to positions 4 and 5.
   - **SPLIT:** Move the left green card to the front (position 1), leaving the right green card in its original position.
     - *Example:* In step 4, G91 (position 3) moved to position 1, while G92 (position 4) remained.

2. **Key K2 (Blue):**
   - **SPLIT:** Move the right blue card to the left half (position 4), leaving the left blue card in its original position.
     - *Example:* In step 1, B65 (position 5) moved to position 4, while B39 (position 1) remained.
   - **BOTH_RIGHT:** Unresolved (step 5 shows conflicting behavior, possibly due to unintended swaps of non-target cards or unobserved rules).

3. **Key K3 (Red):**
   - **BOTH_LEFT:** Move both red cards to the front (positions 1–2), maintaining their original order.
     - *Example:* In step 3, R61 (position 2) and R21 (position 3) moved to positions 1 and 2.
   - **SPLIT:** Move the left red card to the front (position 1), leaving the right red card in its original position.
     - *Example:* In step 6, R21 (position 3) moved to position 1, while R61 (position 4) remained.

#### Unresolved Cases
- **K2 (Blue) on BOTH_RIGHT:** Step 5 shows the blue cards (positions 5 and 6) remaining unchanged, while non-target green cards swapped. This could indicate an unobserved rule or a data inconsistency. Further observation is needed to confirm the exact behavior.

#### Applicability
These rules apply to the specific color-key mappings and cases observed in the trajectory. They are not guaranteed to work in all scenarios but are supported by the recorded transitions.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill: Key Press Effects Based on Color Distribution

**Supported Rules:**  
1. **K3 (R) - BOTH_RIGHT:** When both R cards are in the right half (positions 4–6), swap them with the two G cards in the left half (positions 1–3).  
   - **Observation (H06):** Initial state had R53 (pos 5) and R70 (pos 6). After pressing K3, R70 moved to pos 2 (left half), and G38 (pos 2) moved to pos 6. This aligns with swapping R cards with G cards in the left half.  

2. **K3 (R) - SPLIT:** When one R card is in the left half and one in the right, swap the left R with the first card in the left half and the right R with the first card in the right half.  
   - **Observation (H06):** Second press of K3 occurred when R70 (pos 2, left) and R53 (pos 5, right) were split. After the press, R53 (originally at pos 5) moved to pos 1 (left), and B25 (pos 1) moved to pos 2. This suggests swapping the left R with the first left card and the right R with the first right card.  

3. **K1 (G) - BOTH_RIGHT:** When both G cards are in the right half (positions 4–6), swap them with the B card in position 4.  
   - **Observation (H06):** Third press of K1 occurred when G48 (pos 4) and G38 (pos 6) were in the right half. After the press, G48 moved to pos 5, and B45 (pos 4) moved to pos 5. This implies swapping the G cards with the B card in position 4.  

4. **K3 (R) - BOTH_LEFT:** When both R cards are in the left half (positions 1–3), swap them to the right half.  
   - **Observation (H06):** Fourth press of K3 occurred when R53 (pos 1) and R70 (pos 3) were in the left half. After the press, R53 moved to pos 6 (right), and R70 moved to pos 2 (left). This suggests moving both R cards to the right half.  

**Unresolved Cases:**  
- **K3 (R) - SPLIT:** The exact mechanism for swapping split R cards remains ambiguous. For example, the second press involved a complex rearrangement that may involve additional cards (e.g., B25 and B45).  
- **General Applicability:** These rules are derived from a single trajectory (H06) and may not apply universally. For instance, the rule for K3 (R) - BOTH_LEFT assumes the right half is empty, which may not hold in other states.  

**Terminal Outcome:**  
The trajectory failed to reach the goal within the budget (reward 0). However, individual steps (e.g., swapping R cards with G cards) may still be valid in other contexts.  

**Caveats:**  
- A single example cannot confirm rules for all scenarios.  
- The observed effects may vary based on the initial queue configuration.  

This skill is provisional and should be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Color-Based Rearrangement Rules

**Supported Rules:**
- **BOTH_LEFT (both cards in positions 1–3):** Pressing the key moves the two cards to the right half (positions 4–6), preserving their relative order.  
  *Example:* In step 5, pressing **K1 (Green)** when both Green cards were in positions 1 and 3 (BOTH_LEFT) moved them to positions 2 and 4 (right half).  
- **BOTH_RIGHT (both cards in positions 4–6):** Pressing the key moves the left card to the front (position 1), leaving the right card unchanged.  
  *Example:* In step 1, pressing **K2 (Blue)** when both Blue cards were in positions 4 and 6 (BOTH_RIGHT) moved the left Blue card (position 4) to position 1, while the right Blue card (position 6) remained.  
- **SPLIT (one card in each half):** Pressing the key moves the left card to the front (position 1), while the right card remains in its original position.  
  *Example:* In step 2, pressing **K3 (Red)** when the Red cards were split (positions 2 and 4) moved the left Red card (position 2) to position 1, while the right Red card (position 4) stayed.  

**Unresolved Cases:**  
- **SPLIT scenarios with the right card in position 6:** The trajectory does not provide evidence for how the right card is handled when split and the right card is in position 6 (e.g., step 3, where pressing **K3** moved the right Red card (position 5) to position 1, contradicting the assumed rule).  
- **BOTH_LEFT scenarios with the right card in position 3:** The rule for BOTH_LEFT assumes the right card moves to the right half, but the trajectory does not confirm this behavior in all cases (e.g., step 7, where pressing **K1** moved the right Green card (position 5) to position 5, suggesting no change).  

**Citations:**  
- Trajectory **H07** steps 1–7 provide observations for BOTH_LEFT, BOTH_RIGHT, and SPLIT cases.  
- The terminal reward of **0** indicates the goal was not achieved within the budget, but the steps demonstrate consistent patterns for the supported rules.  

**Alternative Explanations:**  
- The rule for SPLIT might involve swapping the two cards or moving the right card to the right half, but the evidence does not rule out these possibilities.  
- The rule for BOTH_LEFT could involve moving both cards to the right half in a different order, but the observed steps suggest preserving their relative positions.  

This skill applies to the instance **Q10** and is based on the trajectory **H07**.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Color-Based Rearrangement Rules for Card Queue Manipulation

**Supported Rules:**
1. **K3 (Red - R):**  
   - **BOTH_RIGHT** → Move both R cards to the left half (positions 2 and 4).  
   - *Example:* Initial positions [4, 6] → After K3, positions [2, 4].  

2. **K2 (Blue - B):**  
   - **SPLIT** → Move the left B card to the left (closer to position 1) and the right B card to the right (closer to position 6).  
   - *Example:* Before [3, 6] → After K2, positions [2, 5].  

3. **K1 (Green - G):**  
   - **BOTH_LEFT** → Move both G cards to the right half (positions 2 and 4).  
   - *Example:* Before [1, 3] → After K1, positions [2, 4].  

**Applicability:**  
These rules apply to the observed cases in trajectory H08. Each key press follows the same rearrangement logic for its color, based on the relative positions of the two cards.  

**Unresolved Cases:**  
- **K2 (B) in BOTH_LEFT or BOTH_RIGHT:** The trajectory does not test these scenarios.  
- **K1 (G) in SPLIT:** The effect of pressing K1 when G cards are split (e.g., one in left, one in right) is untested.  
- **K3 (R) in SPLIT:** The effect of pressing K3 when R cards are split is untested.  

**Evidence:**  
The trajectory demonstrates that these rules enable the goal state to be achieved within the budget. However, other cases (e.g., SPLIT for other colors) remain untested and could have alternative behaviors.  

**Citation:**  
Trajectory H08 (steps 1–7) shows consistent application of these rules. The terminal reward confirms success, validating the rules for the observed cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q10

**Supported Rules:**
1. **K2 (Blue) - BOTH_RIGHT Case:**  
   When both blue cards are in positions 4–6 (right half), pressing **K2** swaps the **leftmost blue card** to position 1, while the other blue card remains in its original position.  
   *Evidence:* Trajectory H09, Step 1: Blue cards `B6` (pos 4) and `B42` (pos 5) → after pressing K2, `B6` moves to position 1, `B42` stays at pos 5.

2. **K3 (Red) - SPLIT Case:**  
   When red cards are split (one in left, one in right), pressing **K3** swaps the **rightmost red card** to position 2 and the **leftmost red card** to position 4.  
   *Evidence:* Trajectory H09, Step 2: Red cards `R81` (pos 3) and `R3` (pos 6) → after pressing K3, `R3` moves to pos 2, `R81` moves to pos 4.

**Unresolved Cases:**
- **K2 (Blue) - BOTH_LEFT Case:**  
  When both blue cards are in positions 1–3 (left half), the effect of pressing K2 is unclear. In Trajectory H09, Step 3, pressing K2 rearranged non-blue cards (e.g., `G68` and `G98`) but left blue cards in positions 1–2. This could imply a rule to swap blue cards with adjacent cards or a different mechanism, but the evidence does not confirm this.  
  *Alternative Explanation:* Pressing K2 when both blue cards are left may have no effect, or it could trigger a different rearrangement logic not yet observed.

**Applicability:**  
These rules apply to the recorded conditions in Trajectory H09. Other instances may require adjustments or additional rules.  

**Caveats:**  
- The observed rules are derived from a single trajectory and may not generalize to all scenarios.  
- Untested cases (e.g., K2 on BOTH_LEFT) could involve different behaviors.  

**Example:**  
To achieve the goal state in H09, the sequence **K2 → K3 → K2 → K3** was used, leveraging the above rules for both K2 and K3.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Key Press Rearrangement Rules for Color Cases

**Supported Rules:**
- **K1 (G):**  
  - **BOTH_RIGHT** → Move the left G card one position to the right.  
  - *Example:* In trajectory H10, pressing K1 when G cards were at positions 4 and 6 (BOTH_RIGHT) moved G61 (position 4) to 5, leaving G87 at 6.  
  - **SPLIT** → Move the left G card to the left half.  
  - *Example:* Not directly observed, but inferred from K3 behavior.

- **K3 (R):**  
  - **BOTH_LEFT** → Move the left R card one position to the right and the right R card to the end.  
  - *Example:* In trajectory H10, pressing K3 when R cards were at positions 1 and 3 (BOTH_LEFT) moved R77 to 2 and R60 to 6.  
  - **SPLIT** → Move the left R card to the left half and the right R card to the left half.  
  - *Example:* In step 5 of H10, pressing K3 when R cards were at positions 2 and 5 (SPLIT) moved R60 (position 2) to 1 and R77 (position 5) to 3.

- **K2 (B):**  
  - **SPLIT** → Move the left B card one position to the right and the right B card to the end.  
  - *Example:* In step 4 of H10, pressing K2 when B cards were at positions 2 and 5 (SPLIT) moved B52 to 3 and B64 to 6.

**Unresolved Cases:**  
- **K3 (R) in SPLIT** may involve different rules depending on the context (e.g., positions or adjacent cards).  
- **K1 (G) in SPLIT** behavior is not directly observed in the trajectory.  

**Observations:**  
- The rules are consistent within each key's case (e.g., K3's behavior for BOTH_LEFT and SPLIT).  
- The terminal reward (1) in H10 confirms that these rules enabled the goal state.  
- Alternative explanations (e.g., swapping cards) are ruled out by the observed position changes.  

**Citation:** Trajectory H10 demonstrates these rules, but further testing is needed for edge cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Card Rearrangement via Color-Based Key Presses

**Supported Rules:**
1. **K1 (Green, G):**  
   - **SPLIT Case (cards in positions 1-3 and 4-6):** Swaps the two G cards with adjacent positions in the left half (positions 1-3) to reposition one card to the middle (e.g., G88 moves from position 1 to 3).  
   - **Applicability:** Observed in trajectory H11 (step 1).  
   - **Unresolved:** The exact mechanism for moving G cards during SPLIT is unclear (e.g., whether it swaps with specific neighbors or shifts positions).

2. **K3 (Red, R):**  
   - **BOTH_RIGHT Case (cards in positions 4-6):** Moves one R card to the front (e.g., R41 moves from position 6 to 2).  
   - **Applicability:** Observed in trajectory H11 (step 2).  
   - **Unresolved:** The rule for moving R cards during BOTH_RIGHT is ambiguous (e.g., whether it swaps with the first two positions or shifts left).

3. **K2 (Blue, B):**  
   - **SPLIT Case (cards in positions 1-3 and 4-6):** Swaps the two B cards to align one in the middle (e.g., B47 moves from position 6 to 5 in step 3, then to 4 in step 4).  
   - **Applicability:** Observed in trajectory H11 (steps 3 and 4).  
   - **Unresolved:** The exact logic for B card movement during SPLIT remains unclear (e.g., whether it involves swapping with adjacent cards or shifting positions).

**Applicability Notes:**  
- The sequence **K1 → K3 → K2 → K2** in trajectory H11 successfully solves the goal, suggesting that the keys' effects depend on the card positions and color.  
- **Untested Possibilities:**  
  - Whether the same key press rule applies consistently across all SPLIT cases.  
  - Whether the movement of cards during BOTH_LEFT or BOTH_RIGHT cases follows a symmetric pattern.  
- **Evidence Rules Out:**  
  - Direct swapping of cards (e.g., G88 and G7 in step 1) does not align with the observed after-state.  
  - Fixed movement rules (e.g., moving cards to the left/right) are inconsistent with the data.  

**Citations:**  
- Trajectory H11 (steps 1–4) demonstrates the rules for K1, K3, and K2 in their respective cases.  
- The terminal reward (1) confirms the effectiveness of the sequence under the given rules.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Color-Specific Rearrangement Rules Based on Positional Cases

**Supported Rules:**
1. **K2 (B) - BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K2 moves the left B card to position 1, leaving the right B card in position 5.  
   - *Example:* Trajectory H12, Step 1: Initial B positions 4 and 5 → After K2, B98 (left B) moves to position 1, B46 remains at position 5.  

2. **K3 (R) - SPLIT**: When one R card is in positions 1–3 and the other in 4–6, pressing K3 moves the left R card to position 4, shifting the right R card to position 5.  
   - *Example:* Trajectory H12, Step 2: Initial R positions 3 (left) and 4 (right) → After K3, R25 moves to position 4, R37 remains at position 5.  

3. **K1 (G) - BOTH_LEFT**: When both G cards are in positions 1–3, pressing K1 swaps them with the first two cards in the right half (positions 4–6).  
   - *Example:* Trajectory H12, Step 4: Initial G positions 1 and 6 → After K1, G26 (position 1) and G19 (position 6) are swapped with B98 (position 4) and B46 (position 2).  

**Unresolved Cases:**  
- **K2 (B) - BOTH_LEFT**: No evidence from H12 to determine the effect when both B cards are in positions 1–3.  
- **K3 (R) - BOTH_LEFT or BOTH_RIGHT**: No observed examples of R cards being fully in left or right halves.  
- **K1 (G) - SPLIT**: No data to confirm the rule when G cards are split between halves.  

**Applicability:**  
These rules apply only to the observed cases in trajectory H12. Other scenarios (e.g., K2 in BOTH_LEFT or K3 in BOTH_LEFT) remain untested and require further exploration.  

**Citation:**  
Trajectory H12 demonstrates the effectiveness of these rules in achieving the goal state within the budget. Unresolved cases highlight the need for additional data to generalize the skill.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: **K2 Split Rearrangement Rule**
**Applicability:** When pressing **K2** (color B) and the two B cards are in a **SPLIT** configuration (one in the left half, one in the right half), the left card is moved to the **right end of the left half** (position 3 in a 6-card queue) and the right card is moved to the **right end of the right half** (position 6).  
**Evidence:**  
- **Step 1:** Before: B cards at positions 2 (left) and 4 (right). After: B cards at positions 3 (left end of left half) and 6 (right end of right half).  
- **Step 3:** Before: B cards at positions 3 (left) and 5 (right). After: B cards at positions 2 (left end of left half) and 4 (right end of right half).  
- **Step 4:** Before: B cards at positions 2 (left) and 4 (right). After: B cards at positions 3 (left end of left half) and 6 (right end of right half).  
**Unresolved Case:** If the split occurs with the left card in position 1 (left end) or the right card in position 6 (right end), the rule may require adjustment. However, the observed steps do not cover these edge cases.  
**Note:** This rule was critical in achieving the goal within the budget, as it systematically repositioned B cards to align with the target configuration.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q10

**Rules Supported by Trajectory H14:**

1. **For Key K3 (Red):**  
   - **Split (cards in positions 1-3 and 4-6):**  
     - Pressing K3 swaps the left and right red cards, moving the left red card to the first position and the right red card to the third position.  
     - Example: Initial positions [R18 (1), R39 (4)] → after pressing K3, [R18 (2), R39 (5)] → [R39 (1), R18 (3)].  

2. **For Key K1 (Green):**  
   - **Both_Right (cards in positions 4-6):**  
     - Pressing K1 moves the left green card to the left half (position 5) and leaves the right green card in position 6.  
     - Example: [G74 (4), G32 (6)] → [G74 (5), G32 (6)].  
   - **Split (cards in positions 1-3 and 4-6):**  
     - Pressing K1 swaps the left green card to the left half (position 5) and the right green card to the right half (position 6).  
     - Example: [G74 (4), G32 (6)] → [G74 (5), G32 (6)] (after first press), then [G32 (5), G74 (6)] (after second press).  

3. **For Key K2 (Blue):**  
   - **Split (cards in positions 1-3 and 4-6):**  
     - Pressing K2 swaps the left blue card to the right half and the right blue card to the left half.  
     - Example: [B9 (3), B28 (6)] → [B9 (3), B28 (6)] (no change in step 4, but step 5 shows movement).  

**Applicability and Unresolved Cases:**  
- **K3 (Red) Split Rule:** Confirmed in steps 1 and 2.  
- **K1 (Green) Both_Right Rule:** Confirmed in step 3.  
- **K2 (Blue) Split Rule:** Observed in step 4 (no change) and step 5 (movement), suggesting ambiguity.  

**Untested Possibilities:**  
- **K2 (Blue) Split Rule:** Could involve swapping positions or moving cards to specific indices.  
- **K1 (Green) Split Rule:** May involve additional steps or interactions with other keys.  

**Evidence Rules Out:**  
- **K3 (Red) Split Rule:** No alternative explanation fits the observed swaps.  
- **K1 (Green) Both_Right Rule:** Directly aligns with the movement of G74 to position 5.  

**Conclusion:**  
The skill relies on the observed rules for K3, K1, and K2, with K2’s behavior requiring further validation. The rules are applicable when the key’s color has both cards in the same half or split, but the exact rearrangement depends on the key and context.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill: Card Rearrangement Rules Based on Color Position

**Supported Rules:**
1. **For K1 (Green):**
   - **BOTH_LEFT (positions 1–3):** Moves the two G cards to the right half (positions 4–6).  
     *Example:* Step 6: G cards moved from positions 1–2 to 2–3 (confirmed in step 6).  
   - **BOTH_RIGHT (positions 4–6):** Moves the two G cards to the left half (positions 1–3).  
     *Example:* Step 2: G cards moved from positions 5–6 to 4–5.  

2. **For K2 (Blue):**
   - **SPLIT (one card in each half):** Moves the right card (in positions 4–6) to the left half.  
     *Example:* Step 1: B card at position 5 moved to position 4.  
   - **BOTH_RIGHT (positions 4–6):** Unresolved effect. Step 5 shows no movement of B cards, but other cards (G) swapped positions. This may indicate a secondary rule or interference, but further evidence is needed.  

3. **For K3 (Red):**
   - **BOTH_LEFT (positions 1–3):** Moves the two R cards to the left half (positions 1–2).  
     *Example:* Step 3: R cards moved from positions 2–3 to 1–2.  

**Unresolved Cases:**
- **K2 (Blue) in BOTH_RIGHT (positions 4–6):** Step 5 shows no direct movement of B cards, but the first two positions changed. This could imply a secondary interaction (e.g., swapping with other cards), but the exact rule remains unclear.  

**Applicability:**  
These rules apply to the observed trajectory (H15). Untested scenarios (e.g., K2 in BOTH_RIGHT) may require additional data. The terminal reward of 0 indicates the sequence did not reach the goal within the budget, but the rules are based on the observed transitions.  

**Citations:**  
- Step 1 (K2, SPLIT) → B card moved left.  
- Step 2 (K1, BOTH_RIGHT) → G cards moved left.  
- Step 3 (K3, BOTH_LEFT) → R cards moved left.  
- Step 5 (K2, BOTH_RIGHT) → Unresolved effect.  
- Step 6 (K1, BOTH_LEFT) → G cards moved right.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill: Rearrangement Rules for Keys in Observed Cases**  
- **K1 (G)**: When both G cards are in a **split** case (one in left half, one in right), move the **left G to the front** (e.g., in trajectory H16, G61 moved from position 3 to 1).  
- **K3 (R)**: When both R cards are in a **split** case (one in left, one in right), **swap them** (e.g., in H16, R77 and R60 swapped from positions 3/4 to 4/5).  
- **K2 (B)**: When both B cards are in a **split** case (one in left, one in right), the queue **remains unchanged** (e.g., in H16, B64 and B52 in positions 1/5 had no effect).  

**Unresolved Cases**:  
- **K3 (R)** in **both_right** case (e.g., positions 4/5 in H16) or **both_left** case (e.g., positions 1/2) may have different rules (e.g., no change or swapping).  
- **K2 (B)** in **both_left** or **both_right** cases may behave differently.  

**Evidence Basis**: Trajectory H16 shows these rules apply in split cases, but other scenarios remain untested. The terminal reward of 0 indicates the sequence failed to reach the goal within the budget, but individual steps may still have valid effects.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Color-Specific Rearrangement Rules Based on Card Positions

**Supported Rules:**
1. **K1 (Green):**  
   - **BOTH_RIGHT (positions 4–6):** Moves both green cards to positions 4–5 (leftward shift).  
   - **SPLIT (one in left, one in right):** Moves the left green card to the right half.  
   - **BOTH_LEFT (positions 1–3):** Moves one green card to position 1 (front), leaving the other in the left half.  

2. **K2 (Blue):**  
   - **BOTH_LEFT (positions 1–3):** Moves both blue cards to the right half (positions 5–6).  
   - **SPLIT (one in left, one in right):** Moves the left blue card to the right half.  
   - **BOTH_RIGHT (positions 4–6):** No visible change (step 4).  

3. **K3 (Red):**  
   - **BOTH_RIGHT (positions 4–6):** Moves one red card to position 5, the other remains in position 5 (no clear pattern).  

**Applicability:**  
- These rules are derived from the trajectory **H17**, where key presses altered card positions based on their initial placement relative to the left/right halves.  
- **Unresolved Cases:**  
  - **K2 (BOTH_RIGHT):** No change observed in step 4, suggesting either no effect or an untested rule.  
  - **K3 (BOTH_RIGHT):** Unclear effect; further examples are needed to confirm.  

**Evidence:**  
- **Step 1 (K1, BOTH_RIGHT):** Green cards shifted left.  
- **Step 2 (K2, SPLIT):** Left blue card moved to right half.  
- **Step 7 (K2, BOTH_LEFT):** Blue cards moved to right half, achieving the goal.  

**Limitations:**  
- Rules are based on a single trajectory and may not generalize to all scenarios.  
- Ambiguity remains for **K2 (BOTH_RIGHT)** and **K3 (BOTH_RIGHT)**.  

This skill assumes consistent behavior for the same key and case, as per the problem's constraints.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Key Press Effects Based on Color Positioning

**Rules Supported:**
1. **K2 (Blue):**
   - **BOTH_LEFT:** When both blue cards are in positions 1–3, pressing K2 moves the right blue card to the right half (positions 4–6). Example: In step 2, blue cards at positions 3 and 4 (split) became positions 2 and 3, but in step 3, both left (positions 2 and 3) led to the right blue card (position 3) moving to position 5.
   - **SPLIT:** When blue cards are split (one in 1–3, one in 4–6), pressing K2 moves the left blue card to the right half and the right blue card to the end. Example: In step 4, blue cards at positions 2 (left) and 5 (right) became positions 4 and 6.

2. **K3 (Red):**
   - **BOTH_LEFT:** When both red cards are in positions 1–3, pressing K3 moves the left red card to the end (position 6) and the right red card to position 2. Example: In step 1, red cards at positions 1 and 3 became positions 6 and 2.

**Applicability:**  
These rules apply to the observed cases in trajectory H18. Untested scenarios (e.g., BOTH_RIGHT for K2 or K3, or SPLIT for K1) may behave differently. The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps (e.g., K2 in step 2) were effective in rearranging cards.  

**Unresolved Cases:**  
- **K1 (Green):** No observations in the trajectory, so its behavior remains unknown.  
- **BOTH_RIGHT for K2/K3:** Not tested in this instance.  
- **SPLIT for K1:** Unexplored, requiring further experimentation.  

**Citation:** Trajectory H18 demonstrates the effects of K2 and K3 under BOTH_LEFT and SPLIT conditions. The rules are provisional and may require adjustment for untested cases.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Split Case Rearrangement Rule for K1 and K3

**Supported Rules:**  
When pressing a key with a color that is **split** (one card in the left half [positions 1-3] and one in the right half [positions 4-6]), the **left card moves to the right half**, and the **right card remains in its original position**. This rule applies for **K1 (Green)** and **K3 (Red)** based on observed steps.  

**Applicability:**  
- **K1 (Green):**  
  - Step 1: Split (G94 at position 1, G83 at position 5). After pressing K1, G94 (left) moves to position 3 (right), G83 (right) stays at 5.  
  - Step 3: Split (G83 at position 1, G94 at 6). After pressing K1, G83 moves to position 3 (right), G94 stays at 6.  
- **K3 (Red):**  
  - Step 1: Split (R20 at 3, R97 at 6). After pressing K3, R20 moves to position 4 (right), R97 stays at 6.  
  - Step 6: Both cards in the right half (R20 at 4, R97 at 5). Pressing K3 leaves them unchanged (no split case).  

**Unresolved Cases:**  
- **K2 (Blue):**  
  - Step 2: Split (B90 at 3, B95 at 5). Pressing K2 moves B90 to position 2 (left) and B95 to 4 (right). This contradicts the split rule for K1/K3, suggesting a different rule for K2 (e.g., left card moves left, right card moves right).  
  - Step 4: Split (B95 at 3, B90 at 6). Pressing K2 leaves the queue unchanged, implying the rule might depend on card positions (e.g., right card at 6 cannot move further).  

**Evidence Rules Out:**  
- The assumption that all keys follow the same split rule (e.g., left card always moves to right half) is invalid for K2.  
- No evidence supports swapping cards or other rearrangement patterns for K2.  

**Provisional Conclusion:**  
The split rule for K1 and K3 is consistent, but K2's behavior remains untested. This rule may not apply universally, and further observations are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Card Rearrangement Rules Based on Color and Position

**Supported Rules:**
1. **K1 (Green - G):**  
   - **Case: BOTH_LEFT** (both G cards in positions 1–3).  
     - Swap the two G cards with the two rightmost cards (positions 4–6).  
     - *Evidence:* Trajectory H20, Step 1: G cards (positions 1 and 3) swapped with R41 (position 6) and R40 (position 5).  

2. **K2 (Blue - B):**  
   - **Case: SPLIT** (one B card in left half, one in right half).  
     - Swap the two B cards across the halves.  
     - *Evidence:* Trajectory H20, Steps 2–4: B cards (positions 3 and 5) swapped to positions 2 and 4; later steps confirmed consistent swapping.  

3. **K3 (Red - R):**  
   - **Case: BOTH_LEFT** (both R cards in positions 1–3).  
     - Swap the two R cards with the two rightmost cards (positions 4–6).  
     - *Evidence:* Trajectory H20, Step 5: R cards (positions 1 and 3) swapped with B40 (position 2) and R41 (position 6).  

**Unresolved Cases:**  
- **K1/K3 in BOTH_RIGHT** (both cards in positions 4–6): No evidence in this trajectory.  
- **K2 in BOTH_LEFT or BOTH_RIGHT**: No evidence in this trajectory.  
- **K1/K3 in SPLIT**: Not tested here.  

**Observations:**  
- The rules apply consistently for the tested cases.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps demonstrate valid rearrangements.  
- Alternative explanations (e.g., different swap logic) are not ruled out for untested cases.  

**Applicability:**  
Use these rules for **BOTH_LEFT** (K1/G, K3/R) and **SPLIT** (K2/B) scenarios. Avoid applying them to untested cases (e.g., BOTH_RIGHT).
</trajectory_skill>