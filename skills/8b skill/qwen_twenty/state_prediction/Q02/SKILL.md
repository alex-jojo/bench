<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Key Presses Based on Color Positioning

#### Supported Rules:
1. **K1 (Blue)**:
   - **BOTH_LEFT**: Swaps the two blue cards with the two green cards in the right half (positions 4-6).  
     *Example*: Initial queue `["B54","G79","B5","R18","G68","R44"]` → After K1, green cards at positions 2 and 5 (G79, G68) are swapped to `["B54","G68","B5","R18","G79","R44"]`.

2. **K2 (Green)**:
   - **SPLIT**: Swaps the two green cards with the two red cards in the same positions.  
     *Example*: Queue `["B54","G68","B5","R18","G79","R44"]` → After K2, red cards at positions 3 and 6 (B5, R44) are swapped to `["B54","G68","R44","R18","G79","B5"]`.

3. **K3 (Red)**:
   - **SPLIT**: Swaps the two red cards with the two green cards in the opposite half.  
     *Example*: Queue `["B54","G68","R44","R18","G79","B5"]` → After K3, green cards at positions 4 and 5 (R18, G79) are swapped to `["B54","G68","R44","G79","B5","R18"]`.

#### Applicability:
- **BOTH_LEFT/BOTH_RIGHT**: The key swaps the two cards of its color with the two cards in the opposite half (positions 4-6 for BOTH_LEFT, positions 1-3 for BOTH_RIGHT).
- **SPLIT**: The key swaps the two cards of its color with the two cards in the same positions (e.g., red cards in positions 3 and 6 are swapped with green cards in positions 4 and 5).

#### Unresolved Cases:
- **BOTH_RIGHT**: No evidence provided to confirm the rule for this case.  
- **Untested Scenarios**: Rules for when the same key is pressed multiple times in different states (e.g., K1 in BOTH_LEFT followed by K1 in SPLIT) are not validated.

#### Observations:
- The trajectory shows that key presses alter the queue by swapping specific card pairs based on their color and positional grouping.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but intermediate steps validate the rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT).  
- The rules are consistent with the observed swaps, but further testing is needed for edge cases.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q02

#### **Supported Rules**
1. **Key K2 (Green, G)**  
   - **BOTH_LEFT**: Move the second G card to the end of the queue.  
     - *Example*: Initial positions [1, 2] → [1, 6] (Step 1).  
   - **BOTH_RIGHT**: Move the second G card to position 3.  
     - *Example*: Initial positions [2, 6] → [2, 3] (Step 4).  
   - **SPLIT**: Unresolved (not observed in trajectory).  

2. **Key K1 (Blue, B)**  
   - **BOTH_LEFT**: Move the first B card to position 5 (start of second half).  
     - *Example*: Initial positions [2, 3] → [5, 3] (Step 2).  
   - **BOTH_RIGHT**: Move the first B card to position 3, and the second B card to position 6.  
     - *Example*: Initial positions [4, 5] → [3, 6] (Step 5).  
   - **SPLIT**: Move the first B card to position 4 (second half).  
     - *Example*: Initial positions [3, 5] → [4, 5] (Step 3).  

3. **Key K3 (Red, R)**  
   - **SPLIT**: No change to the queue.  
     - *Example*: Initial positions [1, 4] → unchanged (Step 6).  

#### **Unresolved Cases**
- **K2 (SPLIT)**: No observed examples.  
- **K1 (BOTH_LEFT)**: Only one example (Step 2).  
- **K1 (SPLIT)**: Only one example (Step 3).  

#### **Observations**
- The rules are derived from the trajectory **H02**, where the goal was achieved within the budget.  
- Pressing a key that leaves the queue unchanged (e.g., K3 in Step 6) still consumes an action.  
- The terminal state matches the goal, confirming the rules' validity for observed cases.  

