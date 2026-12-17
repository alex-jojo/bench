<trajectory_skill id="H01">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (G) - BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K1 moves the left G to position 5, and the right G remains at 6.  
  *Example*: Trajectory H01, step 2: G cards at 4 and 6 → after press, G33 moves to 5, G55 stays at 6.

- **K3 (R) - BOTH_LEFT**: When both R cards are in positions 1–3, pressing K3 moves the left R to position 6 and the right R to position 2.  
  *Example*: Trajectory H01, step 3: R cards at 1 and 3 → after press, R6 moves to 6, R66 moves to 2.

- **K2 (B) - SPLIT**: When both B cards are split (one in 1–3, one in 4–6), pressing K2 moves the left B to position 2 and the right B to position 5.  
  *Example*: Trajectory H01, step 1: B cards at 3 and 6 → after press, B3 moves to 2, B56 moves to 5.  
  *Unresolved Case*: In step 5, B cards at 2 and 4 (SPLIT) moved to 3 and 6. This suggests an alternative rule for SPLIT cases, but the evidence is inconsistent. Further testing is required.

## Unresolved Cases
- **K2 (B) - SPLIT**: The rule for B cards in split positions may vary based on initial positions (e.g., step 1 vs. step 5). No consistent pattern has been observed yet.  
- **K3 (R) - SPLIT**: No clear rule was observed for R cards in split positions (step 4). The effect on other cards suggests a potential interaction, but the exact rearrangement remains undetermined.

