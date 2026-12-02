<trajectory_skill id="H01">


### Skill: Key Press Effects Based on Card Position Splitting

**Supported Rules**  
1. **K1 (Red)**:  
   - **SPLIT** (cards in positions 1–3 and 4–6): Moves both cards to the **left half** (positions 1–3).  
     - Example: Initial positions 2 and 4 → after press: positions 1 and 3.  
   - **Untested**: If cards are already in left half, pressing K1 may have no effect.  

2. **K2 (Blue)**:  
   - **SPLIT**: Moves both cards to the **right half** (positions 4–6).  
     - Example: Initial positions 3 and 6 → after press: positions 4 and 6.  
   - **Untested**: If cards are already in right half, pressing K2 may have no effect.  

3. **K3 (Green)**:  
   - **SPLIT**: Moves the **left card to the left half** and the **right card to the right half**.  
     - Example: Initial positions 3 and 5 → after press: positions 2 and 6.  
   - **Untested**: If cards are already in left/right halves, pressing K3 may leave the queue unchanged (as seen in step 4).  

**Applicability**  
- These rules apply when the two cards of the key’s color are split (one in each half).  
- **Unresolved Cases**:  
  - Pressing the same key again when cards are already in target positions (e.g., K3 in step 4).  
  - Interactions between keys when cards are not split (BOTH_LEFT/BOTH_RIGHT).  

**Evidence**  
- Trajectory **H01** confirms the rules for K1, K2, and K3 in SPLIT scenarios.  
- Step 4 shows that pressing K3 again when cards are already split (positions 2 and 6) does not alter the queue, suggesting a no-op in such cases.  

**Note**: The rules are provisional and apply only to the observed SPLIT cases. Other scenarios (e.g., BOTH_LEFT/BOTH_RIGHT) require further testing.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill: Card Rearrangement Rules for K1, K2, and K3

