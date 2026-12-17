<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **Key K1 (Color B):**
   - **BOTH_LEFT:** When both B cards are in the first half (positions 1–3), pressing K1 swaps the B cards with the next card in the queue.  
     *Example:* In step 2, B cards at positions 1 and 3 swapped with R cards at positions 2 and 4, resulting in B cards remaining at 1 and 3 but R cards swapped.  
   - **BOTH_RIGHT:** No change to B cards.  
     *Example:* Step 6: B cards at positions 5 and 6 remain unchanged.  
   - **SPLIT:** Unresolved; no observed case where B cards are split.  

2. **Key K2 (Color G):**
   - **BOTH_RIGHT:** No change to G cards.  
     *Example:* Step 3: G cards at positions 5 and 6 remain unchanged.  
   - **SPLIT:** When G cards are split (one in each half), pressing K2 moves the right G card to the left half, swapping with the card at position 3.  
     *Example:* Step 5: G cards at positions 1 and 6 (split) become positions 1 and 3 after pressing K2.  
   - **BOTH_LEFT:** Unresolved; no observed case where G cards are both in the first half.  

3. **Key K3 (Color R):**
   - **SPLIT:** When R cards are split (one in each half), pressing K3 moves the right R card to the left half, swapping with the card at position 4.  
     *Example:* Step 1: R cards at positions 2 and 5 (split) become positions 2 and 4 after pressing K3.  
   - **BOTH_LEFT/RIGHT:** Unresolved; no observed cases for R cards in both halves.  

**Unresolved Cases:**  
- **K1 (B):** SPLIT case not observed.  
- **K2 (G):** BOTH_LEFT case not observed.  
- **K3 (R):** BOTH_LEFT/RIGHT cases not observed.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each key's action depends on the positions of its associated color cards.  
- Pressing a key alters the positions of its color cards based on predefined rearrangement rules, which are consistent within the observed cases.  
- The terminal reward (0) indicates the goal was not reached within the budget, but the steps provide evidence of the key effects.  

**Note:** This skill applies to the specific instance and trajectory provided. Alternative explanations may exist for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Rearrangement Rules for Keys Based on Color and Position

#### **Supported Rules**
1. **K1 (Blue)**:
   - **BOTH_RIGHT**: When both Blue cards are in positions 4–6, move them to the left half (positions 1–3).  
     *Example*: Step 5: B11 (pos 4) and B19 (pos 5) → moved to positions 3 and 4.
   - **SPLIT**: When one Blue card is in the left half (1–3) and one in the right half (4–6), move the left Blue card to the right half.  
     *Example*: Step 4: B11 (pos 3) → moved to pos 4; Step 7: B11 (pos 3) → moved to pos 4.  
   - **Unresolved**: No evidence for **BOTH_LEFT** (both Blue cards in positions 1–3).

2. **K2 (Green)**:
   - **SPLIT**: When one Green card is in the left half (1–3) and one in the right half (4–6), move the left Green card to the end of the queue (position 6).  
     *Example*: Step 1: G50 (pos 3) → moved to pos 6; G2 (pos 5) remains.  
   - **Unresolved**: No evidence for **BOTH_LEFT** or **BOTH_RIGHT**.

3. **K3 (Red)**:
   - **BOTH_LEFT**: When both Red cards are in positions 1–3, swap their positions.  
     *Example*: Step 2: R44 (pos 2) and R18 (pos 3) → swapped to positions 1 and 2.  
     Step 3: R18 (pos 1) and R44 (pos 2) → swapped to positions 2 and 1.  
   - **SPLIT**: When one Red card is in the left half and one in the right half, no action occurs.  
     *Example*: Step 6: R44 (pos 2) and R18 (pos 5) → queue unchanged.  
   - **Unresolved**: No evidence for **BOTH_RIGHT**.

#### **Unresolved Cases**
- **K1 (BOTH_LEFT)**: No observed steps where both Blue cards are in the left half.  
- **K2 (BOTH_LEFT/BOTH_RIGHT)**: No observed steps for these cases.  
- **K3 (BOTH_RIGHT)**: No observed steps where both Red cards are in the right half.  

#### **Key Observations**
- The terminal reward was **0**, indicating the goal state was not achieved within the budget.  
- All steps show the key press effects depend on the color and position distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- **K3**'s **SPLIT** case (step 6) explicitly demonstrates no action, while **K1**'s **SPLIT** case (step 4) involves movement.  

This skill applies to the instance where the inspection_colors are {"K1": "B", "K2": "G", "K3": "R"} and the queue is as described in the trajectory. Unresolved cases require further testing.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys Based on Trajectory H03

#### Supported Rules
1. **K1 (Blue):**
   - **BOTH_LEFT**: Swap the second blue card (position 2) with the card in position 4.  
     *Example:* In step 1, blue cards at positions 1 (B63) and 2 (B44) → after swap, B44 moves to position 4, G71 (originally at 4) moves to position 2.