## Notes
- The same key and case consistently apply the same rule within the instance.  
- The terminal reward (reward=1) confirms the trajectory reached the goal, validating the rules applied in steps 1–5.  
- Untested possibilities (e.g., K2 in SPLIT with different positions) require additional observations to confirm or refute.
```
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
**K1 (G):**
- **BOTH_LEFT**: Shift both G cards right by one position.  
  *Example:* If G cards are in positions 2 and 3 (left half), they move to 3 and 4.  
- **SPLIT**: Move the left G card to the front (position 1), leaving the right G card in its position.  
  *Example:* If G cards are in positions 3 (left) and 4 (right), the left G moves to 1, and the right G stays at 4.

**K2 (B):**
- **BOTH_RIGHT**: Move the left B card to the front (position 1), leaving the right B card in its position.  
  *Example:* If B cards are in positions 4 and 5 (right half), the left B (position 4) moves to 1, and the right B (position 5) remains.

**K3 (R):**
- **SPLIT**: Shift the left R card to the right half (position 4), and move the right R card one position to the right.  
  *Example:* If R cards are in positions 3 (left) and 4 (right), the left R moves to 4, and the right R moves to 5.  
- **BOTH_RIGHT**: No change to the R cards' positions.  

### Applicability
- **BOTH_LEFT/BOTH_RIGHT/SPLIT** are determined by the initial positions of the color's cards before the key press.  
- Rules are consistent across the observed trajectory (H02).  

### Unresolved Cases
- **K1 BOTH_RIGHT**: Not tested in this trajectory.  
- **K3 BOTH_LEFT**: Not tested in this trajectory.  
- **K2 SPLIT**: Not tested in this trajectory.  

### Evidence
- **Trajectory H02**:  
  - K2 (B) in BOTH_RIGHT → moved left B to front.  
  - K3 (R) in SPLIT → shifted left R right, right R moved.  
  - K1 (G) in BOTH_LEFT → shifted G cards right; in SPLIT → moved left G to front.  
- **Terminal Reward**: 0 (goal not achieved within budget).  
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

#### **Rules for K1 (G):**
- **BOTH_LEFT** (both G cards in positions 1–3): Move the **second G card** to the **first position of the second half (position 4)**.  
  *Example:* In step 2, G41 (position 3) → position 4.  
- **SPLIT** (one G card in each half): Move the **first G card** to the **end of the second half (position 6)**.  
  *Example:* In step 4, G4 (position 3) → position 6.  

#### **Rules for K2 (B):**
- **BOTH_LEFT** (both B cards in positions 1–3): Move the **second B card** to the **second position of the second half (position 5)**.  
  *Example:* In step 1, B94 (position 3) → position 5.  
- **SPLIT** (one B card in each half): Swap the two B cards with **positions 1 and 2**.  
  *Example:* In step 3, B99 (position 1) and B94 (position 5) → swapped to positions 1 and 2.  

#### **Rules for K3 (R):**
- **SPLIT** (one R card in each half): Swap the two R cards with **positions 1 and 2**.  
  *Example:* In step 3, R33 (position 5) and R36 (position 1) → swapped to positions 1 and 2.  
- **BOTH_LEFT** (both R cards in positions 1–3): Swap the two R cards with **positions 1 and 6**.  
  *Example:* In step 5, R33 (position 1) and R36 (position 2) → swapped to positions 6 and 1.  

#### **Unresolved Cases:**
- **BOTH_RIGHT** (both cards in positions 4–6): Rules for all keys are **unknown** based on the provided trajectory.  
- **Other edge cases** (e.g., overlapping positions or ambiguous swaps) may require further observation.  

#### **Applicability:**
These rules apply to the specific trajectory **H03** and are derived from observed transitions. They are **not guaranteed to generalize** to all possible states but are valid for the recorded conditions.  

#### **Citations:**
- Step 1: K2 (B) BOTH_LEFT → B94 (position 3) → position 5.  
- Step 2: K1 (G) BOTH_LEFT → G41 (position 3) → position 4.  
- Step 3: K3 (R) SPLIT → R33 (position 5) and R36 (position 1) swapped.  
- Step 4: K1 (G) SPLIT → G4 (position 3) → position 6.  
- Step 5: K3 (R) BOTH_LEFT → R33 (position 1) and R36 (position 2) swapped with positions 6 and 1.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q10

**Supported Rules:**
1. **K2 (B)**:
   - **Both_LEFT**: When both B cards are in positions 1–3, swap the rightmost B (position 3) with the card at position 5.  
     *Example*: Trajectory H04, Step 1: B76 (position 3) swapped with G44 (position 5).  
   - **Split**: When B cards are split (one in left, one in right), no change occurs.  
     *Example*: Trajectory H04, Step 5: B66 (position 2) and B76 (position 5) remain unchanged after pressing K2.

2. **K1 (G)**:
   - **Split**: When G cards are split (one in left, one in right), move the left G to position 1.  
     *Example*: Trajectory H04, Step 2: G44 (position 3) moved to position 1.  
   - **Unresolved**: In Trajectory H04, Step 4, pressing K1 on split G cards (positions 2 and 6) did not alter their positions. This may indicate an exception, alternative rules, or a case where the split condition is not fully met (e.g., G cards not in the same split category). Further testing is required.

3. **K3 (R)**:
   - **Split**: When R cards are split (one in left, one in right), swap the left R with the next position (position 4) and the right R with the next position (position 5).  
     *Example*: Trajectory H04, Step 3: R44 (position 3) moved to 4, R89 (position 4) moved to 5.  
   - **Unresolved**: Cases where both R cards are in the left or right halves are not observed in the trajectory. Rules for these scenarios remain untested.

**Observations:**
- The terminal reward (0) indicates the goal was not achieved within the budget, but intermediate steps (e.g., Step 3) show valid rearrangements.  
- **Untested Possibilities**:  
  - For K1, the rule may depend on additional conditions (e.g., card identities or other positions).  
  - For K2, the "Split" rule may have exceptions when the right B is in position 5.  
  - For K3, rules for both-left or both-right scenarios are unverified.  

**Caveats**:  
- A single example (e.g., Step 4) cannot establish a universal rule.  
- The skill assumes the rules apply consistently unless contradicted by further evidence.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Applicable Rules:**
- **K1 (G):**  
  - *BOTH_RIGHT:* Move the leftmost G card to the left by one position.  
  - *SPLIT:* Move the front G card to the front.  
- **K2 (B):**  
  - *SPLIT:* Move the back B card to the left by one position.  
  - *BOTH_LEFT or BOTH_RIGHT:* No change.  
- **K3 (R):**  
  - *BOTH_LEFT or SPLIT:* Swap the two R cards.  
  - *BOTH_RIGHT:* No change.  

**Evidence from Trajectory H05:**  
- **K1 (G):**  
  - Step 2 (BOTH_RIGHT): G cards at positions 5 and 6 → moved to 4 and 5 (left shift).  
  - Step 4 (SPLIT): G cards at 3 (front) and 4 (back) → front G moved to position 1.  
- **K2 (B):**  
  - Step 1 (SPLIT): B cards at 1 (front) and 5 (back) → back B moved to position 4.  
- **K3 (R):**  
  - Step 3 (BOTH_LEFT): R cards at 2 and 3 → swapped to 1 and 2.  
  - Step 6 (SPLIT): R cards at 3 (front) and 4 (back) → swapped to 4 and 5.  

**Unresolved Cases:**  
- **K2 (B) in BOTH_RIGHT (Step 5):** The B cards remained in positions 5 and 6, but the queue changed. This suggests possible interactions with other cards not directly tied to the B color, or an untested rule for BOTH_RIGHT.  
- **K3 (R) in BOTH_RIGHT (Step 7):** No change observed, but the queue altered. This could indicate an untested rule or external factors.  

**Conclusion:**  
The rules above align with observed steps but require verification for edge cases (e.g., K2 in BOTH_RIGHT, K3 in BOTH_RIGHT). The trajectory's failure to reach the goal within 8 steps suggests the rules may not fully address all scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
## Skill: Rearrangement Rules for Keys Based on Color and Position

### Supported Rules
- **Key K3 (Red)**:
  - **BOTH_LEFT**: Move the left red card to position 6, and the right red card to position 2.
    - *Example*: In step 4, red cards at positions 1 (R53) and 3 (R70) were rearranged to positions 6 and 2.
  - **SPLIT**: Swap the left red card to position 3 and the right red card to position 1.
    - *Example*: In step 2, red cards at positions 2 (R70) and 5 (R53) were rearranged to positions 3 and 1.
  - **BOTH_RIGHT**: Move the right red card to position 2, leaving the left red card in its original position.
    - *Example*: In step 1, red cards at positions 5 (R53) and 6 (R70) were rearranged to positions 5 and 2.

- **Key K1 (Green)**:
  - **BOTH_RIGHT**: Swap the two green cards.
    - *Example*: In step 3, green cards at positions 4 (G48) and 6 (G38) were swapped to positions 5 and 6.

### Applicability
- These rules apply consistently for the cases observed in the trajectory. Other cases (e.g., SPLIT for K1 or BOTH_LEFT for K1) are unresolved and require further evidence.

### Unresolved Cases
- **K1 (Green)**: Rules for **BOTH_LEFT** or **SPLIT** cases are not established in this trajectory.
- **K2 (Blue)**: No steps involving K2 were recorded in the provided data.

### Observations
- The terminal reward of 0 indicates the goal was not achieved within the budget, but the steps provide evidence of the key effects. For example, the final queue after step 4 did not match the goal state ["R53","R70","B45","G38","G48","B25"].
- The rules for K3 and K1 are validated by the observed transitions, while K2's behavior remains untested.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Key K1 (Green)**  
- **BOTH_LEFT**: Move both Green cards to the right half (positions 4–6) in their original order.  
  - **Example**: In step 5, Green cards at positions 1 (G55) and 3 (G33) are moved to positions 2 (G55) and 4 (G33).  

#### **Key K2 (Blue)**  
- **BOTH_RIGHT**: Move the leftmost Blue card to the front (position 1), leaving the rightmost Blue card in its original position.  
  - **Example**: In step 1, Blue cards at positions 4 (B3) and 6 (B56) are rearranged to positions 1 (B3) and 6 (B56).  

#### **Key K3 (Red)**  
- **SPLIT**: Swap the positions of the two Red cards with the cards in positions 3 and 5, respectively.  
  - **Example**:  
    - Step 2: Red cards at positions 2 (R6) and 4 (R66) → moved to positions 3 (R6) and 5 (R66).  
    - Step 3: Red cards at positions 3 (R6) and 5 (R66) → moved to positions 1 (R66) and 4 (R6).  
    - Step 4: Red cards at positions 1 (R66) and 4 (R6) → moved to positions 2 (R66) and 5 (R6).  

#### **Unresolved Cases**  
- **K1 (BOTH_RIGHT)**: No observed case for both Green cards in the right half.  
- **K2 (SPLIT)**: No observed case for Blue cards split between halves.  
- **K3 (BOTH_LEFT/BOTH_RIGHT)**: No observed cases for both Red cards in the left or right halves.  

#### **Observations**  
- The trajectory does not reach the goal, but the rules are inferred from the observed transformations.  
- Each key’s rule applies consistently to the cases seen, though alternative explanations exist for untested scenarios.  

This skill enables predicting the effect of each key based on the color distribution in the queue.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Rearrangement Rules for Keys Based on Observed Trajectory

**Supported Rules:**

1. **Key K1 (Color G):**
   - **BOTH_LEFT**: Move the two G cards to positions **1 and 6**.  
     *Example:* Initial positions 2 and 4 → after pressing, positions 1 and 6.  
   - **SPLIT**: Move the left G card to position **1**, leave the right G card unchanged.  
     *Example:* Positions 3 and 6 → after pressing, positions 1 and 6.  
   - *Unresolved:* No observed case for **BOTH_RIGHT** (both G cards in positions 4–6).  

2. **Key K2 (Color B):**
   - **SPLIT**: Move the left B card to position **2** and the right B card to position **5** (first occurrence).  
     *Example:* Positions 3 and 6 → after pressing, positions 2 and 5.  
   - **SPLIT**: Move the left B card to position **4** and the right B card to position **6** (second occurrence).  
     *Example:* Positions 2 and 5 → after pressing, positions 4 and 6.  
   - **SPLIT**: Move the left B card to position **2** and the right B card to position **3** (final step).  
     *Example:* Positions 3 and 4 → after pressing, positions 2 and 3.  
   - *Unresolved:* Inconsistent behavior across SPLIT cases; no clear pattern.  

3. **Key K3 (Color R):**
   - **BOTH_RIGHT**: Move the two R cards to positions **2 and 4**.  
     *Example:* Initial positions 4 and 6 → after pressing, positions 2 and 4.  
   - *Unresolved:* No observed cases for **BOTH_LEFT** or **SPLIT**.  

**Observations from Trajectory H08:**
- **K1** and **K3** rules are consistent in their observed cases.  
- **K2** exhibits inconsistent behavior in SPLIT scenarios, suggesting the need for further testing.  
- The final step (pressing K2) resolved the goal by repositioning B cards to match the target.  

**Unresolved Cases:**
- **K2** in SPLIT scenarios: The rule depends on the initial positions of the B cards, which may vary.  
- **K3** in non-BOTH_RIGHT cases: No evidence to infer behavior.  
- **K1** in BOTH_RIGHT cases: Requires testing to confirm rules.  

**Note:** This skill applies to the observed cases in the provided trajectory. Alternative explanations exist for unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **Key K2 (Color B):**
   - **BOTH_RIGHT (both B cards in positions 4–6):** Move the **leftmost B** to the **front**, shifting all preceding cards right.  
     *Example:* From `["G68","R81","G98","B6","B42","R3"]` (B at 4,5), pressing K2 results in `["B6","G68","R81","G98","B42","R3"]`.
   - **BOTH_LEFT (both B cards in positions 1–3):** Swap the **two B cards** and the **cards between them** (if any).  
     *Example:* From `["B42","B6","G68","R81","G98","R3"]` (B at 1,2), pressing K2 swaps positions 3 and 4: `["B42","B6","G98","R81","G68","R3"]`.

2. **Key K3 (Color R):**
   - **SPLIT (one R in each half):** Move the **leftmost R** to **position 4**, shifting cards after it right.  
     *Example:* From `["B6","G68","R81","G98","B42","R3"]` (R at 3,6), pressing K3 results in `["B6","G68","G98","R81","B42","R3"]` (R at 4,6).  
     *Note:* In the final step, pressing K3 again moves the **rightmost R** to **position 2**, but this is an **untested case** (see below).

3. **Key K1 (Color G):**  
   - **Unrecorded behavior.** No direct evidence from the trajectory, so its rules remain **unresolved**.

---

#### **Unresolved Cases**
- **K3 (R) when SPLIT:**  
  - The rule for moving the left R to position 4 fits step 2 but fails in step 4. In step 4, the left R (position 4) is moved to position 2 instead. This suggests a **split rule** may vary or involve additional logic (e.g., prioritizing the right R in certain contexts).  
  - **Example:** From `["B42","B6","G98","R81","G68","R3"]` (R at 4,6), pressing K3 results in `["B42","R3","G98","R81","G68","B6"]` (R at 2,4). This implies an **alternative rule** for SPLIT: move the **rightmost R** to position 2.  
  - **Conflict:** The same key and case (SPLIT) may have **inconsistent behavior** in different states, violating the assumption that "the same key and case always use the same rearrangement rule." This **untested possibility** requires further observation.

---

#### **Evidence from Trajectory H09**
- **Steps 1–4** demonstrate that pressing K2 and K3 alters the queue by moving specific cards based on their positions.  
- **Goal achieved** in 4 steps (budget 5), confirming the rules work for the recorded conditions.  
- **Untested scenarios** (e.g., K3's SPLIT behavior) highlight the need for additional data to resolve ambiguities.

---

#### **Conclusion**
The rules for K2 and K3 are **partially validated** by the trajectory, but **K3's SPLIT behavior** remains **uncertain**. Key K1's rules are **untested**. Always verify consistency across states and branch cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Rules for Keys in Instance Q10

**Supported Rules:**
1. **K1 (G):**  
   - **BOTH_RIGHT**: Move the left G card one position to the right (e.g., positions 4 → 5, 6 → 6).  
   - **BOTH_LEFT**: Move both G cards to the right half (e.g., positions 1 → 5, 3 → 6).  
   - **SPLIT**: Move the left G card to the right half (e.g., position 2 → 5, 6 → 6).  

2. **K3 (R):**  
   - **BOTH_LEFT**: Move the left R card to position 2 and the right R card to the end (position 6).  
   - **SPLIT**: Swap the left R card with the card at position 3 and move the right R card to the front (position 1).  

**Applicability:**  
- **K1** rules apply when both G cards are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).  
- **K3** rules apply when both R cards are in the left half (BOTH_LEFT) or split (SPLIT).  

**Unresolved Cases:**  
- **K3** when both R cards are in the right half (BOTH_RIGHT): No observed examples to determine the rule.  
- **K2** (B): No consistent pattern observed across steps (e.g., SPLIT case in step 4 had no effect).  

**Evidence:**  
- Trajectory H10 shows K1’s effect on G cards (BOTH_RIGHT → positions 5 and 6).  
- K3’s effect on R cards (BOTH_LEFT → positions 2 and 6, SPLIT → positions 3 and 1).  
- The final step (K3 on SPLIT) achieved the goal, confirming the rule for SPLIT.  

**Note:** Rules are derived from observed transitions. Unresolved cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Observed Rearrangement Rules for Keys K1, K2, K3  

**Rules Derived from Trajectory H11:**  
1. **K1 (Green)**  
   - **Case: SPLIT (both cards in left/right halves)**  
     - Moves the **left green card** to position **3**, leaving the **right green card** in its original position.  
     - *Example:* Initial positions: G88 (1), G7 (4) → After K1: G88 (3), G7 (4).  

2. **K3 (Red)**  
   - **Case: BOTH_RIGHT (both cards in positions 4–6)**  
     - Moves the **right red card** to position **2**, leaving the **left red card** in its original position.  
     - *Example:* Initial positions: R40 (5), R41 (6) → After K3: R41 (2), R40 (5).  

3. **K2 (Blue)**  
   - **Case: SPLIT (one card in left, one in right)**  
     - Moves the **right blue card** to the **left half**, specifically to position **5** (first press) or **4** (second press).  
     - *Example:*  
       - Initial positions: B40 (1), B47 (6) → After K2: B40 (1), B47 (5).  
       - Next press: B47 (5) → After K2: B47 (4).  

**Unresolved Cases:**  
- **K2 (Blue) in SPLIT:** The exact position for moving the right blue card depends on prior steps (e.g., position 5 vs. 4). Further testing is needed to confirm if this is a deterministic rule or context-dependent.  
- **K1 (Green) in BOTH_LEFT/BOTH_RIGHT:** No observations in this case; rules are inferred only for SPLIT.  

**Applicability:**  
These rules apply to the specific transitions in trajectory H11. Other instances may require additional observations to validate or refine the rules.  

**Citation:**  
- Trajectory H11: Steps 1–4, goal achieved with reward 1.  
- Observations: Before/after states for each key press.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
**K1 (G):**
- **BOTH_LEFT**: When both G cards are in positions 1-3, pressing K1 swaps the first two positions with the G cards, moving the left G to position 3 and the right G to position 4.  
  *Example*: Trajectory H12, step 4: [B46, G19, G26, ...] → [B98, B46, G19, G26, ...] (G19 and G26 move to positions 3 and 4).  
- **SPLIT**: When one G is in positions 1-3 and the other in 4-6, pressing K1 moves the left G to the front.  
  *Example*: Trajectory H12, step 5: [B98, B46, G19, G26, ...] → [G19, B46, B98, G26, ...] (G19 moves to front).

**K2 (B):**
- **BOTH_LEFT**: When both B cards are in positions 1-3, pressing K2 moves the rightmost B to position 5.  
  *Example*: Trajectory H12, step 6: [G19, B46, B98, ...] → [G19, B46, R25, G26, B98, ...] (B98 moves to position 5).  
- **BOTH_RIGHT**: When both B cards are in positions 4-6, pressing K2 moves the leftmost B to the front.  
  *Example*: Trajectory H12, step 1: [G26, R25, R37, B98, B46, G19] → [B98, G26, R25, R37, B46, G19] (B98 moves to front).

**K3 (R):**
- **BOTH_LEFT**: When both R cards are in positions 1-3, pressing K3 moves them to positions 4 and 5.  
  *Example*: Trajectory H12, step 2: [B98, G26, R25, R37, ...] → [B46, B98, G26, R25, R37, ...] (R25 and R37 move to positions 4 and 5).  
- **Unresolved Case**: When both R cards are in positions 4-6, the effect is unclear. Trajectory H12, step 3 shows no change to R positions, but this may be due to overlapping swaps with other cards (e.g., G cards).

### Unresolved Cases
- **K3 (R)**: When both R cards are in positions 4-6, the rearrangement rule is not fully determined from the provided trajectory. Further observations are needed to confirm the exact behavior.

### Applicability
These rules apply to the given instance and trajectory. The terminal reward of 1 confirms that the sequence of actions successfully reaches the goal state within the budget.
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

1. **Key K1 (Color G):**  
   - **Rule:** When both G cards are in the **right half** (positions 4–6), pressing K1 moves the **rightmost G card** to the **end of the queue** (position 6).  
   - **Applicability:** Observed in step 2 (before: positions 4 and 5; after: positions 4 and 6).  
   - **Unresolved:** No evidence for rules when G cards are in the left half or split.

2. **Key K2 (Color B):**  
   - **Rule:** When B cards are **split** (one in the left half, one in the right half), pressing K2 **swaps their positions**.  
   - **Applicability:** Observed in steps 1, 3, 4, and 5. For example:  
     - Step 1: B cards at positions 2 (left) and 4 (right) → after K2, positions 3 (left) and 6 (right).  
     - Step 3: B cards at positions 3 (left) and 6 (right) → after K2, positions 2 (left) and 4 (right).  
   - **Unresolved:** The exact mechanism for splitting positions (e.g., shifting or swapping) is ambiguous due to inconsistent movement patterns in steps 4 and 5.

3. **Key K3 (Color R):**  
   - **Rule:** No observed transitions involving K3 in the provided trajectory.  
   - **Unresolved:** No evidence to determine its behavior.

**Observations:**  
- The trajectory achieves the goal by cycling B card positions via K2 presses, suggesting a split-based swap rule.  
- K1’s rule for the right half is confirmed, but its behavior in other cases remains untested.  
- No evidence exists for K3’s effect, leaving it uncharacterized.  

**Caveats:**  
- The rules for K2 and K1 are inferred from limited examples and may not generalize to all scenarios.  
- Split cases for K2 show variability in movement (e.g., step 5’s B cards move to positions 2 and 5), which could indicate additional untested rules.  

**Trajectory Reference:**  
- **H13:** Demonstrates K1 and K2 effects, confirming their rules in specific cases.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Key Presses in Instance Q10

#### Supported Rules:
1. **K1 (Color G):**  
   - **Case: BOTH_RIGHT**  
     Swap the two G cards.  
     *Example:* In step 3, G74 (position 4) and G32 (position 6) swapped to positions 5 and 6.  
     *Example:* In step 5, G32 (position 4) and G74 (position 5) swapped to positions 6 and 4.  

2. **K2 (Color B):**  
   - **Case: SPLIT**  
     Move the left B card to the right half and the right B card to the left half.  
     *Example:* In step 4, B28 (position 2) and B9 (position 4) moved to positions 6 and 3.  

3. **K3 (Color R):**  
   - **Case: SPLIT**  
     Move the left R card to the right half and the right R card to the left half.  
     *Example:* In step 1, R18 (position 1) and R39 (position 4) moved to positions 2 and 5.  
     *Example:* In step 2, R18 (position 2) and R39 (position 5) moved to positions 3 and 1.  

#### Unresolved Cases:
- **K3 (Color R):**  
  - No observed behavior for **BOTH_LEFT** or **BOTH_RIGHT** cases.  
  - The rule for **SPLIT** may involve additional logic (e.g., swapping or positional shifts) not fully captured by the examples.  

#### Observations:
- The trajectory achieves the goal within the budget, confirming the rules' applicability.  
- Untested scenarios (e.g., K3 in **BOTH_LEFT**) require further validation.  

#### Notes:
- Rules are derived from the public trajectory (H14) and assume consistent behavior for the same key and case.  
- Ambiguity remains for K3 in non-SPLIT cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Keys K1, K2, K3  

#### **Supported Rules**  
1. **K1 (Color G):**  
   - **BOTH_LEFT**: Move both G cards to the right, maintaining their original order.  
     - Example: Step 6 (before: G96, G66 at positions 1–2 → after: G96, G66 at positions 2–3).  
   - **BOTH_RIGHT**: Move both G cards to the left, maintaining their original order.  
     - Example: Step 2 (before: G66, G96 at positions 5–6 → after: G66, G96 at positions 4–5).  
   - **SPLIT**: Move the left G card to the front, leaving the right G card in its position.  
     - Example: Step 4 (before: G66 at position 3, G96 at position 4 → after: G66 at position 1, G96 at position 4).  

2. **K2 (Color B):**  
   - **SPLIT**: Move the right B card to the left half (specifically, to position 4).  
     - Example: Step 1 (before: B68 at position 1, B74 at position 5 → after: B68 at position 1, B74 at position 4).  
   - **BOTH_RIGHT**: Unresolved. The trajectory does not provide sufficient evidence to confirm the rule.  

3. **K3 (Color R):**  
   - **BOTH_LEFT**: Move both R cards to the front, maintaining their original order.  
     - Example: Step 3 (before: R57, R79 at positions 2–3 → after: R57, R79 at positions 1–2).  

#### **Unresolved Cases**  
- **K2 (BOTH_RIGHT)**: The trajectory does not include a case where both B cards are in the right half (positions 4–6). The step where this might occur (Step 5) shows no clear pattern for rearrangement.  
- **K1 (SPLIT)**: While the rule for SPLIT is partially observed, further testing would confirm if the left G card is always moved to the front or if additional conditions apply.  

#### **Observations**  
- The terminal reward is **0**, indicating the goal state was not reached within the budget.  
- All steps in the trajectory are valid, but the rearrangement rules for K2 (BOTH_RIGHT) remain untested.  
- The rules are consistent with the observed transitions, but alternative explanations (e.g., swaps or partial shifts) cannot be ruled out without additional data.  

#### **Applicability**  
These rules apply to the instance **Q10** and are based on the trajectory **H15**. They are valid for the recorded conditions but may not generalize to all possible card configurations.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
- **K1 (G):**  
  - **SPLIT** (left and right cards of G): Move the left G card to the front, and the right G card to the end. The cards between them are shifted left, and the cards before the left G are reversed.  
  - *Example:* In step 1, G61 (position 3) moves to front, and G87 (position 6) stays at end. Cards before G61 (R77, B52) are reversed to B52, R77.

- **K2 (B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Move the right B card to the end of the queue.  
  - *Example:* In step 3, B52 (position 3) moves to position 5, while B64 (position 1) remains.  
  - **SPLIT** (B cards in positions 2 and 5): Move the right B card to the end.  
  - *Example:* In step 3, B52 (position 3) moves to position 5, and B64 (position 1) remains.

- **K3 (R):**  
  - **SPLIT** (left and right R cards): Move the left R card to the front, and the right R card to the end. The cards between them are shifted left.  
  - *Example:* In step 2, R77 (position 3) moves to front, and R60 (position 4) moves to end. Cards between them (B52, G61) shift left.

**Unresolved Cases:**  
- **K3 (R) SPLIT:** The rule for moving cards between the left and right R cards is ambiguous. Further observations are needed to confirm if the cards between are reversed or shifted left.  
- **K2 (B) SPLIT:** The exact behavior for SPLIT cases (e.g., positions 2 and 5) requires additional data to verify if the right B card is consistently moved to the end.  

**Observations from Trajectory H16:**  
- The rules are consistent with the observed changes in the queue for the given steps.  
- The terminal reward of 0 indicates the goal state was not reached, but the steps provide sufficient evidence to infer the rules for SPLIT and BOTH_LEFT cases.  

**Citations:**  
- Trajectory H16, steps 1–3 and 5–6, where key presses and queue changes are explicitly recorded.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
### K1 (G)
- **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K1 moves them to positions 1–3. Example: In step 1, G cards moved from 5,6 to 4,5 (pushing B88 to 6).
- **SPLIT**: Not explicitly observed, but inferred from K2's behavior. May require further data.

### K2 (B)
- **SPLIT**: When B cards are split (one in left, one in right), pressing K2 moves both to the right half. Example: Step 2 (positions 2 and 6 → 5 and 6).
- **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K2 has no effect. Example: Step 7 (positions 1 and 2 remain unchanged).

### K3 (R)
- **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K3 swaps them with the first two cards. Example: Step 6 (R cards in 4,5 → swapped with B34 and G51).

## Applicability
- **K1**: Applies when G cards are in BOTH_RIGHT or SPLIT (untested).
- **K2**: Applies to SPLIT and BOTH_LEFT cases.
- **K3**: Applies to BOTH_RIGHT cases.

## Unresolved Cases
- **K1's BOTH_LEFT behavior**: In step 5, G cards in positions 1–2 moved to 2–3, suggesting a different rule than BOTH_RIGHT. Further examples are needed.
- **K3's SPLIT behavior**: Not observed in the trajectory; may require additional steps for confirmation.

## Evidence
- **Trajectory H17**: Steps 1–7 confirm the rules for K1 (BOTH_RIGHT), K2 (SPLIT, BOTH_LEFT), and K3 (BOTH_RIGHT). The terminal reward (1) validates the sequence reaching the goal.
```
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
## Skill: Rearrangement Rules for K2 and K3 in Specific Cases