**Supported Rules:**
1. **K1 (Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Move the right red card to the end of the right half (position 6).  
     *Example:* In step 2, red cards at positions 2 and 3 (BOTH_LEFT) → R43 (position 3) moves to position 6.  
   - **SPLIT (one red card in left half, one in right half):** Move the left red card to the right half.  
     *Example:* In step 4, red card at position 3 (left) moves to position 4 (right).  

2. **K2 (Blue):**
   - **SPLIT (one blue card in left half, one in right half):** Move the left blue card to the end of the right half (position 6).  
     *Example:* In step 1, blue card at position 1 (left) moves to position 5 (right).  

3. **K3 (Green):**
   - **SPLIT (one green card in left half, one in right half):** No observable effect in the trajectory.  
     *Example:* In step 6, pressing K3 with split (positions 2 and 5) leaves the queue unchanged.  

**Unresolved Cases:**  
- **K3 (Green):** The rule for SPLIT is not conclusively determined. The trajectory shows no change in step 6, but this could be due to other factors (e.g., the action being irrelevant or a specific state-dependent rule).  
- **K1 (Red) SPLIT:** The movement of the left red card to the right half may depend on the current positions of other cards, requiring further testing.  

**Applicability:**  
These rules apply to the observed trajectory (H02) and are consistent with the recorded steps. However, they may not generalize to all possible states.  

**Citations:**  
- Step 1 (K2, SPLIT → move left blue to right).  
- Step 2 (K1, BOTH_LEFT → move right red to right).  
- Step 4 (K1, SPLIT → move left red to right).  
- Step 6 (K3, SPLIT → no change).  

**Note:** The skill assumes the same rearrangement rules are applied consistently for the same key and case. Alternative explanations (e.g., K3's SPLIT rule being context-dependent) remain possible.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill: Key Press Effects Based on Card Positions

#### **Supported Rules**
1. **K1 (R) - BOTH_RIGHT → SPLIT**  
   - **Applicability**: When both R cards are in positions 4–6 (right half), pressing K1 rearranges them to split positions (one in left half, one in right half).  
   - **Example**: Trajectory H03, Step 1: Initial R cards at positions 4 (R42) and 6 (R99) → After K1, R42 moves to position 3 (left), R99 to position 5 (right).  

2. **K3 (G) - BOTH_LEFT → BOTH_RIGHT**  
   - **Applicability**: When both G cards are in positions 1–3 (left half), pressing K3 moves them to the right half (positions 4–6).  
   - **Example**: Trajectory H03, Step 2: Initial G cards at positions 1 (G69) and 2 (G87) → After K3, G69 and G87 move to positions 2 and 3 (still left half, but shifted right). *Note: This contradicts the initial assumption of moving to the right half, suggesting ambiguity in the rule.*  

3. **K2 (B) - BOTH_RIGHT → No Change**  
   - **Applicability**: When both B cards are in positions 4–6 (right half), pressing K2 leaves their positions unchanged.  
   - **Example**: Trajectory H03, Step 3: B cards at positions 5 (B21) and 6 (B70) → After K2, positions remain 5 and 6.  

#### **Unresolved Cases**
- **K2 (B) - Split Positions**:  
  - In Trajectory H03, Step 4, pressing K2 again caused the G cards (not B) to shift left, implying K2 may affect other cards or have context-dependent behavior. This contradicts the rule for K2 when both B cards are in the right half.  
  - **Possibility**: K2 might swap cards of its own color or interact with other colors, but this requires further evidence.  

- **K3 (G) - Split Positions**:  
  - The observed effect of K3 in Step 2 (moving G cards from left to left but shifted) suggests the rule may not strictly move cards to the right half. Alternative explanations include shifting within the left half or interacting with other cards.  

#### **Caveats**
- **Generalization**: Rules derived from this trajectory may not apply universally. For example, K3’s behavior when cards are split remains untested.  
- **Unrecorded Transitions**: Failed episodes or intermediate steps not included in the trajectory may reveal additional patterns.  

#### **Conclusion**
The trajectory confirms K1 and K3 have specific effects when their cards are in the left/right halves, but K2’s behavior is inconsistent. Future tasks should prioritize K1 and K3 for both-left/right scenarios, while treating K2’s actions as context-dependent until further data is available.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Key Press Effects Based on Card Position and Color

#### Supported Rules:
1. **K2 (Blue)**:
   - **BOTH_LEFT** (cards in positions 1–3): Moves the **right card to the end of the queue**.  
     *Example*: In step 2, B90 (pos 1) and B42 (pos 2) → after pressing K2, B42 moves to position 6.
   - **SPLIT** (cards in positions 1 and 6): Moves the **left card to position 5**.  
     *Example*: In step 4, B90 (pos 1) and B42 (pos 6) → after pressing K2, B90 moves to position 5.
   - **BOTH_RIGHT** (cards in positions 4–6): No observable change.  
     *Example*: In step 5, B90 (pos 5) and B42 (pos 6) remain unchanged after pressing K2.

2. **K3 (Green)**:
   - **SPLIT** (cards in positions 3 and 6): Moves the **left card to position 5**.  
     *Example*: In step 1, G64 (pos 3) moves to position 5.
   - **BOTH_RIGHT** (cards in positions 4 and 5): Moves the **left card to position 2**.  
     *Example*: In step 3, G86 (pos 4) moves to position 2.
   - **BOTH_LEFT** (cards in positions 2 and 3): Moves the **left card to position 3** and the **right card to position 4**.  
     *Example*: In step 6, G64 (pos 2) moves to 3, G86 (pos 3) moves to 4.

#### Unresolved Cases:
- **K3 in BOTH_RIGHT (positions 4–6)**: The observed step (step 5) shows no change, but this could be due to the cards already being in a stable configuration or an untested rule (e.g., swapping or no action).
- **K2 in BOTH_RIGHT**: The lack of change in step 5 may indicate a rule that only applies when cards are not in their target positions, but this is untested.

#### Evidence-Ruled Out:
- **K2 in BOTH_LEFT**: The rule of moving the right card to the end is consistent across steps (step 2 and 4), so this is supported.
- **K3 in SPLIT**: The observed movement of the left card to position 5 is consistent, ruling out other rearrangement patterns.

#### Notes:
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps show partial progress (e.g., G cards near their goal positions in step 6).
- Alternative explanations for unobserved cases (e.g., K3 in BOTH_RIGHT) remain possible but are not confirmed by the trajectory.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **BOTH_LEFT (both cards in first three positions):** Pressing the key moves **both** cards one position to the right.  
   - *Example:* Trajectory H05, step 1 (K3/G): G94 (pos 1) → pos 2, G5 (pos 3) → pos 4.  
   - *Applicability:* Confirmed when both cards are in positions 1–3.  

2. **SPLIT (one card in first three, one in second three):** Pressing the key moves the **left card** one position to the right.  
   - *Example:* Trajectory H05, step 2 (K2/B): B72 (pos 2) → pos 3.  
   - *Applicability:* Confirmed when cards are split across halves.  

3. **BOTH_RIGHT (both cards in second three positions):** Pressing the key has **no effect**.  
   - *Example:* Trajectory H05, step 4 (K2/B): B72 (pos 4) and B39 (pos 6) remain unchanged.  
   - *Applicability:* Confirmed when both cards are in positions 4–6.  

**Unresolved Cases:**  
- **Edge cases:** If cards are split but the left card is not in the first three (e.g., in positions 4–6).  
- **Overlapping moves:** If pressing a key affects multiple cards simultaneously (e.g., both LEFT and RIGHT cards in a single step).  

**Observations:**  
- The terminal reward (0) indicates the goal state was not achieved within the budget.  
- All transitions in the trajectory are consistent with the above rules.  

**Citations:**  
- Trajectory H05: Steps 1–4 demonstrate the rules for BOTH_LEFT, SPLIT, and BOTH_RIGHT.  

**Note:** This skill is provisional and applies only to the observed cases in the provided trajectory. Alternative explanations may exist for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Card Rearrangement via Color-Specific Rules

**Supported Rules:**
1. **Same Half → Split:**  
   When both cards of the color (assigned to the key) are in the same half (positions 1–3 or 4–6), pressing the key moves them to a **split** configuration (one in each half).  
   - Example: Pressing **K3 (G)** when both G cards are in the right half (positions 4–6) results in one G card moving to the left half (e.g., from position 4 to 2).  
   - Example: Pressing **K2 (B)** when both B cards are in the left half (positions 1–3) results in one B card moving to the right half (e.g., from position 4 to 6).  

2. **Split → Same Half:**  
   When the two cards of the color are split (one in each half), pressing the key moves them to the **same half**. The direction (left or right) depends on the key and the current positions, but the following patterns are observed:  
   - **K1 (R):** Moves cards to the **left half** when split (e.g., from positions 1 and 4 → 1 and 2).  
   - **K2 (B):** Moves cards to the **right half** when split (e.g., from positions 4 and 6 → 4 and 6).  
   - **K3 (G):** Moves cards to the **left half** when split (e.g., from positions 2 and 5 → 2 and 5).  

**Unresolved Cases:**  
- The exact logic for **K1 (R)** moving split cards to the **right half** (e.g., positions 2 and 6 → 3 and 6) is not fully explained by the trajectory.  
- The behavior of **K3 (G)** when split cards are in mixed positions (e.g., positions 2 and 5) requires further observation.  

**Applicability:**  
These rules apply when the queue is in the state described in trajectory **H06**. They are derived from the observed transitions and terminal success in reaching the goal.  

**Citations:**  
- Trajectory **H06** (steps 1–7) demonstrates the effects of key presses on card positions.  
- The terminal reward (reward=1) confirms the validity of the rearrangement sequence.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill:  
**Rule**: When pressing a key associated with a color that has both cards in split positions (one in the left half, one in the right half), the action moves the right card to the left half, typically closer to the front of the queue. This rule applies to all keys (K1, K2, K3) and is consistent with the observed transitions in the trajectory.  

### Applicability:  
- **Split Case**: If both cards of the color (e.g., K1 for R, K2 for B, K3 for G) are in split positions (one in left half, one in right half), pressing the key moves the right card to the left half.  
- **Example**: In trajectory H07, pressing K2 (B) when B cards were in split positions (B15 at position 3, B53 at position 6) moved B53 (right card) to position 1, aligning it with the goal state.  

### Unresolved Cases:  
- **BOTH_LEFT/BOTH_RIGHT**: The trajectory does not provide evidence for these cases.  
- **Ambiguity in Movement**: The exact mechanism (e.g., swapping with specific positions) is not fully defined, but the observed effect is consistent with moving the right card to the left half.  

### Evidence:  
- **Trajectory H07**: Steps involving split positions (e.g., K2 in step 1, K3 in step 2) demonstrate the rule's effectiveness in progressing toward the goal.  
- **Terminal Reward**: The sequence successfully reaches the goal within the budget, validating the rule's applicability.  

This skill is supported by the trajectory but does not rule out alternative explanations for the observed effects.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Color-Position Rearrangement Rules for K1, K2, and K3  

**Supported Rules:**  
1. **K2 (Blue):**  
   - **BOTH_LEFT (both cards in positions 1–3):** Moves the rightmost Blue card to the end of the queue (position 6).  
     *Example:* Trajectory H08, Step 1: ["B68", "B93", ...] → ["B68", ..., "B93"].  
   - **SPLIT (one card in each half):** Moves the left Blue card to the right half.  
     *Example:* Trajectory H08, Step 2: ["B68", ..., "B93"] → ["G22", ..., "B68", "B93"].  
   - **BOTH_RIGHT (both cards in positions 4–6):** No change.  
     *Example:* Trajectory H08, Step 3: ["...", "B68", "B93"] → ["...", "B68", "B93"].  

2. **K1 (Red):**  
   - **BOTH_RIGHT (both cards in positions 4–6):** Moves both Red cards to the left half.  
     *Example:* Trajectory H08, Step 5: ["...", "R14", "R93"] → ["...", "R14", "R93"].  
   - **BOTH_LEFT (both cards in positions 1–3):** Moves both Red cards to the front of the queue.  
     *Example:* Trajectory H08, Step 6: ["G54", "G22", "R14", "R93", ...] → ["R93", "G54", "G22", "R14", ...].  

**Unresolved Cases:**  
- **K3 (Green):** When both Green cards are in the left half (BOTH_LEFT), pressing K3 rearranges them to positions 2 and 3 (still in the left half). This behavior is untested and may vary in other contexts.  

**Applicability:**  
These rules apply to the recorded trajectory (H08) and are consistent with the observed transitions. Other scenarios (e.g., K3 in different configurations) require further exploration.  

**Caveats:**  
- A single example cannot establish a universal rule.  
- Untested cases (e.g., K3 in SPLIT or BOTH_RIGHT) may exhibit different behavior.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Color-Specific Position Rearrangement

**Supported Rules:**  
- **K1 (R):** When both R cards are in the right half (BOTH_RIGHT), pressing K1 moves them to split positions (SPLIT).  
- **K2 (B):** When both B cards are in the left half (BOTH_LEFT), pressing K2 moves them to the right half (BOTH_RIGHT).  
- **K3 (G):** When G cards are split (SPLIT), pressing K3 moves them to the left half (BOTH_LEFT).  

**Applicability:**  
- These rules apply when the two cards of the color are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  
- The effect of pressing a key depends on the initial arrangement of the color's cards in the queue.  

**Unresolved Cases:**  
- **K1 (R) when split (SPLIT):** The trajectory does not provide evidence of how K1 affects split G cards.  
- **K3 (G) when in the right half (BOTH_RIGHT):** The effect of pressing K3 on both G cards in the right half is untested.  

**Observations:**  
- In **H09**, pressing K1 (R) when both R cards are in the right half (BOTH_RIGHT) resulted in a split (SPLIT).  
- Pressing K2 (B) when both B cards are in the left half (BOTH_LEFT) moved them to the right half (BOTH_RIGHT).  
- Pressing K3 (G) when G cards are split (SPLIT) moved them to the left half (BOTH_LEFT).  

**Note:** The skill assumes that the key press rearranges the color's cards based on their initial positions, but the exact mechanism for split configurations (e.g., K1 and K3) requires further validation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill:  
**Rule:** Pressing **K1 (R)** when both cards are in the **BOTH_RIGHT** positions (4-6) moves them to the **left half** (positions 1-3), resulting in a **SPLIT** configuration. Pressing **K2 (B)** when cards are in a **SPLIT** configuration (one in left, one in right) moves the left card to the **right half** (positions 4-6).  

**Applicability:**  
- **K1 (R)**: Valid for BOTH_RIGHT cases (e.g., step 1).  
- **K2 (B)**: Valid for SPLIT cases (e.g., step 4).  

**Unresolved Cases:**  
- The effect of **K3 (G)** in SPLIT or BOTH_LEFT/BOTH_RIGHT scenarios remains untested.  
- The exact rearrangement rule for **K1 (R)** in SPLIT cases (e.g., step 3) is ambiguous.  

**Evidence:**  
- Trajectory **H10** shows K1 (R) in BOTH_RIGHT (step 1) and K2 (B) in SPLIT (step 4) producing observable changes.  
- The terminal reward of 0 indicates the sequence failed to reach the goal within the budget, but individual steps may still be valid.  

**Alternative Explanations:**  
- Other rules (e.g., swapping cards, moving to opposite ends) could explain some steps but are not ruled out by the data.  
- The observed effects may depend on the specific card IDs or additional hidden constraints.  

This skill is provisional and requires further testing to confirm its generality.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
## Provisional Skill: Key Press Effects Based on Card Positioning

**Supported Rules:**
- **Split Configuration (Left and Right):** When a key is pressed and the associated color's cards are split (one in left half, one in right half), the left card is moved to the right half, and the right card is moved to the left half. This rule applies to all keys (K1: R, K2: B, K3: G).  
  - **Example:**  
    - **K1 (R)** in trajectory H11: R42 (position 3) → right half (position 4), R99 (position 6) → left half (position 1).  
    - **K2 (B)** in trajectory H11: B21 (position 5) → left half (position 1), B70 (position 2) → right half (position 2).  
    - **K3 (G)** in trajectory H11: G69 (position 3) → right half (position 6), G87 (position 5) → left half (position 4).  

**Unresolved Cases:**
- **Inconsistent Behavior:** In step 4 of trajectory H11, pressing **K2 (B)** with split configuration (B21 at position 1, B70 at position 6) left the queue unchanged. This contradicts the general rule, suggesting either:  
  - An untested edge case where cards in specific positions (e.g., already at extremes) do not move, or  
  - A potential error in the observation or rule application.  

**Applicability:**  
This rule is applicable when the cards of the key's color are split (one in left half, one in right half). It does not apply to **both_left** or **both_right** configurations.  

**Citations:**  
- Trajectory H11 steps 1–3 and 5 demonstrate consistent split behavior.  
- Step 4 of H11 highlights an untested exception.  
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Key Press Effects Based on Color Positioning

**Rules:**
1. **K1 (Red) - BOTH_LEFT (both red cards in positions 1–3):**  
   Swap the **rightmost red card** with the **rightmost card in the queue** (position 6).  
   *Example:* In trajectory **H12**, pressing K1 when red cards were at positions 2 and 3 (BOTH_LEFT) moved R61 (position 3) to position 6 and B87 (position 6) to position 3.  

2. **K3 (Green) - SPLIT (one green card in each half):**  
   Move the **right green card** to the **middle of the queue** (position 4).  
   *Example:* In H12, pressing K3 when green cards were at positions 1 and 5 (SPLIT) moved G39 (position 5) to position 4.  

**Applicability:**  
- These rules apply consistently for the same key and case (BOTH_LEFT/SPLIT) observed in **H12**.  
- **Unresolved Cases:**  
  - **K1 - BOTH_RIGHT** (both red cards in positions 4–6) or **K2 (Blue)** effects are not tested here.  
  - **K3 - BOTH_LEFT** or **BOTH_RIGHT** scenarios may require additional rules.  

**Evidence:**  
- Trajectory **H12** demonstrates successful rearrangement using these rules within the budget (7 steps).  
- The terminal reward (1) confirms the rules enabled reaching the goal.  

**Note:** This skill captures observed effects but does not generalize to untested cases (e.g., K2 or other color configurations).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Key Presses

#### Supported Rules:
1. **K1 (Red, R):**
   - **BOTH_RIGHT (positions 4–6):** Swaps the two R cards with the cards in positions 3 and 4, moving them left by one position each.  
     *Example:* In trajectory H13, pressing K1 on initial positions [4,5] (R48, R68) moved them to [3,4].  
   - **Unresolved:** Behavior for other cases (e.g., SPLIT or BOTH_LEFT) is not tested.

2. **K2 (Blue, B):**
   - **BOTH_LEFT (positions 1–3):** Moves the second B card to position 6, leaving the first B card in place.  
     *Example:* In trajectory H13, pressing K2 on positions [1,2] (B47, B8) moved B8 to position 6.  
   - **SPLIT (one in left, one in right):** Swaps the left B card with the card in position 5, moving it to position 5.  
     *Example:* In trajectory H13, pressing K2 on positions [1,6] (B47, B8) moved B47 to position 5.  
   - **Unresolved:** Behavior for BOTH_RIGHT or other splits is not tested.

3. **K3 (Green, G):**
   - **BOTH_RIGHT (positions 4–6):** Swaps the first G card (position 4) with position 2, leaving the second G card (position 5) in place.  
     *Example:* In trajectory H13, pressing K3 on positions [4,5] (G89, G23) moved G89 to position 2.  
   - **Unresolved:** Behavior for other cases (e.g., BOTH_LEFT or SPLIT) is not tested.

#### Applicability:
- Rules apply only to the observed cases in trajectory H13. Other scenarios (e.g., different positions or key combinations) are **not ruled out** and may require further testing.  
- The terminal reward (1) confirms the sequence of steps achieved the goal within the budget, but individual steps may have been correct even if the overall sequence was not optimal.

#### Unresolved Cases:
- **K1 in BOTH_LEFT or SPLIT:** No evidence provided.  
- **K2 in BOTH_RIGHT or other splits:** No evidence provided.  
- **K3 in BOTH_LEFT or SPLIT:** No evidence provided.  

#### Citation:
- Trajectory H13 demonstrates the rules for K1 (BOTH_RIGHT), K2 (BOTH_LEFT and SPLIT), and K3 (BOTH_RIGHT). Other cases remain untested.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
# Skill: Card Rearrangement Rules for K1, K2, K3 Based on Color Positioning

## Supported Rules
1. **K1 (Red)**:
   - **Both Right (positions 4-6)**: Move both Red cards one position to the left.
   - **Split (one in each half)**: Move the left Red card to the right half.

2. **K2 (Blue)**:
   - **Split (one in each half)**: Move the left Blue card to the right half.

3. **K3 (Green)**:
   - **Split (one in each half)**: Move the right Green card to the left half.

## Applicability
- These rules are derived from trajectory H14, where the key presses altered the queue as observed. For example:
  - **K1** in step 2 (both right) moved Red cards left.
  - **K2** in step 3 (split) moved the left Blue card right.
  - **K3** in step 1 (split) moved the right Green card left.

## Unresolved Cases
- **Both Left (positions 1-3)**: For K3 (step 4), pressing had no effect. This may indicate a rule to leave them unchanged or require further testing.
- **Both Right (positions 4-6)** for K2 or K3: No observed examples, so rules are speculative.
- **Split cases** for other configurations (e.g., K1 with split): Not tested in this trajectory.

## Evidence
- **Trajectory H14** confirms the rules for K1, K2, and K3 in split and both-right scenarios. The terminal reward (1) validates these steps led to the goal.
- **Untested Possibilities**: Rules for both-left cases or other split configurations may vary. For example, K3's behavior when both cards are left remains unconfirmed.
```
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q09

**Supported Rules:**

1. **Key K2 (Color B):**
   - **Case: BOTH_LEFT** (both B cards in positions 1–3) → Pressing K2 moves the two B cards to the **leftmost positions** (positions 1 and 2).  
     *Example:* Step 1: Initial positions [B23 (1), R16 (2), B32 (3)] → After K2, B23 (1), B32 (2).  
   - **Case: BOTH_LEFT** (already in positions 1–2) → Pressing K2 moves the second B card to the **end of the queue** (position 6).  
     *Example:* Step 2: Positions [B23 (1), B32 (2)] → After K2, B23 (1), R43 (2), G57 (3), G30 (4), R16 (5), B32 (6).  

2. **Key K3 (Color G):**
   - **Case: SPLIT** (one G card in left half, one in right half) → Pressing K3 moves the **left G card to the left end** (position 1).  
     *Example:* Step 3: Initial positions [G57 (3), G30 (4)] → After K3, G30 (3), G57 (6).  

3. **Key K1 (Color R):**
   - **Case: SPLIT** (R cards in left and right halves) → Pressing K1 moves the **right R card to the end** (position 6).  
     *Example:* Step 6: Initial positions [R16 (1), R43 (3)] → After K1, R16 (1), G30 (2), G57 (3), B23 (4), B32 (5), R43 (6).  

**Unresolved Cases:**
- **K2 (B) when BOTH_LEFT** (e.g., positions 1–2): The rule for moving the second B to the end (Step 2) may not generalize to other configurations.  
- **K3 (G) when BOTH_RIGHT** (e.g., positions 4–6): No observed steps to infer behavior.  
- **K1 (R) when BOTH_LEFT** or **BOTH_RIGHT**: No data to establish rules.  

**Applicability:**  
These rules apply to the observed cases in the trajectory. Untested scenarios (e.g., K2 with both B cards in positions 1–2) require further validation.  

**Citations:**  
- Trajectory H15: Steps 1–6 provide evidence for the rules above.  
- Terminal reward 0 indicates the goal was not achieved within the budget, but intermediate steps show valid key press effects.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When pressing a key corresponding to a color, the action depends on the positions of the two cards of that color:  
- **BOTH_LEFT**: Move both cards to the right.  
- **BOTH_RIGHT**: Move both cards to the left.  
- **SPLIT**: Swap the positions of the two cards.  

This rule is supported by observations in trajectory **H16**, where key presses altered the queue as described. For example:  
- **K3 (G)** in **BOTH_LEFT** (step 1) moved G cards from positions 2–3 to 3–4.  
- **K1 (R)** in **SPLIT** (step 2) swapped R cards between positions 2–5.  
- **K2 (B)** in **BOTH_RIGHT** (step 5) moved B cards from positions 1–4 to 5–4.  

However, alternative explanations exist for edge cases (e.g., overlapping swaps or partial movements) not fully tested in this instance. The terminal reward of **0** indicates the sequence did not reach the goal, but the skill remains provisional.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Key Press Effects Based on Color and Positional Split

**Supported Rules:**
- **For K3 (G):** When both G cards are in a **SPLIT** configuration (one in left half, one in right half), the key press moves the **left G card to the right half** and the **right G card to the end (position 6)**. This was observed in the first step, where G50 (position 3) moved to position 6 and G92 (position 5) moved to position 4.
- **For K2 (B):** When both B cards are in a **SPLIT** configuration, the key press moves the **right B card to the end (position 6)**. This was observed in steps 3 and 4, where B57 (position 3) and B76 (position 1) were moved to position 6 in split cases. However, step 2 showed an inconsistency where B76 (position 5) was moved to position 1, suggesting alternative rules for split cases involving left-half positions.

**Applicability:**
- The rules apply when the key's color has **both cards in split positions** (one in left half, one in right half). For K3, the observed effect is consistent across the single example. For K2, the rule for right-half cards moving to the end is supported by steps 3 and 4, but step 2 contradicts this, leaving uncertainty for left-half split cases.

**Unresolved Cases:**
- **K2 in split cases with left-half right cards:** The movement of B76 from position 5 (right half) to position 1 (left half) in step 2 suggests an alternative rule (e.g., moving to the front) that is not yet confirmed. This remains untested and could be a separate rule or an anomaly.

**Citations:**
- Trajectory H17: Steps 1–5 demonstrate the effects of K3 and K2 in split cases. The terminal reward of 0 indicates the goal was not achieved, but the steps provide evidence for the observed rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Rearrangement Rule for Key Presses Based on Card Position

**Supported Rule:**  
When pressing a key, the two cards of its associated color are rearranged as follows:  
- **If both cards are in the same half (BOTH_LEFT or BOTH_RIGHT):** Move the rightmost card to the opposite half.  
- **If the cards are split (one in each half):** Move the left card to the right half.  

**Applicability:**  
This rule applies when the key is pressed and the two cards of its color are in the same half (BOTH_LEFT or BOTH_RIGHT) or split (SPLIT). The rule is derived from the trajectory H18, where key presses consistently moved cards to opposite halves or adjusted split positions to align with the goal.  

**Unresolved Cases:**  
- **Step 3 (K2, B):** Both B cards were in the left half (positions 1 and 3). The rule suggests moving the right card (position 3) to the right half, but the observed result moved it to position 2 (still left half). This discrepancy may indicate an alternative rule (e.g., swapping positions within the left half) or an exception.  
- **Generalization:** The rule assumes consistent behavior for the same key and case, but this trajectory does not test all possible scenarios (e.g., multiple splits or edge cases).  

**Evidence:**  
- **Trajectory H18:** The sequence of key presses and queue changes aligns with the rule in steps 1, 2, and 4. The terminal reward confirms the rule's effectiveness in reaching the goal.  
- **Untested Possibility:** The observed step 3 may suggest a different rule (e.g., moving the left card to the left half), but the evidence does not rule this out.  

**Conclusion:**  
This rule is provisional and supported by the trajectory, but further testing is required to confirm its universality.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules Based on Color and Position Cases

**Supported Rules:**
1. **K2 (B) with BOTH_RIGHT**: When both B cards are in positions 4–6 (right half), pressing K2 swaps the B cards with the first two cards in the left half (positions 1–3).  
   - *Example*: In trajectory H19, initial B cards were at positions 4 and 5. After pressing K2, the B cards remained in positions 4–5, but the left half rotated (G28 → position 2, R37 → position 3, R79 → position 1). This suggests swapping B cards with left-half cards, though the exact mechanics remain ambiguous.  

2. **K1 (R) with SPLIT**: When R cards are split (one in left, one in right), pressing K1 swaps the R card in the left half with the first card in the right half.  
   - *Example*: In step 2 of H19, R cards were at positions 1 and 3. After pressing K1, the R card at position 3 (R37) was swapped with B49 (position 4), and R79 (position 1) was moved to position 5.  

3. **K3 (G) with BOTH_LEFT**: When both G cards are in positions 1–3 (left half), pressing K3 swaps the G cards with the first two cards in the right half (positions 4–6).  
   - *Example*: In step 3 of H19, G cards were at positions 2 and 3. After pressing K3, G28 (position 2) and G49 (position 3) were swapped with B49 (position 4) and B79 (position 5), resulting in G cards moving to the right half.  

**Unresolved Cases:**  
- **K2 (B) with BOTH_RIGHT**: The observed effect in H19 does not clearly match a direct swap of B cards with left-half cards. Alternative explanations include rotating the left half or moving B cards to the left.  
- **K1 (R) with SPLIT**: The exact mechanism for swapping R cards with right-half cards is unclear. Further examples would clarify whether this is a direct swap or a broader rearrangement.  

**Applicability:**  
These rules apply to the same key and case combination observed in H19. Other cases (e.g., SPLIT for K2 or BOTH_LEFT for K1) may follow different rules, which are not tested here.  

**Citations:**  
- Trajectory H19: Steps 1–3 demonstrate the rules for K2 (BOTH_RIGHT), K1 (SPLIT), and K3 (BOTH_LEFT).  
- The terminal reward (reward: 1) confirms the goal state was achieved, validating the sequence of actions.  

**Note:** This skill is provisional and assumes the same rearrangement rules apply consistently. Alternative explanations for the observed effects remain possible.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q09

**Supported Rules:**
1. **K2 (Blue) - BOTH_RIGHT:**  
   When both blue cards are in positions 4–6 (right half), pressing K2 reverses the left half (positions 1–3).  
   - **Evidence:** Trajectory H20, steps 1–2.  
     - Initial queue: `["G59","R73","G97","B15","R6","B53"]` → After K2: `["G97","G59","R73","B15","R6","B53"]`.  
     - Reversing left half (positions 1–3) from `[G59, R73, G97]` to `[G97, G59, R73]`.  
     - Repeated K2 press in step 2 confirmed the same reversal.  

2. **K3 (Green) - SPLIT:**  
   When green cards are split (one in each half), pressing K3 moves the right green card to the left half.  
   - **Evidence:** Trajectory H20, step 5.  
     - Before: `["G59","B15","R73","G97","R6","B53"]` → After K3: `["G59","B15","G97","R6","B53","R73"]`.  
     - Green card `G97` (originally in position 4) moves to position 3 (left half).  

**Unresolved Cases:**
- **K1 (Red) - SPLIT:**  
  When red cards are split (one in each half), the effect is ambiguous.  
  - **Observation:** Trajectory H20, steps 3–4.  
    - Step 3: Pressing K1 on split red cards (`R73` in left, `R6` in right) resulted in `["B15","R73","G97","G59","R6","B53"]`.  
    - Step 4: Pressing K1 again on split red cards (`R73` in left, `R6` in right) resulted in `["G59","B15","R73","G97","R6","B53"]`.  
  - **Possibilities:**  
    - The action may involve swapping the left and right halves (but this is not fully consistent).  
    - The action could involve moving the left red card to the right half, but this is not directly observed.  
  - **Conclusion:** The exact mechanism for K1 in split cases remains untested and requires further evidence.  

**Applicability Notes:**  
- The rules for K2 and K3 are consistent with observed outcomes.  
- The rule for K1 in split cases is not definitively established and may depend on additional factors not captured in the provided trajectory.  

**Citation:**  
- Trajectory H20, steps 1–5.  
- Observations of queue transformations before and after key presses.  

This skill highlights actionable rules for K2 and K3 while acknowledging the uncertainty surrounding K1 in split scenarios.
</trajectory_skill>