2. **K2 (Green):**
   - **SPLIT**: Swap the green card in the second half (position 6) with the card in position 3.  
     *Example:* In step 2, green cards at positions 2 (G71) and 6 (G62) → G62 (position 6) swaps with position 3 (R78).
   - **BOTH_LEFT**: Move green cards to positions 1 and 2, swapping position 1 with position 6.  
     *Example:* In step 4, green cards at positions 2 (G71) and 3 (G62) → G71 moves to position 1, G62 to position 2, and R78 (originally at 1) moves to position 6.

3. **K3 (Red):**
   - **BOTH_RIGHT**: Swap positions 1 and 6.  
     *Example:* In step 3, red cards at positions 5 (R33) and 6 (R78) → R78 moves to position 1, B63 (originally at 1) moves to position 6.

#### Applicability and Unresolved Cases
- **K1 in SPLIT** and **K2 in BOTH_RIGHT** have not been observed in this trajectory and require further testing.
- **K3 in SPLIT** and **K3 in BOTH_LEFT** are untested and may follow different rules.
- The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps (e.g., K1's swap in step 1) were valid.

#### Notes
- Rules are consistent with the observed cases but may vary in untested scenarios.  
- The same key and case always apply the same rearrangement rule.  
- The trajectory does not confirm the goal state, but the rules are derived from the transitions.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Blue, BOTH_LEFT):**  
   - **Rule:** Swaps the two red cards in positions 2 and 4.  
   - **Applicability:** When both blue cards are in positions 1–3 (BOTH_LEFT).  
   - **Evidence:** Trajectory `H04` (Step 1): Initial queue `["B87","R56","B79","R68","G8","G5"]` → After pressing K1: `["B87","R68","B79","R56","G8","G5"]`.  
   - **Unresolved:** No further cases for K1 in this trajectory.

2. **K2 (Green, BOTH_RIGHT):**  
   - **Rule:** Moves the left green card to the front and the right green card to position 5.  
   - **Applicability:** When both green cards are in positions 4–6 (BOTH_RIGHT).  
   - **Evidence:** Trajectory `H04` (Step 3): Initial queue `["B87","R68","B79","R56","G8","G5"]` → After pressing K2: `["G8","B87","R68","B79","G5","R56"]`.  
   - **Unresolved:** Conflicting behavior in split cases (see below).

3. **K2 (Green, SPLIT):**  
   - **Rule:** Moves the right green card to position 3.  
   - **Applicability:** When one green card is in the left half (positions 1–3) and the other in the right half (positions 4–6).  
   - **Evidence:** Trajectory `H04` (Step 6): Initial queue `["G8","B87","R68","B79","G5","R56"]` → After pressing K2: `["G8","B87","G5","R56","B79","R68"]`.  
   - **Unresolved:** No further cases for K2 in this trajectory.

4. **K3 (Red, BOTH_RIGHT):**  
   - **Rule:** Moves the right red card to the front.  
   - **Applicability:** When both red cards are in positions 4–6 (BOTH_RIGHT).  
   - **Evidence:** Trajectory `H04` (Step 7): Initial queue `["G8","B87","G5","R56","B79","R68"]` → After pressing K3: `["R68","B87","G5","R56","B79","G8"]`.  
   - **Unresolved:** Inconsistent behavior in split cases (see below).

5. **K3 (Red, SPLIT):**  
   - **Rule:** Moves the right red card to the end (position 6) in some cases, but to position 5 or 4 in others.  
   - **Applicability:** When one red card is in the left half (positions 1–3) and the other in the right half (positions 4–6).  
   - **Evidence:**  
     - Trajectory `H04` (Step 2): Initial queue `["B87","R68","B79","R56","G8","G5"]` → After pressing K3: `["B87","R68","B79","G8","G5","R56"]`.  
     - Trajectory `H04` (Step 4): Initial queue `["G8","B87","R68","B79","G5","R56"]` → After pressing K3: `["G8","B87","R68","G5","R56","B79"]`.  
     - Trajectory `H04` (Step 5): Initial queue `["G8","B87","R68","G5","R56","B79"]` → After pressing K3: `["G8","B87","R68","R56","B79","G5"]`.  
   - **Unresolved:** No clear pattern for split cases; requires further observation.

**Notes:**  
- The rules are derived from observed transitions in `H04`, but some cases (e.g., K3 split) show inconsistent behavior, suggesting additional rules or exceptions may exist.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but this does not affect the validity of the derived rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys Based on Trajectory H05

#### **Supported Rules**
1. **Key K3 (Color R)**  
   - **BOTH_LEFT**: When both R cards are in positions 1–3, they are moved to positions 1 and 2 (leftmost).  
     - *Example*: Step 1: Initial R positions [1, 3] → After pressing K3: [1, 2].  
   - **SPLIT**: When one R card is in the left half (1–3) and the other in the right (4–6), the left R card is moved to position 1, and the right R card is shifted right.  
     - *Example*: Step 2: Initial R positions [2, 3] (BOTH_LEFT). Pressing K3 again moves B61 (non-R) to position 1, but this suggests the rule may involve swapping or moving non-R cards. Further evidence is needed.  