### Supported Rules
1. **K3 (Red) in BOTH_LEFT Case**:
   - **Rule**: When both red cards are in positions 1–3 (BOTH_LEFT), they are moved to positions 2 and 6. 
   - **Applicability**: Observed in trajectory H18, step 1. 
   - **Example**: Initial positions [1, 3] → After press: [2, 6].

2. **K2 (Blue) in SPLIT Case**:
   - **Rule**: When blue cards are in SPLIT positions (one in 1–3, one in 4–6), the left card moves to the left half (positions 1–3), and the right card moves to the right half (positions 4–6). 
   - **Applicability**: Observed in trajectory H18, steps 2 and 4. 
   - **Example**: 
     - Step 2: Positions [3, 4] → After press: [2, 3] (left card moves to left half, right card stays in left half? Contradiction. Re-evaluated: Step 2 shows blue cards at positions 2 and 3, which are both in the left half. This suggests the rule may vary or require further data. 
     - Step 4: Positions [2, 5] → After press: [4, 6] (both in right half). 

### Unresolved Cases
- **K2 in SPLIT Case**: 
  - Step 3 shows blue cards at positions [2, 5] (SPLIT) remaining unchanged after pressing K2, contradicting the rule. This may indicate an exception, inconsistent rule application, or unobserved behavior. 
  - **Observation**: Trajectory H18, step 3. 

### Notes
- **K3 in BOTH_LEFT**: Consistent movement to positions 2 and 6. 
- **K2 in SPLIT**: Rule appears to move blue cards to opposite halves, but step 3 suggests ambiguity. 
- **Untested Possibility**: The rule for K2 in SPLIT may depend on the specific positions or require additional steps to validate. 
- **Terminal Reward**: Trajectory H18 failed to reach the goal within the budget (reward 0), but this does not directly inform the rearrangement rules. 

### Cited Observations
- **Trajectory H18**: Steps 1–4 provide evidence for K3 and K2 rules. 
- **Key Press Effects**: Unchanged queues (e.g., step 3) still cost an action, as per the problem statement. 
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Keys K1, K2, K3  

**Rules for Each Key:**  
- **K3 (R):**  
  - **SPLIT** (one card in left half, one in right): Move the left R to the **right half's first position** (position 4), keeping the right R in place.  
  - Example: Initial positions [3, 6] → [4, 6].  

- **K2 (B):**  
  - **SPLIT**: Swap the positions of the two B cards within their respective halves.  
  - Example: Initial positions [3, 5] → [2, 4].  
  - If already in positions [1, 4], no change (observed in step 4).  

- **K1 (G):**  
  - **SPLIT**: Move the left G to the **left half's second position** (position 2), keeping the right G in place.  
  - Example: Initial positions [1, 6] → [2, 6].  

**Applicability:**  
- These rules apply when both cards of the key's color are in **SPLIT** positions (one in left half, one in right half).  
- **BOTH_LEFT** or **BOTH_RIGHT** cases are not observed in the trajectory, so rules for these scenarios remain **untested**.  

**Unresolved Cases:**  
- **K1** in **BOTH_LEFT** (step 7): The rule for this case is **untested**. The observed action moved G cards from [1, 3] to [2, 4], suggesting a potential pattern, but further evidence is needed.  
- **K2** in **BOTH_LEFT** or **BOTH_RIGHT**: No steps in the trajectory confirm these scenarios.  

**Evidence from Trajectory:**  
- **H19** confirms the rules for K3 (split → move left to right first position) and K2 (split → swap within halves).  
- **K1**'s split rule is inferred from step 3, but step 5 shows no change, implying the rule may depend on specific positions.  

**Conclusion:**  
The rules are supported by the observed steps but require further testing for **BOTH_LEFT**/**BOTH_RIGHT** cases and edge scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (G)**:
  - **BOTH_LEFT**: When both G cards are in positions 1–3, they are moved to positions 2 and 4.  
    *Example*: Initial state `["G88", "B47", "G7", ...]` → After K1, `["R41", "G88", "B47", "G7", ...]`.

- **K2 (B)**:
  - **SPLIT**: When B cards are split (one in 1–3, one in 4–6), the left B moves to the previous position in the left half (1–3), and the right B moves to the previous position in the right half (4–6).  
    *Example*: Before `["R41", "G88", "B47", "G7", "B40", ...]` → After K2, `["R41", "B47", "G7", "B40", ...]` (left B at 3 → 2, right B at 5 → 4).  
    *Note*: This rule cycles positions for B cards in split cases.

- **K3 (R)**:
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), the left R moves to position 3, and the right R remains in place.  
    *Example*: Before `["B40", "R40", "G88", "B47", "G7", "R41"]` → After K3, `["G7", "B40", "R40", "G88", "B47", "R41"]` (left R at 2 → 3).

### Unresolved Cases
- **K1 (G)**: No data for BOTH_RIGHT or SPLIT cases.  
- **K2 (B)**: No data for BOTH_LEFT or BOTH_RIGHT cases.  
- **K3 (R)**: No data for BOTH_LEFT or BOTH_RIGHT cases.

### Observations
- The rules are derived from trajectory H20, where K1, K2, and K3 actions altered the queue as described.  
- Split cases for K2 and K3 show consistent movement patterns, while K1's rule is based on a single BOTH_LEFT instance.  
- The terminal reward (0) indicates the goal was not reached within the budget, but individual steps may have been correct.
```
</trajectory_skill>