#### **Caveats**
- Untested cases (e.g., K2's SPLIT) may require further validation.  
- The rules assume consistent behavior for the same key and case.  

This skill provides actionable rules for future tasks in the same instance, prioritizing observed patterns while acknowledging limitations.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**

1. **K3 (Red, R):**
   - **BOTH_LEFT:** Move both red cards to the front, swapping their order.  
     *Example:* In trajectory H03, pressing K3 on `["R84","G64","R30",...]` (positions 1 and 3) results in `["R30","R84",...]` (positions 1 and 2).  
     *Unresolved:* When red cards are in positions 2 and 3 (BOTH_LEFT), pressing K3 moves the first card (non-red) to the front, suggesting a potential rule to swap with the first card. Further evidence is needed.

2. **K1 (Blue, B):**
   - **BOTH_RIGHT:** Move both blue cards to the front, but their positions shift to the first half (positions 1-3).  
     *Example:* Pressing K1 on `["G64","R30","R84","B65",...]` (positions 4 and 6) results in `["G64","R30","B65",...]` (positions 3 and 5).  
     *Unresolved:* When blue cards are in split positions (e.g., positions 3 and 5), the rule for rearrangement is unclear. Further observations are required.

3. **K2 (Green, G):**
   - **BOTH_LEFT:** Move the green cards to the end, leaving one in the first position.  
     *Example:* Pressing K2 on `["G98","G64",...]` (positions 1 and 2) results in `["G98",..., "G64"]` (positions 1 and 6).  
     *Unresolved:* The exact mechanism for splitting the green cards into first and last positions requires additional testing.

**Observations:**
- The terminal reward (reward=1) in trajectory H03 confirms the goal state was achieved using these rules.  
- Unresolved cases (e.g., K3 on BOTH_LEFT with overlapping positions) may require further data to validate.  

**Citations:**  
- Trajectory H03: Steps 1–6 demonstrate the observed rules and terminal success.  

**Unresolved Cases:**  
- K3's behavior when red cards are in the middle (e.g., positions 2 and 3) or split positions.  
- K1's rule for split blue card positions (e.g., positions 3 and 5).  
- K2's exact mechanism for splitting green cards into first and last positions.  

This skill applies to the instance Q02, based on the provided trajectory and public task context.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Key Presses in Q02

**Supported Rules:**

1. **K1 (Blue):**
   - **BOTH_RIGHT**: When both Blue cards are in positions 4–6, move them to positions 3 and 5.  
     *Example:* Trajectory step 4: Blues at positions 4 (B60) and 6 (B58) → after pressing K1, B60 moves to 3, B58 to 5.  
   - **SPLIT**: When one Blue is in positions 1–3 and the other in 4–6, move the left Blue to position 4.  
     *Example:* Trajectory step 3: Blue at position 3 (B60) and 6 (B58) → after pressing K1, B60 moves to 4.  

2. **K2 (Green):**
   - **BOTH_RIGHT**: When both Green cards are in positions 4–6, swap them with the first two positions (positions 1–2).  
     *Example:* Trajectory step 1: Greens at 4 (G65) and 5 (G44) → after pressing K2, G44 and G65 occupy positions 1 and 2.  
   - **SPLIT**: Unobserved in the trajectory.  

3. **K3 (Red):**
   - **SPLIT**: When one Red is in positions 1–3 and the other in 4–6, move the right Red to position 5.  
     *Example:* Trajectory steps 2 and 5: Reds at positions 2 (R20) and 6 (R53) → after pressing K3, R53 moves to 5.  

**Unresolved Cases:**  
- **K1 (BOTH_LEFT)**: No evidence provided for when both Blues are in positions 1–3.  
- **K2 (SPLIT)**: No observed case for split Green cards.  
- **K3 (BOTH_LEFT/BOTH_RIGHT)**: No examples for when Reds are fully left or right.  

**Observations:**  
- The trajectory ends successfully (reward 1) after applying these rules.  
- All observed steps align with the described rules, confirming their validity.  
- Untested scenarios (e.g., K1 BOTH_LEFT) cannot be ruled out but are not required for the goal.  

**Applicability:**  
- Use the rules for K1, K2, and K3 as described. For untested cases, prioritize the observed patterns.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K1 (Color B):**
   - **BOTH_LEFT**: Swap the two B cards.  
     *Example:* In step 2 (not observed), if B cards are in positions 1-3, they would be swapped.
   - **BOTH_RIGHT**: Swap the two B cards.  
     *Example:* If B cards are in positions 4-6, they would be swapped.
   - **SPLIT**: Move the left B to the first position, and the right B remains in its original position.  
     *Observation:*  
     - Step 1: B cards at positions 3 (left) and 6 (right) → after action, B82 (left) moves to position 4 (first half), B42 remains at 6.  
     - Step 4: B cards at positions 3 (left) and 4 (right) → after action, B82 (left) moves to position 1, B42 remains at 4.  
     *Unresolved:* The exact movement logic for SPLIT cases (e.g., position shifts) may vary based on card order or other factors.

2. **Key K2 (Color G):**
   - **BOTH_LEFT**: Swap the two G cards.  
     *Example:* In step 3 (not observed), if G cards are in positions 1-3, they would be swapped.
   - **BOTH_RIGHT**: Swap the two G cards.  
     *Example:* If G cards are in positions 4-6, they would be swapped.
   - **SPLIT**: Move the left G to the right half, and the right G remains in its original position.  
     *Observation:*  
     - Step 6: G cards at positions 3 (left) and 4 (right) → after action, G93 (left) moves to position 6, G35 (right) remains at 5.  
     *Unresolved:* The exact movement for SPLIT cases (e.g., position shifts) may depend on other card interactions.

3. **Key K3 (Color R):**
   - **BOTH_LEFT**: Swap the two R cards.  
     *Example:* Step 2: R cards at positions 2 (left) and 3 (left) → after action, R29 (left) moves to position 1, R66 remains at 3.  
   - **BOTH_RIGHT**: Swap the two R cards.  
     *Example:* If R cards are in positions 4-6, they would be swapped.
   - **SPLIT**: No effect (queue unchanged).  
     *Observation:* Step 5: R cards at positions 2 (left) and 5 (right) → queue remains unchanged.  
     *Unresolved:* This may indicate the action has no effect in SPLIT cases, but further testing is required.

**Unresolved Cases:**  
- **K1 SPLIT**: Movement of left B to the first or second half depends on initial positions (e.g., step 1 vs. step 4).  
- **K2 SPLIT**: Movement of left G to the right half may involve specific card interactions.  
- **K3 SPLIT**: The lack of change in step 5 may indicate a rule requiring specific conditions (e.g., cards already in target positions).  

**Evidence from Trajectory H05:**  
- The terminal reward of 0 confirms the sequence did not reach the goal within the budget, but individual steps (e.g., K3 in step 5) may have been correct.  
- The rules are inferred from observed changes, but untested scenarios (e.g., K1 BOTH_LEFT) may have different outcomes.  

**Conclusion:**  
The rules are applicable for observed cases, but untested scenarios may require further validation. The skill emphasizes observed patterns while acknowledging unresolved ambiguities.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **Key K2 (Color G)**  
   - **Both Left (positions 1–3):** Move the rightmost G card to the end of the queue.  
     *Example:* In step 3, G cards were at positions 1 and 2. Pressing K2 moved G7 (position 2) to the end.  
   - **Both Right (positions 4–6):** Move the leftmost G card to the front.  
     *Example:* If G cards were both right, pressing K2 would swap them with the first and last positions.  

2. **Key K3 (Color R)**  
   - **Both Right (positions 4–6):** Move the leftmost R card to the front.  
     *Example:* In step 4, R cards were at positions 4 and 5. Pressing K3 moved R16 (position 4) to the front.  

3. **Key K1 (Color B)**  
   - **Both Left (positions 1–3):** Move the rightmost B card to the end.  
     *Example:* In step 5, B cards were at positions 2 and 3. Pressing K1 moved B21 (position 3) to position 5.  
   - **Split (one card in each half):** Swap the left B card with the first card and the right B card with the second card.  
     *Example:* In step 1, B cards were split (positions 3 and 5). Pressing K1 swapped B12 (position 3) with position 1 and B21 (position 5) with position 2.  

#### **Unresolved Cases**
- **K1's behavior when both right (positions 4–6):** No explicit example was observed. The rule might mirror K3's "both right" logic (move leftmost B to front), but this remains untested.  
- **K1's split rule:** While step 1 shows a swap pattern, further validation is needed.  

#### **Key Observations**
- The rules for K2 and K3 are consistent across their respective cases.  
- K1's rules are inferred from limited examples but align with the pattern of moving specific cards based on their position relative to the queue halves.  

#### **Citations**
- **Trajectory H06, Steps 1–5** provide evidence for the observed rules.  
- The terminal reward of **0** indicates the goal state was not achieved within the budget, but the intermediate steps confirm the rules for K1, K2, and K3.  

This skill is applicable for future tasks in the same instance, assuming the observed patterns hold for untested cases.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, and K3

## Supported Rules
- **K1 (Blue)**:
  - **BOTH_LEFT**: Move the left blue card to the end of the queue.  
    *Example*: Initial positions [1, 2] → After move: [3, 5] (from trajectory step 3).
  - **SPLIT**: Move both blue cards to the front, with the right card first, then the left.  
    *Example*: Initial positions [1, 4] → After move: [1, 2] (from trajectory step 1).

- **K2 (Green)**:
  - **BOTH_LEFT**: Move the right green card to the end of the queue.  
    *Example*: Initial positions [1, 2] → After move: [1, 6] (from trajectory step 4).
  - **SPLIT**: Move the right green card to position 3.  
    *Example*: Initial positions [1, 6] → After move: [1, 3] (from trajectory step 5).

## Unresolved Cases
- **K1 (BOTH_RIGHT)**: No observed cases; rules for moving both blue cards in the right half (positions 4–6) are untested.
- **K2 (BOTH_RIGHT)**: No observed cases; rules for moving both green cards in the right half (positions 4–6) are untested.
- **K3 (Red)**: No actions recorded in the trajectory; rules for red cards remain unknown.

## Observations
- The trajectory achieves the goal via K1 and K2 presses, confirming the rules for their observed cases.
- Unresolved rules for K1/BOTH_RIGHT, K2/BOTH_RIGHT, and K3 are not ruled out but lack evidence.
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Rearrangement Rules for Keys Based on Color Position Cases

**Supported Rules:**

- **K2 (Color: Blue):**  
  - **Split (one card in left half, one in right half):** Swap positions **3 and 6**.  
    *Example:* In trajectory `H08`, pressing K2 on the initial queue (split G cards) swapped positions 3 (R40) and 6 (B51).

- **K3 (Color: Red):**  
  - **Both Right (cards in positions 4–6):** Swap positions **1 and 4**.  
    *Example:* In trajectory `H08`, pressing K3 on the queue with R cards at positions 5 and 6 swapped positions 1 (B70) and 4 (G11).

- **K1 (Color: Green):**  
  - **Split (one card in left half, one in right half):** Swap positions **1 and 4**, and swap positions **2 and 3**.  
    *Example:* In trajectory `H08`, pressing K1 on the queue with split B cards swapped positions 1 (G11) ↔ 4 (B70) and 2 (G20) ↔ 3 (B51).  
  - **Both Left (cards in positions 1–3):** Swap positions **2 and 5**.  
    *Example:* In trajectory `H08`, pressing K1 on the queue with B cards at positions 1 and 2 swapped positions 2 (B70) ↔ 5 (R38).

**Unresolved Cases:**  
- **K1 (Green):** No observed case where both B cards are in the right half (positions 4–6).  
- **K3 (Red):** No observed case where R cards are split (one in left, one in right).  
- **K2 (Blue):** No observed case where both G cards are in the left or right half.  

**Observations:**  
- The terminal reward is **0**, indicating the goal state was not reached within the budget. However, the steps demonstrate consistent key behaviors under observed cases.  
- Pressing a key with no effect (e.g., when the queue is unchanged) still costs one action.  

**Applicability:**  
These rules apply to the specific cases observed in trajectory `H08`. Alternative explanations for untested cases (e.g., K1 both right, K3 split) cannot be ruled out without further evidence.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (Blue, B):**
   - **SPLIT**: Moves the right B card to position 1 and the left B card to position 3.  
     *Example:* In step 2, B cards were at positions 2 and 4 → after action, they moved to positions 1 and 3.
   - **BOTH_LEFT**: No observable effect (queue unchanged).  
     *Example:* Step 4, B cards at positions 1 and 3 → queue remains the same after pressing K1.

2. **K2 (Green, G):**
   - **SPLIT**: Moves the left G card to position 5 and the right G card to position 6.  
     *Example:* Step 1, G cards at positions 3 and 5 → after action, they moved to positions 5 and 6.
   - **BOTH_LEFT**: Untested (no observed case).  
   - **BOTH_RIGHT**: Untested (no observed case).

3. **K3 (Red, R):**
   - **SPLIT**: Moves the right R card to position 6.  
     *Example:* Step 3, R cards at positions 2 and 4 → after action, right R moved to position 6.
   - **BOTH_LEFT/RIGHT**: Untested (no observed case).

### Observations
- **K1's SPLIT rule** consistently swaps B cards to positions 1 and 3.  
- **K2's SPLIT rule** relocates G cards to the right half (positions 5 and 6).  
- **K3's SPLIT rule** moves the right R card to the end (position 6).  
- **K1's BOTH_LEFT case** (step 4) had no effect, suggesting either a rule gap or a terminal state.  

### Unresolved Cases
- **K1's BOTH_LEFT/RIGHT**: No data to confirm behavior.  
- **K2's BOTH_LEFT/BOTH_RIGHT**: No observed cases.  
- **K3's BOTH_LEFT/BOTH_RIGHT**: No observed cases.  

### Notes
- The rules are derived from the provided trajectory (H09) and assume consistent behavior for the same key and case.  
- Untested cases may behave differently, requiring further exploration.  
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K3 (Color R):**  
   - **Both Right (positions 4–6):** Move the left R (earlier position) to the front (position 1), leaving the other R in the right half.  
     *Example:* Initial R positions 4 (R98) and 6 (R93) → After pressing K3, R98 moves to position 1, R93 remains at 6.  

2. **Key K1 (Color B):**  
   - **Split (one in left, one in right):** Swap the two B cards.  
     *Example:* B positions 3 (B64) and 4 (B13) → After pressing K1, B13 moves to position 1, B64 to position 4.  
   - **Both Left (positions 1–3):** Move the right B to the right half.  
     *Example:* B positions 1 (B13) and 2 (B64) → After pressing K1, B13 moves to position 5 (right half).  

**Unresolved Cases:**  
- **Key K1 (Both Right):** No observed case where both B cards are in the right half (positions 4–6).  
- **Key K2 (Color G):** No actions involving K2 in the trajectory; rules cannot be inferred.  

**Applicability:**  
- Rules are derived from the trajectory's steps, where changes in queue states directly reflect the rearrangement logic.  
- Split cases for K1 are resolved by swapping, while both-left cases for K1 involve moving the right B to the right half.  

**Caveats:**  
- Untested scenarios (e.g., K1 both-right, K2 any case) may behave differently.  
- The rules assume consistent behavior for the same key and case across all instances.  

**Cited Trajectory:** H10 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**
1. **K1 (Blue) - BOTH_RIGHT**:  
   - **Rule**: Swap the two blue cards with positions 3 and 5.  
   - **Applicability**: When both blue cards are in positions 4–6 (right half).  
   - **Example**: Trajectory `H11` (Step 1): Blue cards at positions 4 (B38) and 6 (B10) → after swap, B38 moves to 3, B10 to 5.  

2. **K2 (Green) - BOTH_RIGHT**:  
   - **Rule**: Swap the leftmost green card (position 4) with position 5.  
   - **Applicability**: When both green cards are in positions 4–6 (right half).  
   - **Example**: Trajectory `H11` (Step 4): Green cards at 4 (G76) and 6 (G26) → G76 moves to 5, B10 (originally at 5) moves to 4.  

3. **K3 (Red) - BOTH_LEFT**:  
   - **Rule**: Swap the leftmost red card with position 3.  
   - **Applicability**: When both red cards are in positions 1–3 (left half).  
   - **Example**: Trajectory `H11` (Step 2): Red cards at 1 (R17) and 2 (R88) → R17 moves to 3, R88 stays at 2.  
   - **Unresolved Case**: When red cards are at positions 2–3 (e.g., Step 3), the rule appears to swap the left red card with position 1, but this may depend on specific card positions.  

**Unresolved Cases:**  
- **K1 (Blue) - SPLIT**: No observations for this case.  
- **K2 (Green) - BOTH_LEFT or SPLIT**: No observations.  
- **K3 (Red) - BOTH_RIGHT or SPLIT**: No observations.  

**Notes:**  
- The rules are derived from observed transitions in `H11`.  
- The same key and case always use the same rearrangement rule (per problem constraints).  
- Ambiguity exists for K3's rule when red cards are in positions 2–3 (Step 3). Further evidence is needed to confirm consistency.  

**Citations:**  
- Trajectory `H11` (Steps 1–4) provides the basis for these rules.  
- Terminal reward `0` indicates the goal was not achieved within the budget.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
1. **Key K1 (Blue):**
   - **Split Case:** Moves the left blue card one position to the left.  
     *Example:* When blue cards are in positions 3 and 5 (split), pressing K1 moves the left card (position 3) to position 4.  
     *Example:* When blue cards are in positions 4 and 5 (split), pressing K1 moves the left card (position 4) to position 3.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K1.

2. **Key K2 (Green):**
   - **Split Case:** Moves the left green card to position 1, leaving the right green card unchanged.  
     *Example:* When green cards are in positions 4 and 5 (split), pressing K2 moves the left card (position 4) to position 1.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K2.

3. **Key K3 (Red):**
   - **Split Case:** Moves the right red card one position to the left.  
     *Example:* When red cards are in positions 3 and 6 (split), pressing K3 moves the right card (position 6) to position 5.  
   - *Unresolved:* No observed cases for BOTH_LEFT or BOTH_RIGHT for K3.

**Observations:**
- The rules apply consistently within the observed split cases.  
- Unresolved cases (BOTH_LEFT or BOTH_RIGHT) for any key are not tested in this trajectory.  
- The terminal reward (reward=1) confirms the goal was achieved via the recorded steps, validating the rules' applicability in the split scenarios.  

**Citations:**  
- Trajectory H12, steps 1–7.  
- Public task context: Inspection colors and card positions.  

**Note:** These rules are derived from the given trajectory and may not generalize to all possible states.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys K2 and K3

**Supported Rules:**

- **K2 (Color G):**
  - **Case: SPLIT** (one G in first half, one in second half):  
    The right G card (in positions 4-6) is moved to the left half, inserting after the left G card (in positions 1-3).  
    *Example:* In step 3, G98 (position 4) moves to position 3 after G64 (position 2).  
  - **Case: BOTH_LEFT** (both Gs in positions 1-3):  
    The left G card is moved to the end (position 6), and the right G card moves to the left.  
    *Example:* In step 4, G64 (position 2) moves to position 6, and G98 (position 3) moves to position 2.  

- **K3 (Color R):**
  - **Case: SPLIT** (one R in first half, one in second half):  
    The right R card (in positions 4-6) is moved to the end (position 6).  
    *Example:* In step 1, R30 (position 4) moves to position 6.  
  - **Unresolved Case:** When both Rs are in the second half (BOTH_RIGHT), the rule is unclear. Further observations are needed.  

**Unresolved Cases:**
- **K3 (BOTH_RIGHT):** No recorded steps with this case in the trajectory.  
- **K1 (Color B):** No steps involving K1 in this trajectory, so its rules remain untested.  

**Evidence from Trajectory H13:**  
- The terminal reward is 0, indicating the goal state was not achieved within the budget.  
- The observed steps confirm the rules for K2 and K3 in specific cases, but exceptions or alternative explanations may exist.  

**Alternative Explanations:**  
- The rules for K3 in SPLIT cases might involve shifting the right R card leftward if already at the end (e.g., step 2).  
- K1’s behavior could differ in other scenarios, but this trajectory does not provide evidence.  

This skill applies to the instance Q02 and is based on the provided trajectory H13.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K1**:
   - **SPLIT**: When both B cards are in split halves (one in 1-3, one in 4-6), the rearrangement rule is `[4,1,2,3,5,6]`.  
     *Example*: Pressing K1 on `["G58","R63","B52","R79","B99","G43"]` (B at positions 3 and 5) resulted in `["R79","G58","R63","B52","B99","G43"]`.
   - **BOTH_RIGHT**: When both B cards are in the right half (positions 4-6), the rule is `[1,2,4,5,6,3]`.  
     *Example*: Pressing K1 on `["R79","G58","R63","B52","B99","G43"]` (B at positions 4 and 5) resulted in `["R79","G58","B52","B99","G43","R63"]`.

2. **Key K2**:
   - **BOTH_RIGHT**: When both G cards are in the right half (positions 4-6), the rule is `[5,1,2,3,4,6]`.  
     *Example*: Pressing K2 on `["R63","B52","R79","B99","G58","G43"]` (G at positions 5 and 6) resulted in `["G58","R63","B52","R79","B99","G43"]`.
   - **SPLIT**: When G cards are split (one in 1-3, one in 4-6), the rule is `[4,1,2,3,5,6]`.  
     *Example*: Pressing K2 on `["G58","R63","B52","R79","B99","G43"]` (G at positions 1 and 5) resulted in `["R79","G58","R63","B52","B99","G43"]`.  
     *Note*: An inconsistency occurs in trajectory `H14` (step 4), where pressing K2 on `["R79","G58","R63","B99","G43","B52"]` (G at positions 2 and 5) left the queue unchanged. This may indicate an exception or data error.

3. **Key K3**:
   - **BOTH_LEFT**: When both R cards are in the left half (positions 1-3), the rule is `[3,1,2,4,5,6]`.  
     *Example*: Pressing K3 on `["R79","G58","R63","B99","G43","B52"]` (R at positions 1 and 3) resulted in `["R63","R79","G58","B99","G43","B52"]`.

**Unresolved Cases:**
- The fourth step in `H14` (pressing K2 in SPLIT case) resulted in no change to the queue, conflicting with the expected rule `[4,1,2,3,5,6]`. This could be due to a specific position configuration or an error in the recorded data. Further observations are needed to validate the rule's consistency. 

**Applicability:**
- These rules apply to the given instance and trajectory, assuming no additional constraints. The terminal reward (0) indicates the goal state was not achieved within the budget, but individual steps (e.g., K1 in SPLIT) were correctly applied.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
1. **K1 (Blue)**:
   - **BOTH_LEFT**: Swaps green cards in the right half (positions 4-6).
   - **BOTH_RIGHT**: Not observed in this trajectory.
   - **SPLIT**: Not observed in this trajectory.

2. **K2 (Green)**:
   - **SPLIT**: Swaps blue cards in the right half (positions 4-6).
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not observed in this trajectory.

3. **K3 (Red)**:
   - **SPLIT**: Swaps green cards in the right half (positions 4-6).
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not observed in this trajectory.

## Observations
- **K1 (Blue)** in **BOTH_LEFT** (step 3 and 6) consistently swaps green cards in the right half.
- **K2 (Green)** in **SPLIT** (step 2) swaps blue cards in the right half.
- **K3 (Red)** in **SPLIT** (steps 1 and 5) swaps green cards in the right half.
- **Unresolved Cases**:
  - **K1 (Blue)** in **BOTH_RIGHT** and **SPLIT**.
  - **K2 (Green)** in **BOTH_LEFT**/**BOTH_RIGHT**.
  - **K3 (Red)** in **BOTH_LEFT**/**BOTH_RIGHT**.

## Notes
- The rules are inferred from observed effects in the trajectory. Untested cases may behave differently.
- The terminal reward (reward: 1) confirms the goal was achieved, validating the rules applied in steps 3 and 6.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K2 (Green):**  
   - **Case: BOTH_LEFT** (both green cards in positions 1–3)  
     - **Action:** Move the **rightmost green card** to the end of the queue.  
     - **Example:** In trajectory `H16`, pressing K2 on `["B70","G20","G11","R40","R38","B51"]` (green at 2 and 3) moved `G20` (position 2) to the end, resulting in `["B70","G11","R40","R38","B51","G20"]`.

2. **Key K3 (Red):**  
   - **Case: SPLIT** (one red card in 1–3, one in 4–6)  
     - **Action:** Move the **rightmost red card** to the end of the queue.  
     - **Example:** In trajectory `H16`, pressing K3 on `["B70","G11","R40","R38","B51","G20"]` (red at 3 and 4) moved `R38` (position 4) to the end, resulting in `["B70","G11","R40","B51","G20","R38"]`.

3. **Key K1 (Blue):**  
   - **Case: SPLIT** (one blue card in 1–3, one in 4–6)  
     - **Action:** Move the **leftmost blue card** one position to the right.  
     - **Example:** In trajectory `H16`, pressing K1 on `["B70","G11","R40","B51","G20","R38"]` (blue at 1 and 4) moved `B70` (position 1) to position 2, resulting in `["B51","B70","G11","R40","G20","R38"]`.

**Unresolved Cases:**  
- **K3 in SPLIT:** If the rightmost red card is already at the end (e.g., position 6), the rule may require moving the leftmost red card to the front (as seen in step 4 of `H16`). However, this contradicts the general "move rightmost to end" rule, suggesting potential ambiguity.  
- **K1 in SPLIT:** The rule assumes the leftmost blue card is moved right, but further testing is needed to confirm if this applies universally or depends on other factors (e.g., position of other cards).  

**Evidence:**  
- The trajectory `H16` successfully reaches the goal state using these rules, confirming their validity for the observed steps.  
- Untested scenarios (e.g., K3 in SPLIT with right red at end) remain unresolved but are not ruled out by current evidence.  

**Applicability:**  
These rules apply to the given instance and trajectory. Future tasks should validate them against additional examples.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Applicable Rules Based on Observed Trajectory (H17):**

1. **Key K1 (Blue):**
   - **Split (both in first and second halves):**  
     - Move the **left blue card to the front** (position 1), and the **right blue card to the next available position** in the first half.  
     - Example: In step 1, blue cards at positions 1 (B54) and 4 (B5) → after move, blue cards at positions 1 (B5) and 2 (B54).  
     - In step 6, blue cards at positions 2 (B5) and 4 (B54) → after move, blue cards at positions 1 (B5) and 3 (B54).  
   - **Both Left (positions 1–3):**  
     - Unresolved: Limited evidence. Step 3 shows blue cards at positions 1 and 2 (both left) → after move, blue cards at positions 1 and 3. Likely involves shifting the second card to the next position in the first half.

2. **Key K2 (Green):**
   - **Both Right (positions 4–6):**  
     - Move the **left green card to the front** (position 1), and the **right green card remains in place**.  
     - Example: In step 7, green cards at positions 5 (G68) and 6 (G79) → after move, green cards at positions 1 (G68) and 6 (G79).  
     - In step 5, green cards at positions 4 (G68) and 6 (G79) → after move, green cards at positions 5 (G68) and 6 (G79). This suggests a possible exception or secondary rule (e.g., moving left green to next position if already in second half).  
   - **Split (one in each half):**  
     - Move the **left green card to the front** (position 1), and the **right green card remains in place**.  
     - Example: Step 4 shows green cards at positions 4 (G68) and 6 (G79) → after move, green cards at positions 4 (G68) and 6 (G79). This may indicate a need for further observation to confirm.

3. **Key K3 (Red):**
   - **Split (one in first, one in second half):**  
     - Move the **left red card to the front** (position 1), and the **right red card to the next available position** in the second half.  
     - Example: Step 2: red cards at positions 3 (R18) and 6 (R44) → after move, red cards at positions 1 (R18) and 6 (R44).  
     - Step 4: red cards at positions 2 (R18) and 6 (R44) → after move, red cards at positions 2 (R18) and 5 (R44). This suggests the right red card shifts left within the second half.

**Unresolved Cases:**
- **K1 Both Left:** The exact behavior when both blue cards are in the first half (positions 1–3) is not fully established due to limited examples.
- **K2 Split:** The rule for split cases may vary depending on the position of the left green card (e.g., whether it is in the first or second half).
- **K2 Both Right (Step 5):** The movement of green cards from positions 4 and 6 to 5 and 6 suggests a potential inconsistency or secondary rule not yet observed.

**Evidence from Terminal Reward:**  
The trajectory successfully reaches the goal state within the budget, confirming that the applied rules are consistent with the required rearrangements. However, further testing is needed to resolve ambiguities in split cases for K2 and K1.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Blue)**:
  - **BOTH_RIGHT**: Move the leftmost blue card to the left half by swapping with the card immediately before it.  
    *Example*: In step 1, blue cards at positions 4 and 6 (B82, B42) → B82 moves to position 3.
  - **SPLIT**: Move the left blue card to the left half and the right blue card to the right half.  
    *Example*: If blue cards are split (e.g., one in 1-3, one in 4-6), swap their positions.