2. **Key K1 (Color B)**  
   - **SPLIT**: When B cards are split (one in left, one in right), the left B card is moved to position 1, and the right B card is shifted right.  
     - *Example*: Step 3: Initial B positions [1, 4] → After pressing K1: B61 moves to position 2, B59 remains at 4. Step 4: Pressing K1 again moves B59 to position 1 and B61 to position 2.  

#### **Unresolved Cases**
- **K3 Rule for BOTH_LEFT**: In Step 2, pressing K3 again after both R cards are in the left half (positions 2 and 3) results in B61 moving to position 1, which is not an R card. This suggests the rule may involve additional interactions (e.g., swapping non-R cards) or incomplete pattern recognition.  
- **K3 Rule for BOTH_RIGHT**: No evidence in the trajectory for both R cards in the right half (positions 4–6).  

#### **Observations**
- The trajectory successfully reaches the goal state via K1 and K3 presses, confirming the rules for SPLIT and BOTH_LEFT cases.  
- Untested possibilities (e.g., K3 on BOTH_RIGHT, K2 interactions) require further data.  

#### **Citation**
- Trajectory **H05** demonstrates the rules for K3 (BOTH_LEFT) and K1 (SPLIT). Steps 1–4 provide evidence for these cases, while other scenarios remain unconfirmed.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (Blue, B)**  
   - **SPLIT Case**: Swaps the positions of the two B cards.  
     - *Evidence*: Step 2: B cards at positions 3 (left) and 5 (right) → after action, B26 (originally at 5) moves to position 1 (front), and B85 (originally at 3) moves to position 4 (right).  
     - *Unresolved*: No other cases observed for K1.  

2. **K2 (Green, G)**  
   - **BOTH_LEFT Case**: Moves both G cards to the front (positions 1 and 2).  
     - *Evidence*: Step 1 and Step 3: G cards at positions 2–3 → after action, moved to 1–2.  
     - *Unresolved*: Step 4 shows inconsistency (G cards at 1–2 → after action, G43 remains at 1, G67 moves to 6). This suggests an alternative rule (e.g., swapping or moving one to end), but no further evidence is available.  

3. **K3 (Red, R)**  
   - **SPLIT Case**: Swaps the positions of the two R cards.  
     - *Evidence*: Step 6: R cards at positions 3 (left) and 6 (right) → after action, R92 (originally at 6) moves to position 5, and B26 (position 4) moves to 6. This implies swapping R92 with B26, indirectly affecting R positions.  
     - *Unresolved*: Step 5 shows no change for SPLIT case, suggesting possible conditional behavior or exceptions.  

### Unresolved Cases
- **K2 (G) in BOTH_LEFT**: Step 4 contradicts the "move to front" rule. Further observations are needed to confirm if the rule is context-dependent (e.g., swapping or moving one to end).  
- **K3 (R) in SPLIT**: Step 5 shows no change, while Step 6 shows a swap. This may indicate a conditional rule (e.g., only swapping if certain conditions are met).  

### Notes
- All rules are derived from the trajectory H06.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not affect the inferred rules.  
- Alternative explanations (e.g., K2 swapping G cards in BOTH_LEFT) are possible but lack supporting evidence.  
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Rearrangement Rules for Key Presses in Instance Q12

#### **Supported Rules**
1. **K1 (B)**:
   - **BOTH_LEFT**: Swap the second B card with the card in position 4.  
     *Example*: In step 1, B1 (position 2) swaps with G34 (position 4), moving B1 to position 4 and G34 to position 2.
   - **SPLIT**: Move the B card in the second half to the first half.  
     *Example*: If B cards are in positions 1 (first half) and 4 (second half), the B in position 4 moves to the first half.
   - **BOTH_RIGHT**: Unresolved. No observed cases.

2. **K2 (G)**:
   - **SPLIT**: Move the G card in the second half to the first half.  
     *Example*: In step 2, G32 (position 6) moves to position 3.
   - **BOTH_LEFT**: Move the first card to the end.  
     *Example*: In step 3, B69 (position 1) moves to position 6.
   - **BOTH_RIGHT**: Swap the first two cards.  
     *Example*: In step 6, B69 (position 1) and R97 (position 2) swap positions.

3. **K3 (R)**:
   - **BOTH_RIGHT**: Swap the first and last cards.  
     *Example*: In step 4, G34 (position 1) and B69 (position 6) swap positions.

