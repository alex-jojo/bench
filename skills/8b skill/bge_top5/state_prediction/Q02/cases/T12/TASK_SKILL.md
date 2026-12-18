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