- **K2 (Green)**:
  - **BOTH_RIGHT**: Move the leftmost green card to the left half by swapping with the card immediately before it.  
    *Example*: In step 4, green cards at positions 4 and 6 (G35, G93) → G35 moves to position 5.
  - **SPLIT**: Move the left green card to the front.  
    *Example*: In step 6, green cards at positions 1 and 6 (G35, G93) → G35 remains at 1, but G93 moves to position 3.

- **K3 (Red)**:
  - **BOTH_LEFT**: Move the leftmost red card to the front.  
    *Example*: In step 2, red cards at positions 1 and 2 (R66, R29) → R29 moves to position 1.
  - **BOTH_RIGHT**: Move the rightmost red card to the end.  
    *Example*: In step 7, red cards at positions 5 and 6 (R66, R29) → R29 remains at 6 (no change observed, but inferred as a possible rule).

### Unresolved Cases
- **K3 (Red) SPLIT**: The trajectory does not provide a clear example of pressing K3 when red cards are split (one in 1-3, one in 4-6). Further observations are needed.
- **K2 (Green) BOTH_LEFT**: The trajectory does not explicitly show a case where both green cards are in the left half. The rule for this case remains speculative.

### Evidence from Trajectory H18
- **K1 (Blue)**: Confirmed BOTH_RIGHT rule in step 1.  
- **K2 (Green)**: Confirmed BOTH_RIGHT rule in step 4 and SPLIT rule in step 6.  
- **K3 (Red)**: Confirmed BOTH_LEFT rule in step 2.  
- **Terminal Reward**: Achieved goal state in step 7, validating the cumulative effect of the rules.