#### **Unresolved Cases**
- **K1 (B) BOTH_RIGHT**: No observed cases; rules for this scenario are untested.
- **K2 (G) BOTH_RIGHT**: Step 6 suggests a swap of first two cards, but this may not generalize (e.g., depends on other cards' positions).

#### **Observations**
- The rules are derived from the trajectory's steps, where each key press altered the queue in a consistent manner based on the color's positions.
- The terminal reward (1) confirms the goal was achieved within the budget, validating the sequence of actions.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Rules for K3 (Color R):**
- **Case: SPLIT** (one R in first half, one in second half): Move the **right R card to the end** of the queue.
  - Example: Initial positions [1 (R41), 4 (R29)] → After pressing K3, R29 moves to position 6.
- **Case: BOTH_LEFT** (both R cards in first half): Not observed in the trajectory, but could involve swapping or moving the right R to the end.
- **Case: BOTH_RIGHT** (both R cards in second half): Not observed in the trajectory, but could involve moving the right R to the previous position.

#### **Rules for K2 (Color G):**
- **Case: BOTH_RIGHT** (both G cards in second half): Move the **left G card to the front** of the queue.
  - Example: Initial positions [4 (G33), 6 (G4)] → After pressing K2, G33 moves to position 1.
- **Case: SPLIT** (one G in first half, one in second half): Move the **right G card to the end** of the queue.
  - Example: Initial positions [2 (G33), 5 (G4)] → After pressing K2, G4 moves to position 6.

#### **Rules for K1 (Color B):**
- **Case: BOTH_RIGHT** (both B cards in second half): Move the **right B card to the previous position**.
  - Example: Initial positions [4 (B59), 6 (B61)] → After pressing K1, B61 moves to position 5.
- **Case: SPLIT** (one B in first half, one in second half): Move the **right B card to the previous position**.
  - Example: Initial positions [3 (B61), 4 (B59)] → After pressing K1, B59 moves to position 5.

#### **Unresolved Cases:**
- **K3 in BOTH_LEFT or BOTH_RIGHT**: No evidence in the trajectory to confirm rules for these cases.
- **K1 in BOTH_LEFT**: No observed transitions for this case.

#### **Observations from Trajectory H08:**
- **K3** consistently moves the right R card to the end or previous position when in SPLIT cases.
- **K2** swaps left G to front in BOTH_RIGHT and moves right G to end in SPLIT.
- **K1** moves the right B card to the previous position in BOTH_RIGHT and SPLIT cases.

#### **Note:**
The rules are derived from observed transitions in the trajectory. Other cases (e.g., BOTH_LEFT for K1 or K3) require further evidence to confirm. The skill assumes the same rearrangement rule applies for the same key and case throughout the instance.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **K2 (Color G)**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6 (right half), move the **leftmost G to position 1** and leave the other G in its original position.  
     *Example*: Initial queue `["B11","R44","B19","G50","G2","R18"]` → After pressing K2: `["G50","B11","R44","B19","G2","R18"]` (G50 moves to front).  

2. **K3 (Color R)**  
   - **SPLIT**: When one R is in the left half (1–3) and one in the right half (4–6), move the **right R to the end of the queue**.  
     *Example*: Queue `["G50","B11","R44","B19","G2","R18"]` → After pressing K3: `["G50","B11","R44","G2","R18","B19"]` (R18 moves to position 6).  

3. **K1 (Color B)**  
   - **SPLIT**: When one B is in the left half (1–3) and one in the right half (4–6), move the **left B to the next position** (i.e., increment its index by 1).  
     *Example*: Queue `["G50","B11","R44","G2","R18","B19"]` → After pressing K1: `["R18","G50","B11","R44","G2","B19"]` (B11 moves from position 2 to 3).  

#### **Unresolved Cases**
- **K2 (G)**: Rules for **BOTH_LEFT** (both Gs in positions 1–3) or **SPLIT** (one G in each half) are not tested in this trajectory.  
- **K3 (R)**: Rules for **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** with the left R in the right half (e.g., R in position 4–6 and another in 1–3) are untested.  
- **K1 (B)**: Rules for **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** with the left B in the right half are untested.  

#### **Observations**
- The terminal reward of **1** confirms the goal state `["G50","R44","R18","B11","B19","G2"]` was achieved within the budget.  
- All steps in the trajectory align with the observed rules, but no other cases are covered.  

#### **Citations**
- Trajectory **H09** provides evidence for the rules above.  
- Untested scenarios (e.g., **BOTH_LEFT** for any key) require further experimentation.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
### Skill: Rearrangement Rules for Keys K1, K2, K3

**Rules:**
- **K1 (Blue):** 
  - When both blue cards are in the **left half (positions 1-3)**, move them to the **right half (positions 4-6)**.
  - When both are in the **right half**, move them to the **left half**.
  - When split (one in left, one in right), no change (observed in step 5).

- **K2 (Green):** 
  - When both green cards are in the **right half**, move them to the **left half** (observed in step 3).
  - When both are in the **left half**, move them to the **right half**.
  - When split, no change (untested).

- **K3 (Red):** 
  - When both red cards are in the **right half**, move them to **split positions** (left and right) (observed in step 4).
  - When split (one in left, one in right), move the **right card to the left** (observed in step 1).
  - When both in the **left half**, move them to the **right half** (untested).

**Applicability:**
- **K1** and **K2** show clear patterns for same-half scenarios. **K3** behavior is less consistent, requiring further testing for split cases.

**Unresolved Cases:**
- **K3** split cases: The observed effect in step 1 (split → split) and step 4 (split → split) may indicate a different rule, but evidence is limited. Further steps with split scenarios are needed to confirm.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for Keys K1, K2, K3  

**Supported Rules:**  
1. **K1 (Blue):**  
   - **Split (one in each half):** Move the left Blue card **one position to the right** (e.g., from position 3 → 4), while the right Blue card remains in its original position.  
   - **BOTH_LEFT:** Move both Blue cards **one position to the right** (e.g., positions 1→2, 2→3).  
   - **BOTH_RIGHT:** Move the left Blue card **one position to the left** (e.g., position 6 → 5), while the right Blue card remains.  

2. **K2 (Green):**  
   - **Split (one in each half):** Move the right Green card **two positions to the left** (e.g., from position 6 → 4), while the left Green card remains.  
   - **BOTH_LEFT:** Move both Green cards **one position to the right** (e.g., positions 1→2, 2→3).  
   - **BOTH_RIGHT:** Move the right Green card **one position to the left** (e.g., position 6 → 5), while the left Green card remains.  

3. **K3 (Red):**  
   - **BOTH_LEFT:** Shift both Red cards **one position to the right** (e.g., positions 1→2, 2→3).  
   - **BOTH_RIGHT:** Move the right Red card **to the first position**, while the left Red card remains.  
   - **Split (one in each half):** Move the right Red card **to the end** (position 6), while the left Red card remains.  

**Applicability:**  
- These rules apply to the observed trajectory (H11) and match the observed state transitions.  
- **Unresolved Cases:**  
  - For K1 and K2, the behavior in **BOTH_RIGHT** scenarios (e.g., K1: positions 4 and 6 → 4 and 6) is inconsistent with the proposed rules.  
  - For K3, the **BOTH_RIGHT** rule (positions 4 and 6 → 1 and 4) may involve a swap or specific targeting, which is not fully clarified by the data.  

**Evidence:**  
- Trajectory H11 shows consistent patterns for K3 in **BOTH_LEFT** and **Split** cases.  
- K1 and K2 rules are inferred from split and both-left scenarios.  
- The terminal reward of 0 indicates the goal was not achieved, but the rules are validated by intermediate steps.  

**Note:** This skill is based on the provided trajectory and may require further testing in other scenarios.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
## Skill: Rearrangement Rules for Keys Based on Trajectory H12

### Supported Rules
1. **K1 (Blue, B):**
   - **BOTH_RIGHT:** Swaps the leftmost B (position 4) with position 3 and the rightmost B (position 6) with position 5.  
     *Example:* Initial B positions 4 and 6 → After K1, B68 moves to 3, B4 to 5.
   - **SPLIT:** Moves one B to the left half (position 3) and the other remains in the right half (position 5).  
     *Example:* After K1, B68 (originally at 4) moves to 3, B4 (originally at 6) moves to 5.

2. **K3 (Red, R):**
   - **BOTH_LEFT:** Swaps the two R cards in the left half (positions 1–3).  
     *Example:* R36 (position 2) and R90 (position 3) swapped to achieve goal state.
   - **SPLIT:** Moves the right R to position 6 and swaps position 5 with position 4.  
     *Example:* R36 (position 4) moves to 6, B4 (position 5) moves to 4.

3. **K2 (Green, G):**
   - **SPLIT:** Swaps the right G (position 5) with position 6 and swaps position 3 with position 6.  
     *Example:* G36 (position 5) remains, but B68 (position 3) moves to 6, R36 moves to 3.

### Applicability
- These rules are derived from trajectory H12 and apply to the observed states.  
- Unresolved cases:  
  - **K1 BOTH_LEFT:** No evidence provided.  
  - **K2 BOTH_LEFT/BOTH_RIGHT:** No observed examples.  
  - **K3 BOTH_RIGHT:** Not tested in this trajectory.

### Observations
- The terminal reward (1) confirms the goal state was achieved via K3’s BOTH_LEFT rule.  
- Failed steps (e.g., K3 pressing when both R are in the left) may still contain valid intermediate actions.  
- The rules assume consistent behavior for the same key and case in this instance.
```
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
## Skill: Rearrangement Rules for Keys Based on Trajectory H13

### Supported Rules
1. **Key K2 (Color G):**
   - **Case: SPLIT (cards in positions 1 and 4):** Swaps the two G cards with the cards in positions 3 and 6.  
     *Example:* In step 1, G75 (pos1) and G54 (pos4) remain in their positions, but B23 (pos6) moves to pos3, and R60 (pos3) moves to pos6.  
   - **Case: BOTH_RIGHT (cards in positions 5 and 6):** Swaps the right G card (pos6) with the card in position 1.  
     *Example:* In step 4, G54 (pos6) moves to pos1, while R82 (pos1) moves to pos5.  

2. **Key K3 (Color R):**
   - **Case: BOTH_RIGHT (cards in positions 5 and 6):** Moves the right R card (pos6) to position 1.  
     *Example:* In step 2, R60 (pos6) moves to pos1, while R82 (pos5) stays.  
   - **Case: SPLIT (cards in positions 1 and 5):** Moves the right R card (pos5) to position 4.  
     *Example:* In step 3, R82 (pos5) moves to pos4, while G75 (pos6) moves to pos6.  
   - **Case: BOTH_LEFT (cards in positions 2 and 3):** No visible change (no tested cases yet).  

### Unresolved Cases
- **K3 in BOTH_LEFT (tested once with no change):** Unclear if this is a no-op or requires further steps.  
- **K2 in BOTH_LEFT (untested):** No observed examples to infer rules.  

### Observations
- The rules are inferred from observed state transitions in trajectory H13.  
- Some cases (e.g., K2 in BOTH_LEFT) lack evidence and remain untested.  
- The terminal reward (0) indicates the goal was not reached within the budget, but individual steps may still be correct.  
```
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
- **K3 (R) in SPLIT**: Move the right R card left by one position.  
  *Example:* In step 1 (positions 3 and 5 → after positions 3 and 4), R74 moves from position 5 to 4. In step 4 (positions 2 and 6 → after positions 2 and 5), R74 moves from 6 to 5.  
- **K2 (G) in BOTH_LEFT**: Move the left G card to the end.  
  *Example:* In step 2 (positions 1 and 2 → after positions 1 and 6), G65 moves from position 1 to 6.  
- **K1 (B) in BOTH_RIGHT**: Move both B cards left by one position.  
  *Example:* In step 3 (positions 4 and 5 → after positions 3 and 4), B6 and B12 shift left by one.  
- **K1 (B) in SPLIT**: Move the left B card left by one position.  
  *Example:* In step 6 (positions 4 and 6 → after positions 3 and 6), B6 moves from 4 to 3.  

**Unresolved Cases:**  
- **K1 (B) in SPLIT**: The rule for when the left B is already in the left half (e.g., step 5) is unclear. The B card at position 3 remains unchanged, suggesting no action or an alternative pattern.  
- **K2 (G) in SPLIT**: No observed examples for K2 in SPLIT, so rules cannot be inferred.  
- **K3 (R) in BOTH_LEFT/BOTH_RIGHT**: No observed examples for K3 in these cases, so rules are untested.  

**Evidence:**  
- Trajectory H14 (steps 1–6) provides direct observations for K1, K2, and K3 in specific cases.  
- The terminal reward of 0 indicates the goal was not achieved, but individual steps (e.g., K3 swapping R cards) are valid.  

**Conclusion:**  
The rules above are supported by the observed steps, but other cases remain untested. Future tasks should prioritize scenarios where these rules apply and test edge cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Keys Based on Trajectory H15

**Supported Rules:**
- **K1 (Blue):**  
  - *BOTH_LEFT (both blue cards in positions 1–3):* Swaps the two blue cards with the two green cards in the right half (positions 4–6), resulting in a **SPLIT** (one blue card in the first half, one in the second).  
  - *Example:* Initial blue positions [2, 3] → After K1, blue positions [3, 4].  

- **K2 (Green):**  
  - *BOTH_LEFT (both green cards in positions 1–3):* Moves the two green cards to the front (positions 1–2).  
  - *SPLIT (one green card in first half, one in second):* Moves the green card from the second half to the first half.  
  - *Example:* Initial green positions [2, 6] → After K2, green positions [2, 3].  

- **K3 (Red):**  
  - *BOTH_RIGHT (both red cards in positions 4–6):* Moves one red card to the front (position 1), leaving the other in the second half.  
  - *Example:* Initial red positions [4, 6] → After K3, red positions [1, 4].  

**Unresolved Cases:**  
- **K1 (Blue):** Rules for *SPLIT* (one blue card in each half) or *BOTH_RIGHT* (both in positions 4–6) are not tested in this trajectory.  
- **K2 (Green):** Rules for *BOTH_RIGHT* (both green cards in positions 4–6) or *SPLIT* (other configurations) are unconfirmed.  
- **K3 (Red):** Rules for *SPLIT* (one red card in each half) or *BOTH_LEFT* (both in positions 1–3) are not tested.  

**Observations:**  
- The trajectory confirms that K1, K2, and K3 follow distinct rearrangement patterns based on the initial positions of their respective colors.  
- The terminal reward (1) indicates the goal state was achieved through these rules.  
- Untested scenarios (e.g., *BOTH_RIGHT* for K1 or *SPLIT* for K2) may require further validation.  

**Citation:** Trajectory H15 demonstrates these rules in steps 1–4, with the final state matching the goal.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **Key K1 (Color B):**
   - **Case: BOTH_RIGHT**  
     When both B cards are in positions 4–6 (right half), pressing K1 swaps the two B cards with the first two cards in the left half (positions 1–2).  
     *Example:* In step 2, B cards at positions 3 (left) and 6 (right) → after swap, B cards move to positions 3 and 5 (split case).  
   - **Case: SPLIT**  
     When B cards are in split positions (one in left, one in right), pressing K1 swaps the non-B cards in the left and right halves.  
     *Example:* In step 3, B cards at positions 4 and 6 → after swap, B cards move to positions 3 and 5.  

2. **Key K2 (Color G):**
   - **Case: SPLIT**  
     When G cards are split (one in left, one in right), pressing K2 swaps the non-G cards in the left and right halves.  
     *Example:* In step 1, G cards at positions 2 (left) and 4 (right) → after swap, non-G cards in left/right are exchanged.  

3. **Key K3 (Color R):**
   - **Case: BOTH_LEFT**  
     When R cards are in positions 1–3 (left half), pressing K3 swaps the two R cards with the non-R cards in the left half.  
     *Example:* In step 5, R cards at positions 2 and 3 → after swap, R cards move to positions 1 and 3.  

**Unresolved Cases:**  
- **BOTH_LEFT for K1 or K3:** Not observed in the trajectory.  
- **BOTH_RIGHT for K3:** Not observed in the trajectory.  
- **Split for K3:** Not observed in the trajectory.  

**Observations from Trajectory H16:**  
- The rules are consistent with the observed changes in the queue.  
- The terminal reward confirms the goal was achieved, validating the effectiveness of the rules.  

**Caveats:**  
- These rules are derived from a single trajectory and may not generalize to all scenarios.  
- Untested cases (e.g., BOTH_LEFT for K3) require further validation.  

**Applicability:**  
Use these rules when the color and position cases match the observed patterns. For untested cases, alternative explanations may exist.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
# Skill: Rearrangement Rules for Keys Based on Color Positioning

## Supported Rules

### Key K1 (Blue)
- **Case: SPLIT** (one card in first half, one in second half)  
  - **Rule**: Move the two blue cards to positions 2 and 5.  
  - **Applicability**: Observed in step 1 (initial positions 1 and 4 → after positions 2 and 5).

### Key K2 (Green)
- **Case: SPLIT** (one card in first half, one in second half)  
  - **Rule**: Swap the two green cards (second half card moves to first half, first half card moves to second half).  
  - **Applicability**: Observed in steps 2 (positions 1 and 6 → 3 and 6), step 4 (positions 2 and 6 → 3 and 6), and step 6 (positions 2 and 3 → 1 and 2).  
- **Case: BOTH_LEFT** (both cards in first half)  
  - **Rule**: Move the two green cards to the second half by swapping their positions with the second half's cards.  
  - **Applicability**: Observed in step 3 (positions 1 and 3 → 6 and 2).  
- **Case: BOTH_RIGHT** (both cards in second half)  
  - **Rule**: Move the second half card (position 6) to the first half.  
  - **Applicability**: Observed in step 6 (positions 2 and 3 → 1 and 2).

### Key K3 (Red)
- **Case: BOTH_RIGHT** (both cards in second half)  
  - **Rule**: Move the card at position 6 to position 1.  
  - **Applicability**: Observed in step 5 (positions 5 and 6 → 1 and 5).

## Unresolved Cases
- **K2 BOTH_LEFT**: The exact swapping mechanism for both cards in the first half requires further observation (e.g., if the order is preserved or reversed).  
- **K2 BOTH_RIGHT**: The rule for moving both cards in the second half is not fully tested (only one instance observed).  

## Evidence
- **Trajectory H17** confirms the rules for K1, K2, and K3 through multiple steps. The final state matches the goal, validating the rules' consistency.  
- **Untested Possibilities**: For K2, the rule for BOTH_LEFT might vary depending on the specific cards involved, but the observed steps suggest a consistent swapping pattern.  
```
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**
- **K1 (Blue):**
  - **BOTH_RIGHT:** Moves both Blue cards left by one position each (e.g., positions 4-5 → 3-4).
  - **BOTH_LEFT:** Moves both Blue cards right by one position each (e.g., positions 1-2 → 2-3).
  - **SPLIT:** Unresolved; requires further evidence.
  
- **K3 (Red):**
  - **BOTH_LEFT:** Moves both Red cards right by one position each (e.g., positions 1-2 → 2-3).
  - **BOTH_RIGHT:** Unresolved; requires further evidence.
  
- **K2 (Green):**
  - **SPLIT:** Swaps the first two cards in the queue (e.g., positions 1-2 ↔ 4-1 in step 3). This may involve moving non-Green cards to facilitate Green card positioning.

**Applicability:**
- The rules for K1 and K3 are consistent with steps 1–4 and 2. For K2, the SPLIT case in step 3 suggests swapping the first two cards, though this may be a side effect of Green card positioning.

**Unresolved Cases:**
- **K1 in SPLIT:** No observed steps for this case.
- **K3 in BOTH_RIGHT:** No observed steps for this case.
- **K2 in OTHER CASES:** Behavior not tested.

**Evidence:**
- Trajectory **H18** demonstrates K1 and K3 rules in BOTH_LEFT/BOTH_RIGHT scenarios. K2's SPLIT rule is inferred from step 3, where swapping the first two cards (B24 and B83) aligns with the goal's structure. 

**Note:** This skill is based on the provided trajectory and assumes the rules apply consistently. Alternative explanations for K2's SPLIT case (e.g., moving Green cards) remain possible.
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (B)**:
  - **BOTH_LEFT**: Swap the two B cards.
  - **BOTH_RIGHT**: Swap the two B cards.
  - **SPLIT**: Move the left B card to the right half and the right B card to the left half.

- **K2 (G)**:
  - **BOTH_LEFT**: Move the left G card to the right half and the right G card to the left half.
  - **BOTH_RIGHT**: No change observed (untested; may require further validation).
  - **SPLIT**: Untested; requires additional data.

- **K3 (R)**:
  - **BOTH_LEFT**: Swap the two R cards.
  - **BOTH_RIGHT**: Untested; requires further validation.
  - **SPLIT**: Untested; requires additional data.

## Observations from Trajectory H19
- **K1 (B)**:
  - Step 3 (BOTH_RIGHT): Swapped B cards at positions 4 and 5.
  - Step 5 (SPLIT): Moved B cards from positions 1 and 4 to positions 2 and 5.
- **K2 (G)**:
  - Step 1 (BOTH_LEFT): Moved G cards from positions 1 and 3 to positions 2 and 6.
  - Step 4 (BOTH_RIGHT): No change to G cards (positions 5 and 6 remained unchanged).
- **K3 (R)**:
  - Step 2 (BOTH_LEFT): Swapped R cards at positions 1 and 3.

## Unresolved Cases
- **K2 (G)**: The rule for **BOTH_RIGHT** is untested. The action in Step 4 did not alter the G cards, but other cards were moved, suggesting potential side effects not yet observed.
- **K1 (B)**: The **SPLIT** case in Step 5 shows movement, but the exact mechanism (e.g., position swaps or reordering) is not fully defined.
- **K3 (R)**: Rules for **BOTH_RIGHT** and **SPLIT** remain untested, as no steps in the trajectory used these cases.

## Notes
- The terminal reward of 0 indicates the goal was not achieved within the budget, despite some correct individual steps.
- The rules are provisional and based on the given trajectory. Further episodes would be needed to validate untested scenarios.
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Supported Rules:**

1. **Key K3 (Red - R):**
   - **Case: BOTH_RIGHT** (both cards in positions 4–6)  
     *Rule:* Swap the first (position 1) and last (position 6) elements of the queue.  
     *Example:* Initial queue: `["G65","G41","B12","R66","R74","B6"]` → After pressing K3: `["B6","G41","B12","R66","R74","G65"]` (swapped positions 1 and 6).

2. **Key K2 (Green - G):**
   - **Case: SPLIT** (one card in left half [1–3], one in right half [4–6])  
     *Rule:* Move the left green card to position 3, and the right green card to position 6.  
     *Example:* Step 2: Before `["B6","G41","B12","R66","R74","G65"]` (green at 2 and 6) → After pressing K2: `["B6","G41","G65","R66","R74","B12"]` (green at 3 and 6).  
     *Unresolved Case:* In Step 5, the left green card (position 4) was moved to position 1, which does not align with the SPLIT rule. This suggests an alternative rule for specific configurations, but further evidence is needed.

3. **Key K1 (Blue - B):**
   - **Case: SPLIT** (one card in left half [1–3], one in right half [4–6])  
     *Rule:* Move the left blue card to position 2, and the right blue card remains in position 6.  
     *Example:* Step 3: Before `["B6","G41","G65","R66","R74","B12"]` (blue at 1 and 6) → After pressing K1: `["R74","B6","G41","G65","R66","B12"]` (blue at 2 and 6).

**Unresolved Cases:**
- **K2 (Green) in SPLIT Case:** The rule appears inconsistent across steps. For example, in Step 5, the left green card (position 4) was moved to position 1, which does not fit the previously observed pattern. This may indicate a context-dependent rule (e.g., based on the number of prior actions or other positional factors), but further data is required to confirm.

**Observations:**
- The rules for K3 and K1 are consistent with their respective cases.  
- K2's behavior in SPLIT cases shows variability, suggesting potential additional conditions or exceptions.  
- The terminal reward (reward=1) confirms the goal was achieved within the budget, validating the sequence of actions.  

**Citations:**  
- Trajectory ID: H20, Steps 1–5.  
- Observations: Before/after states for each key press and the terminal goal.
</trajectory_skill>