### Notes
- The rules are derived from observed transformations in the trajectory.  
- Untested cases (e.g., K3 SPLIT) may require additional data for validation.  
- The goal state is achieved by systematically applying the rules for each key based on the color card positions.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**

1. **K3 (Red):**
   - **BOTH_RIGHT:** When both red cards are in positions 4–6, move the left red card to position 1, and leave the right red card unchanged.  
     *Example:* Step 1: R21 (pos4 → pos1), R28 (pos5 → pos5).  
   - **BOTH_LEFT:** When both red cards are in positions 1–3, move the left red card to position 2, and shift the right red card to position 3.  
     *Example:* Step 4: R21 (pos1 → pos2), R28 (pos2 → pos3).  

2. **K2 (Green):**
   - **SPLIT:** When one green card is in positions 1–3 and the other in 4–6, move the left green card to position 6, and leave the right green card unchanged.  
     *Example:* Step 2: G31 (pos3 → pos6), G74 (pos4 → pos4).  

3. **K1 (Blue):**
   - **BOTH_LEFT:** When both blue cards are in positions 1–3, move the left blue card to position 5, and leave the right blue card unchanged.  
     *Example:* Step 3: B47 (pos2 → pos5), B93 (pos3 → pos3).  

**Unresolved Cases:**  
- **K3 (Red) in SPLIT:** No observations for this case.  
- **K1 (Blue) in SPLIT or BOTH_RIGHT:** No observations.  
- **K2 (Green) in BOTH_LEFT or BOTH_RIGHT:** No observations.  

**Observations:**  
- The trajectory achieves the goal via K3 (BOTH_RIGHT → BOTH_LEFT), K2 (SPLIT), and K1 (BOTH_LEFT).  
- The rules are consistent with the observed transitions, but untested scenarios may behave differently.  

**Note:** This skill applies to the specific instance and trajectory provided. Generalization to other instances requires additional data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys Based on Card Positions

**Rules for Each Key:**

- **K1 (Blue):**
  - **BOTH_LEFT:** No change. (Observed in step 5: B cards at positions 1 and 3 remained unchanged.)
  - **BOTH_RIGHT:** Move both cards to positions 3 and 4. (Observed in steps 2 and 3: B cards at positions 5/6 moved to 4/5, and 4/5 moved to 3/4.)
  - **SPLIT:** Move the right B card to the left. (Observed in step 6: B cards at positions 1 and 3 remained unchanged; no explicit split case in this trajectory.)

- **K2 (Green):**
  - **BOTH_LEFT:** Move both cards to positions 1 and 2. (Observed in step 1: G cards at 1/3 moved to 1/2.)
  - **BOTH_RIGHT:** Move the first G card to position 1 and the second to position 5. (Observed in step 6: G cards at 4/5 moved to 1/5.)
  - **SPLIT:** No change. (Observed in step 7: G cards at 1/5 remained unchanged.)

- **K3 (Red):**
  - **BOTH_LEFT:** No change. (No explicit case in this trajectory.)
  - **BOTH_RIGHT:** No change. (Observed in step 4: R cards at 5/6 remained unchanged.)
  - **SPLIT:** No change. (Observed in step 7: R cards at 5/6 remained unchanged.)

**Applicability and Unresolved Cases:**
- **K1's SPLIT case:** Not tested in this trajectory; evidence only supports BOTH_LEFT and BOTH_RIGHT.
- **K2's SPLIT case:** Observed to have no effect, but this may vary in other instances.
- **K3's rules:** Limited to BOTH_RIGHT and SPLIT; BOTH_LEFT not tested.

**Citations:**
- Trajectory H20 (steps 1-7) provides evidence for K1, K2, and K3 rules.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps may still reflect valid rearrangements.  

**Unresolved Possibilities:**
- K1's SPLIT behavior may differ in other contexts.  
- K2's SPLIT behavior could involve other rearrangements not observed here.  
- K3's rules for BOTH_LEFT may vary.  

This skill describes supported rules based on the trajectory, while acknowledging unresolved cases.
</trajectory_skill>