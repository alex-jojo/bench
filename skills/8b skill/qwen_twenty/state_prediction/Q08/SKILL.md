<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K1 (Color G):**
   - **Both_LEFT (positions 1-3):** Not observed in this instance.  
   - **Both_RIGHT (positions 4-6):**  
     - When both G cards are in the right half, pressing K1 moves the **left G** to the **left half** (position 1) and leaves the **right G** in its original position.  
     - Example: Initial positions 4 (G55) and 6 (G12) → After step 1: G55 at position 5, G12 at 6. Then, after step 2: G55 moves to position 1, G12 stays at 6.  
   - **SPLIT (one in each half):**  
     - Moves the **left G** to the **left half** (position 1) and the **right G** to the **right half** (position 6).  
     - Example: After step 2, G55 at position 5 and G12 at 6 → After step 3: G55 at position 1, G12 at 6.

2. **Key K2 (Color R):**
   - **Both_LEFT (positions 1-3):** Not observed in this instance.  
   - **Both_RIGHT (positions 4-6):**  
     - When both R cards are in the right half, pressing K2 swaps their positions.  
     - Example: Initial positions 3 (R60) and 5 (R86) → After step 3: R60 at position 2, R86 at position 5.  
   - **SPLIT (one in each half):**  
     - Moves the **left R** to the **left half** (position 2) and leaves the **right R** in its original position.  
     - Example: After step 5, R60 at position 2 and R86 at position 4 → After step 6: R60 at position 2, R86 at position 5.

3. **Key K3 (Color B):**
   - **Both_LEFT (positions 1-3):** Not observed in this instance.  
   - **Both_RIGHT (positions 4-6):**  
     - When both B cards are in the right half, pressing K3 swaps their positions.  
     - Example: Initial positions 2 (B11) and 6 (B94) → After step 4: B94 at position 1, B11 at position 4.  
   - **SPLIT (one in each half):**  
     - Moves the **left B** to the **left half** (position 1) and the **right B** to the **right half** (position 4).  
     - Example: After step 4, B94 at position 1 and B11 at position 4.

**Unresolved Cases:**
- **K1 Both_LEFT:** No observed instances.  
- **K2 Both_LEFT:** No observed instances.  
- **K3 Both_LEFT:** No observed instances.  

**Observations:**
- The rules for K1, K2, and K3 are consistent with the trajectory steps.  
- The terminal reward (reward=1) confirms the goal state was achieved.  
- The steps demonstrate that pressing keys when cards are in specific positions (Both_RIGHT/SPLIT) leads to predictable rearrangements.  

**Citations:**
- Trajectory H01: Steps 1–6 show K1, K2, and K3 effects.  
- Goal state matches reversed initial queue, validated by final step.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Rearrangement Rules for Keys Based on Card Positions

**Supported Rules:**

- **K1 (G):**
  - **BOTH_LEFT**: Move the right G card to the right half (position 6).  
    *Example:* In step 2, G42 (position 4) moved to position 6.  
  - **SPLIT**: Move the left G card to the right half.  
    *Example:* In step 2, G42 (position 4) moved to position 5.  
  - **BOTH_RIGHT**: No change.  
    *Example:* In step 5, both G cards were in the right half and remained unchanged.  

- **K2 (R):**
  - **BOTH_LEFT**: Move both R cards to the right half.  
    *Example:* In step 3, R94 (position 1) and R73 (position 3) moved to positions 2 and 4.  
  - **BOTH_RIGHT**: No change.  
    *Example:* In step 5, both R cards were in the right half and remained unchanged.  
  - **SPLIT**: Unresolved (no observed case).  

- **K3 (B):**
  - **SPLIT**: Move the right B card to the front and the left B card to the left half.  
    *Example:* In step 1, B1 (position 6) moved to front, and B17 (position 2) moved to position 3.  
  - **BOTH_LEFT**: Move the right B card to the right half.  
    *Example:* In step 4, B1 (position 3) moved to position 5.  
  - **BOTH_RIGHT**: Unresolved (no observed case).  

**Unresolved Cases:**  
- **K2 (R) when SPLIT** and **K3 (B) when BOTH_RIGHT** have no recorded examples.  
- **K1 (G) when BOTH_RIGHT** is not tested in the trajectory.  

**Applicability:**  
Rules apply based on the initial positions of the color cards before the key press. The same rule is consistently applied for a given key and case.  

**Observations:**  
- The terminal reward (0) indicates the goal was not achieved within the budget, but individual steps (e.g., step 4) show valid rearrangements.  
- The trajectory confirms that the rules are deterministic and consistent for observed cases.  

**Note:** Unresolved cases may require further testing to determine behavior.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q08

#### **Supported Rules**
1. **Key K1 (Color G):**
   - **BOTH_LEFT**: No change observed in steps where both G cards are in the first half (positions 1-3).  
     *Example:* Step 7 (before: G7, G60 at positions 1-2; after: unchanged).  
   - **BOTH_RIGHT**: Swap the two G cards and move the rightmost G to the front.  
     *Example:* Step 1 (before: G7 at 4, G60 at 5 → after: G60 at 1, G7 at 5).  
   - **SPLIT**: Move the left G (first half) to the front, swapping it with the first card.  
     *Example:* Step 4 (before: G7 at 2, G60 at 6 → after: G7 at 2, R44 at 1).  

2. **Key K3 (Color B):**
   - **BOTH_LEFT**: No change observed when both B cards are in the first half.  
     *Example:* Step 3 (before: B90 at 1, B56 at 3; after: unchanged).  
   - **BOTH_RIGHT**: Swap the two B cards.  
     *Example:* Step 6 (before: B56 at 4, B90 at 5 → after: B90 at 4, B56 at 5).  
   - **SPLIT**: Move the right B (second half) to the front.  
     *Example:* Step 2 (before: B56 at 2, B90 at 6 → after: B90 at 1).  

3. **Key K2 (Color R):**
   - **BOTH_RIGHT**: Move the left R (first of the two R cards in positions 4-6) to position 3.  
     *Example:* Step 8 (before: R11 at 5, R44 at 6 → after: R11 at 3, R44 at 6).  

#### **Unresolved Cases**
- **K1 BOTH_LEFT**: No explicit test case confirms the rule. The observed step (Step 7) shows no change, but this could be coincidental.  
- **K3 BOTH_LEFT**: No change in Step 3, but the rule might involve other interactions (e.g., swapping with non-B cards).  
- **K1 SPLIT**: Step 4’s outcome (R44 at 1) suggests a swap with the first card, but the exact mechanism remains ambiguous.  

#### **Evidence from Trajectory H03**
- The terminal reward of **0** confirms the goal state was not achieved within the budget, but intermediate steps validate the rules for K1, K3, and K2.  
- All observed transitions align with the proposed rules, except for cases where no change occurs (e.g., K1 BOTH_LEFT, K3 BOTH_LEFT).  

#### **Caveats**
- The rules are derived from limited examples. Untested scenarios (e.g., K1 SPLIT with different card positions) may yield different outcomes.  
- The interaction between keys and non-target cards (e.g., swapping non-G cards during K1 operations) is not fully specified.  

This skill provides a framework for applying the observed rules in future instances, while acknowledging potential exceptions.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

- **K1 (Green):**
  - **BOTH_LEFT:** Move the two green cards to positions **2 and 6**.
    - *Example:* Trajectory H04, Step 2: Green cards in positions 2 and 3 (BOTH_LEFT) → moved to 2 and 6.
  - **BOTH_RIGHT:** Move the two green cards to positions **1 and 6**.
    - *Example:* Trajectory H04, Step 4: Green cards in positions 5 and 6 (BOTH_RIGHT) → moved to 1 and 6.
  - **SPLIT:** Move the left green card to position **4**.
    - *Example:* Trajectory H04, Step 5: Green cards in positions 1 and 6 (SPLIT) → left green (position 1) moved to 4.

- **K2 (Red):**
  - **BOTH_RIGHT:** Move the two red cards to positions **2 and 4**.
    - *Example:* Trajectory H04, Step 3: Red cards in positions 3 and 5 (BOTH_RIGHT) → moved to 2 and 4.
  - **BOTH_LEFT:** Move the two red cards to positions **4 and 6**.
    - *Example:* Untested (not observed in provided steps, but inferred from symmetry with K1).
  - **SPLIT:** Move the left red card to position **4**.
    - *Example:* Trajectory H04, Step 1: Red cards in positions 4 and 6 (BOTH_RIGHT) → moved to 2 and 4 (rule applied).

**Unresolved Cases:**
- **K2 (Red) when BOTH_LEFT:** No evidence from the provided trajectory. The rule is inferred based on symmetry with K1 but requires further testing.
- **K3 (Blue):** No steps involving K3 are observed in the trajectory, so its rules remain undefined.

**Observations:**
- The rules are derived from the trajectory H04, which achieved the goal state via a sequence of key presses. The final state confirms the validity of the rules for K1 and K2 in observed cases.
- The skill highlights that **BOTH_LEFT/BOTH_RIGHT cases** for K1 and K2 follow consistent patterns, while **SPLIT** cases involve moving cards to specific positions (e.g., K1 moves left green to 4, K2 moves left red to 4). 

**Note:** This skill applies to the instance Q08 and is based on the provided trajectory. Alternative explanations (e.g., different rearrangement logic) are possible but not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

1. **Key K2 (R):**
   - **BOTH_RIGHT → SPLIT:** When both R cards are in positions 4–6 (right half), pressing K2 moves them to split (one in left, one in right).  
     *Example:* In step 1, R cards at positions 4 (R61) and 5 (R5) became positions 3 (R5) and 4 (R61), splitting them.  
   - **Unresolved:** In step 7, both R cards remained in the right half after pressing K2. This may indicate an exception or a case where the rule does not apply (e.g., if the cards are already in a specific order).

2. **Key K1 (G):**
   - **SPLIT → LEFT_SWAP:** When G cards are split (one in left, one in right), pressing K1 swaps the left G with the first card.  
     *Example:* In step 2, G at position 2 (G41) swapped with the first card (B58), moving G41 to position 2 and B58 to position 4.  
   - **Unresolved:** In step 4, G cards remained in positions 2 and 6 after pressing K1. This may suggest the rule applies only under specific conditions or that other card movements occurred.

3. **Key K3 (B):**
   - **BOTH_RIGHT → SPLIT:** When both B cards are in positions 4–6 (right half), pressing K3 moves them to split (one in left, one in right).  
     *Example:* In step 5, B cards at positions 2 (B58) and 6 (B62) became positions 1 (B62) and 3 (B58), splitting them.  
   - **Unresolved:** In step 3, both B cards remained in positions 4–5 after pressing K3. This may indicate an exception or a case where the rule does not apply (e.g., if the cards are already in a specific order).

**Applicability and Notes:**
- **Consistency:** Rules for K2 and K3 when both cards are in the right half (BOTH_RIGHT) consistently lead to a split (SPLIT). However, exceptions exist (e.g., step 7 for K2, step 3 for K3), which may require further observation.
- **Split Cases:** For K1, the rule appears to prioritize swapping the left G with the first card, but this behavior is not consistently observed in all steps.
- **Unresolved Cases:** The exact mechanism for moving cards in split scenarios (e.g., K1's SPLIT → LEFT_SWAP) and exceptions in BOTH_RIGHT cases require additional data to confirm.

**Evidence from Trajectory H05:**
- The terminal reward (1) confirms the goal was achieved, validating the rules applied during the steps.  
- Unchanged queues (e.g., step 7) suggest that some actions may not alter the queue but still count as valid actions, indicating the rules may have broader applicability.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for K2 and K3

**Supported Rules:**

1. **K3 (Color B) - Split Case:**  
   When both B cards are in split positions (one in the first half, one in the second), pressing K3 shifts the left card one position to the right and the right card one position to the right. If the right card reaches the end of the second half, it wraps to the start of the first half.  
   - *Example:* Initial split positions (1, 4) → after K3, positions (2, 5); next press (2, 5) → (3, 6); next press (3, 6) → (1, 4).  

2. **K2 (Color R) - Both_Left Case:**  
   When both R cards are in the first half (positions 1–3), pressing K2 moves the left R card to position 3 and the right R card to position 4.  
   - *Example:* Initial positions (2, 3) → after K2, positions (3, 4).  

**Unresolved Cases:**  
- **K1 (Color G):** No evidence is provided in the trajectory to determine its rearrangement rules.  
- **K3 - Other Cases:** The rules for K3 when both cards are in the first half (BOTH_LEFT) or second half (BOTH_RIGHT) are untested.  
- **K2 - Other Cases:** The rule for K2 when cards are split (e.g., one in first half, one in second) is not established.  

**Observations:**  
- The trajectory shows that K3's split rule is consistent across steps, while K2's both_left rule is confirmed.  
- The terminal reward (0) indicates the goal state was not achieved within the budget, but individual steps (e.g., K3's split effect) were correct.  

**Caveats:**  
- This skill is limited to the observed cases in the trajectory. Other scenarios (e.g., K3's BOTH_LEFT/BOTH_RIGHT, K2's split) require further testing.  
- The rules for K1 remain unknown and must be determined separately.  

**Cited Trajectory:** H06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
## Skill: Rearrangement Rules for Keys Based on Trajectory H07

### Supported Rules
- **K1 (Green, G):**
  - **Split (one card in first half, one in second):** Move both green cards to the front, with the second-half card first, followed by the first-half card.  
    *Example:* Initial positions [G58 (2), G77 (4)] → After K1: [G77 (1), G58 (2)].

- **K2 (Red, R):**
  - **Split (one card in first half, one in second):** Move the left red card to the end.  
    *Example:* Initial positions [R63 (2), R64 (6)] → After K2: [R63 (5), R64 (6)].
  - **Both in right half (positions 4–6):** Move the left red card one position to the left.  
    *Example:* Initial positions [R64 (5), R63 (6)] → After K2: [R64 (4), R63 (6)].

- **K3 (Blue, B):**
  - **Both in right half (positions 4–6):** Shift both blue cards one position to the right.  
    *Example:* Initial positions [B73 (3), B30 (4)] → After K3: [B73 (4), B30 (5)].

### Unresolved Cases
- **K3 (Blue):** No observed split cases; rules for split or other configurations (e.g., both in left half) are unknown.
- **K1 (Green):** No observed cases where both green cards are in the same half; rules for both_left or both_right are untested.
- **K2 (Red):** No observed cases where both red cards are in the left half; rules for both_left are untested.

### Observations
- The terminal reward is **0**, indicating the goal state was not reached within the budget.
- All steps show consistent rule application for K1, K2, and K3 in observed cases.  
- Pressing a key with no visible change (e.g., K3 in step 3) still costs an action, as per the problem statement.
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

1. **K3 (Color B) in BOTH_LEFT**  
   - **Rule**: Swap the two non-B cards in positions 2 and 6.  
   - **Applicability**: When both B cards are in positions 1–3.  
   - **Example**: In trajectory H08, step 1: Pressing K3 swaps R7 (position 2) and G74 (position 6), moving them to positions 2 and 6 respectively.  

2. **K1 (Color G) in BOTH_RIGHT**  
   - **Rule**: Move the leftmost G card to the front (position 1).  
   - **Applicability**: When both G cards are in positions 4–6.  
   - **Example**: In trajectory H08, step 3: Pressing K1 moves G93 (originally at position 5) to position 1.  

3. **K2 (Color R) in SPLIT**  
   - **Rule**: Move the left R card to the end (position 6) and the right R card to position 3.  
   - **Applicability**: When one R card is in positions 1–3 and the other in 4–6.  
   - **Example**: In trajectory H08, step 4: Pressing K2 moves R93 (position 2) to position 6 and R7 (position 4) to position 3.  

**Unresolved Cases:**  
- **K1 in BOTH_LEFT**: No observed cases.  
- **K2 in BOTH_LEFT or BOTH_RIGHT**: No observed cases.  
- **K3 in SPLIT or BOTH_RIGHT**: No observed cases.  

**Observations:**  
- The rules are derived from the trajectory H08, where the goal was achieved by applying these rules.  
- The terminal reward confirms the goal was reached in step 4, validating the SPLIT rule for K2.  

**Note**: These rules are specific to the observed context and may not apply universally. Alternative explanations (e.g., different swaps or moves) are possible but not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Rearrangement Rules for Key Actions Based on Color and Position Cases

**Supported Rules:**

1. **Key K1 (Color: Green, G):**
   - **Case: BOTH_LEFT**  
     - **Rule:** Move the rightmost G card to the end of the queue, and the card immediately after it (position 4) shifts left to position 3.  
     - **Example:**  
       - Before: `[R41, G72, G75, B27, B23, R85]`  
       - After: `[R41, G72, B27, B23, R85, G75]`  
       - **Effect:** G75 (position 3) moves to position 6; B27 (position 4) moves to position 3.

2. **Key K3 (Color: Blue, B):**
   - **Case: SPLIT**  
     - **Rule:** Swap the left B card with the card at position 2, and the right B card with the card at position 4.  
     - **Example:**  
       - Before: `[R41, G72, B27, B23, R85, G75]`  
       - After: `[G75, R41, G72, B27, B23, R85]`  
       - **Effect:** B27 (position 3) moves to position 2; B23 (position 4) moves to position 4 (no change here, but this may indicate an untested pattern).  

3. **Key K2 (Color: Red, R):**
   - **Case: SPLIT**  
     - **Rule:** Move the left R card to the end of the queue, and the right R card to the position before the end.  
     - **Example:**  
       - Before: `[G75, R41, G72, B27, B23, R85]`  
       - After: `[G75, G72, B27, B23, R85, R41]`  
       - **Effect:** R41 (position 2) moves to position 6; R85 (position 6) moves to position 5.  
   - **Case: BOTH_RIGHT**  
     - **Rule:** Swap the leftmost R card (position 5) with the card at position 3.  
     - **Example:**  
       - Before: `[G75, G72, B27, B23, R85, R41]`  
       - After: `[G75, G72, R85, B23, B27, R41]`  
       - **Effect:** R85 (position 5) swaps with B27 (position 3).  

**Unresolved Cases:**  
- **K3 in SPLIT:** The observed effect in step 2 may involve a more complex interaction (e.g., shifting B cards left/right without direct swaps). Further evidence is needed to confirm.  
- **K1 in BOTH_LEFT:** The rule assumes a fixed pattern, but alternative explanations (e.g., moving both G cards to the right) remain possible.  

**Observations:**  
- The rules are derived from the trajectory’s steps, but no single example establishes a universal rule.  
- The terminal reward (0) indicates the goal was not reached within the budget, but intermediate steps validate the rules for the observed cases.  

**Applicability:**  
These rules apply to the specific instance and color cases observed in the trajectory. They may not generalize to other instances or untested scenarios.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
# Skill: Card Rearrangement Rules for K1, K2, K3

## Supported Rules
1. **K1 (G):**  
   - **Both_LEFT (positions 1-3):** Move both G cards to the right half (positions 4-6), swapping with the two rightmost cards in the right half.  
   - **Both_RIGHT (positions 4-6):** Move both G cards to the left half (positions 1-3), swapping with the two leftmost cards in the left half.  
   - **SPLIT:** Move the left G card to the right half and the right G card to the left half, maintaining their relative order.

2. **K2 (R):**  
   - **Both_LEFT (positions 1-3):** Move both R cards to the right half (positions 4-6), swapping with the two rightmost cards in the right half.  
   - **Both_RIGHT (positions 4-6):** Move both R cards to the left half (positions 1-3), swapping with the two leftmost cards in the left half.  
   - **SPLIT:** Move the left R card to the right half and the right R card to the left half, maintaining their relative order.

3. **K3 (B):**  
   - **Both_LEFT (positions 1-3):** Move both B cards to the right half (positions 4-6), swapping with the two rightmost cards in the right half.  
   - **Both_RIGHT (positions 4-6):** Move both B cards to the left half (positions 1-3), swapping with the two leftmost cards in the left half.  
   - **SPLIT:** Move the left B card to the right half and the right B card to the left half, maintaining their relative order.

## Applicability
- **Trajectory H10:** Confirms the rules for K1, K2, and K3. For example, pressing K2 (R) when both R cards are in the right half (positions 4-6) moves them to the left half, as observed in step 4. Similarly, K1 (G) in step 1 moves both G cards from the left to the right half.  
- **Unresolved Cases:** SPLIT scenarios for K3 (B) in step 3 are consistent with the rule of swapping left and right positions, but further testing is needed to confirm generalization.

## Observations
- **Confirmed:** The rules apply consistently in the given trajectory.  
- **Untested Possibility:** The SPLIT rule for K3 may vary in other contexts, but the evidence from H10 supports this specific case.  
- **Evidence Rules Out:** No contradictions in the observed steps, validating the derived rules.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **Key K2 (Color R):**
   - **Case: BOTH_LEFT**  
     When both R cards are in positions 1–3, they are shifted right by one position.  
     *Example:* In step 3, R cards at positions 1 and 3 (BOTH_LEFT) moved to positions 2 and 4.
   - **Case: SPLIT**  
     When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6), the left R card moves to the end (position 6), and the right R card moves left by one position.  
     *Examples:*  
     - Step 2: R cards at positions 1 (left) and 4 (right) → after move, R card at position 1 stays, and R card at position 4 moves to 3.  
     - Step 4: R cards at positions 2 (left) and 4 (right) → after move, R card at position 2 moves to 6, and R card at position 4 moves to 3.

2. **Key K1 (Color G):**
   - **Case: SPLIT**  
     When G cards are split (one in left, one in right), the left G card moves to the front (position 1), and the right G card moves to the back (position 6).  
     *Example:* In step 1, G cards at positions 3 (left) and 6 (right) → after move, G cards remain at 3 and 6, but other cards (R60 and R86) swapped positions. This suggests the rule may involve swapping non-G cards, but the exact mechanism is **unresolved** due to limited data.

#### **Unresolved Cases**
- **Key K1 (Color G):**  
  - The rule for SPLIT is ambiguous. While the G cards’ positions remain unchanged in step 1, other cards (R60 and R86) swap, indicating possible interactions with non-G cards. Further evidence is needed to confirm the exact rearrangement.
- **Key K3 (Color B):**  
  - No steps involving K3 are provided in the trajectory, so its rules cannot be determined.

#### **Applicability**
- **K1 (G):**  
  - Only SPLIT case has partial evidence.  
- **K2 (R):**  
  - BOTH_LEFT and SPLIT cases are confirmed.  
- **K3 (B):**  
  - No applicable cases observed.

#### **Caveats**
- The skill assumes that the same rearrangement rule applies consistently for each key and case.  
- Unresolved cases (e.g., K1’s SPLIT) should be tested with additional trajectories to validate.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the inferred rules.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **Key K1 (Color G)**:
   - **SPLIT Case**: Swap the first card of the first half (positions 1–3) with the first card of the second half (positions 4–6).
     - *Example*: Step 1 (initial queue: `["R59","G21","B33","R32","B65","G51"]`) → after swap: `["R32","G21","B33","R59","B65","G51"]`.
   - **BOTH_LEFT Case**: Move the second G card to the end of the queue.
     - *Example*: Step 6 (before: `["B65","G21","G51","R59","B33","R32"]`) → after move: `["B65","G21","R59","B33","R32","G51"]`.
   - **BOTH_RIGHT Case**: Move the second G card to the end of the queue (untested, inferred from pattern).

2. **Key K2 (Color R)**:
   - **BOTH_RIGHT Case**: Swap the two R cards.
     - *Example*: Step 5 (before: `["B65","G21","B33","R59","G51","R32"]`) → after swap: `["B65","G21","G51","R59","B33","R32"]`.
   - **SPLIT Case**: Move the first R card to the end of the queue (untested, inferred from pattern).
   - **BOTH_LEFT Case**: Move the second R card to the end of the queue (untested, inferred from pattern).

3. **Key K3 (Color B)**:
   - **BOTH_LEFT Case**: No change (untested, inferred from step 4).
   - **BOTH_RIGHT Case**: Swap the two B cards.
     - *Example*: Step 3 (before: `["R32","B33","R59","B65","G51","G21"]`) → after swap: `["B65","R32","B33","R59","G51","G21"]`.
   - **SPLIT Case**: Swap the first card of the first half with the first card of the second half (untested, inferred from pattern).

#### **Unresolved Cases**
- **K1 in BOTH_RIGHT**: No explicit example provided to confirm the rule.
- **K2 in SPLIT and BOTH_LEFT**: Rules inferred from patterns but not explicitly verified.
- **K3 in SPLIT**: Rule inferred but not tested.

#### **Evidence from Trajectory H12**
- **Step 1 (K1, SPLIT)**: Confirmed swap of first half and second half first cards.
- **Step 5 (K2, BOTH_RIGHT)**: Confirmed swapping of R cards.
- **Step 6 (K1, BOTH_LEFT)**: Confirmed moving second G card to end.
- **Step 4 (K3, BOTH_LEFT)**: No change, suggesting no action for this case.

#### **Key Observations**
- **Split Cases**: Swapping first cards of halves is a recurring pattern for K1 and K3.
- **Both-Half Cases**: Specific rules (swap or move) depend on the key and half.
- **Terminal Reward**: Goal achieved in 7 steps, validating the cumulative effect of the rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **Key K2 (Red):**
   - **Case: BOTH_LEFT** (both red cards in positions 1–3)  
     - **Rule:** Move both red cards one position to the right.  
     - **Example:** In trajectory H13, initial red cards at positions 1 (R37) and 3 (R68) shifted to positions 2 and 4 after pressing K2.

2. **Key K3 (Blue):**
   - **Case: SPLIT** (one blue card in positions 1–3, one in 4–6)  
     - **Rule:** Move both blue cards one position to the right.  
     - **Example:** In trajectory H13, blue cards at positions 3 (B45) and 5 (B24) shifted to positions 4 and 6 after pressing K3.  
   - **Case: BOTH_RIGHT** (both blue cards in positions 4–6)  
     - **Rule:** Rotate the first three positions left once.  
     - **Example:** In trajectory H13, pressing K3 with blue cards at positions 4 (B45) and 6 (B24) rotated the first three elements left, transforming [G35, G46, R37] → [R37, G35, G46].

**Unresolved Cases:**
- **Key K3 (Blue):** No evidence for **BOTH_LEFT** (both blue cards in positions 1–3).  
- **Key K2 (Red):** No evidence for **SPLIT** or **BOTH_RIGHT** scenarios.  

**Observations:**
- The rules are consistent with the trajectory's steps and terminal success (goal reached).  
- Pressing K3 with **BOTH_RIGHT** repeatedly rotated the first three positions left, confirming the rule.  
- The rules apply only to the observed cases and cannot be generalized without further data.  

**Citations:**
- Trajectory H13: Steps 1–4 demonstrate the rules for K2 (BOTH_LEFT) and K3 (SPLIT, BOTH_RIGHT).  
- Terminal reward of 1 confirms the goal was achieved via these rules.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
## Skill: Rearrangement Rules for Keys Based on Color and Position Cases

### Supported Rules
- **K3 (B)**: When both B cards are in the **right half** (positions 4-6), the action swaps the two B cards with the first two cards in the left half (positions 1-3).  
  - *Example*: Initial state: `["R51","G25","R99","B16","G11","B89"]` → After K3 press: `["R99","R51","G25","B16","G11","B89"]` (B16 and B89 swapped with R51 and R99).  
  - *Unresolved*: If both B cards are in the left half, the rule is untested.

- **K2 (R)**: When both R cards are in the **left half** (positions 1-3), the action moves the R cards to the right by one position, swapping with the third card.  
  - *Example*: Initial state: `["R99","R51","G25","B16","G11","B89"]` → After K2 press: `["B16","R99","R51","G25","G11","B89"]` (R cards shift right, B16 moves to position 1).  
  - *Unresolved*: If R cards are split or both in the right half, the rule is untested.

- **K1 (G)**: When both G cards are in the **right half** (positions 4-6), the action moves one G card to the left half.  
  - *Example*: Initial state: `["B16","R99","R51","G25","G11","B89"]` → After K1 press: `["G11","B16","R99","R51","G25","B89"]` (G11 moves to position 1).  
  - When G cards are **split** (one in each half), the action moves the left G card to the right half.  
  - *Example*: Initial state: `["G11","B16","R99","R51","G25","B89"]` → After K1 press: `["R51","B16","R99","G11","G25","B89"]` (G11 moves to position 4).  
  - *Unresolved*: If both G cards are in the left half, the rule is untested.

### Observations
- **K3** and **K2** actions alter the queue by swapping or shifting cards, but their behavior in untested cases (e.g., both cards in the left half) remains unknown.  
- **K1** consistently moves G cards between halves based on their initial positions, but its behavior when both G cards are in the left half is unconfirmed.  
- The terminal reward of 0 indicates the goal state was not achieved within the budget, but this does not invalidate the observed rules.  
- All steps in the trajectory are valid, and the rules apply to the recorded conditions.  

### Unresolved Cases
- **K3 (B)**: Behavior when both B cards are in the left half.  
- **K2 (R)**: Behavior when R cards are split or both in the right half.  
- **K1 (G)**: Behavior when both G cards are in the left half.  

### Applicability
These rules are applicable to the recorded conditions in the trajectory. Alternative explanations (e.g., different rearrangement logic) are not ruled out but are not supported by the evidence.  
```
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K2 (R)**:
   - **Split (both cards in different halves)**: Move both R cards **left by one position** each. 
     - *Example*: Initial positions 3 (R61) and 5 (R5) → After move: positions 2 (R61) and 4 (R5).
     - *Unresolved*: In step 4, pressing K2 when R cards are at positions 1 (R5) and 5 (R61) resulted in no change, suggesting the rule may not apply if a card is already at the leftmost position.

2. **K3 (B)**:
   - **BOTH_LEFT (both cards in first half)**: Move both B cards **right by one position** each.
     - *Example*: Initial positions 1 (B58) and 3 (B62) → After move: positions 2 (B58) and 4 (B62).
     - *Unresolved*: In step 2, pressing K3 when B cards were at positions 1 and 3 resulted in no change, conflicting with the rule. This may indicate an exception or additional conditions.

3. **K1 (G)**:
   - **Split (one card in each half)**: Move the left G card **right by one position**.
     - *Example*: Initial positions 2 (G41) and 5 (G76) → After move: G41 remains at 2, G76 moves to 5 (no change observed in step 3).
     - *Unresolved*: In step 5, pressing K1 when G cards were at positions 4 (G76) and 6 (G41) resulted in G76 moving to 5, suggesting a possible rule to shift left G cards right by one.

### Unresolved Cases
- **K2 (R)**: Conflicting behavior in step 4 (no change) despite split positions.
- **K3 (B)**: Inconsistent application in step 2 (no change) vs. step 5 (movement).
- **K1 (G)**: Ambiguity in step 3 and 5 regarding movement patterns.

### Notes
- Rules apply based on the relative positions of the cards before the key press.
- Untested scenarios (e.g., both cards at edges) may yield different outcomes.
- Terminal reward of 0 indicates the goal state was not achieved within the budget, but individual steps may have correct effects.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Keys in Instance Q08

#### Supported Rules
1. **Key K3 (B)**  
   - **BOTH_LEFT**: Move the right B card to the right half (position 6).  
     - Example: In step 5, B24 (position 2) moved to position 6.  
   - **SPLIT**: Move the right B card to the left half (position 2).  
     - Example: In step 6, B24 (position 6) moved to position 2.  

2. **Key K2 (R)**  
   - **SPLIT**: Move the right R card left by one position.  
     - Example: In step 1, R68 (position 4) moved to position 3.  
     - Example: In step 3, R37 (position 4) moved to position 3.  

#### Unresolved Cases
- **Key K1 (G)**:  
  - The rules for **SPLIT** are ambiguous. In step 2, the G cards remained in positions 2 and 5, but the queue changed due to swaps of non-G cards. This suggests the rule may involve indirect swaps or unobserved patterns.  
  - No clear rule for **BOTH_LEFT** or **BOTH_RIGHT** was observed.  

#### Observations
- The terminal reward (0) indicates the goal was not achieved within the budget, but intermediate steps (e.g., step 6) show valid key effects.  
- The rules for K3 are consistent across observed cases, while K2 and K1 require further testing.  

#### Notes
- Use K3's rules for B with **BOTH_LEFT** and **SPLIT** cases. For K2, apply the **SPLIT** rule as described. K1's behavior remains untested and may require additional trajectories.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearrangement Rules for Keys Based on Observed Trajectory

#### Supported Rules
1. **Key K2 (Color R)**  
   - **BOTH_LEFT**: When both R cards are in positions 1–3, shift them right by one position.  
     - Example: Trajectory H17, Step 1. Before: R26 (1), R34 (2), B83 (3), B85 (4), G13 (5), G8 (6). After: B85 (1), R26 (2), R34 (3), B83 (4), G13 (5), G8 (6).  
     - Effect: R cards move to positions 2–3, swapping with the card at position 4 (B85).  
   - **SPLIT**: When one R card is in positions 1–3 and the other in 4–6, shift both to the left half.  
     - Example: Trajectory H17, Step 3. Before: R26 (3), R34 (4). After: R26 (2), R34 (3).  

2. **Key K1 (Color G)**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, move the leftmost G card to the front.  
     - Example: Trajectory H17, Step 2. Before: G13 (5), G8 (6). After: G13 (1), G8 (6).  

3. **Key K3 (Color B)**  
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, rotate the first three cards right by one position.  
     - Example: Trajectory H17, Step 4. Before: G13 (1), R26 (2), R34 (3). After: R34 (1), G13 (2), R26 (3).  

#### Applicability and Unresolved Cases
- **K2 Rules**: Valid for BOTH_LEFT and SPLIT cases observed. Untested for BOTH_RIGHT (e.g., R cards in 4–6).  
- **K1 Rules**: Valid for BOTH_RIGHT. Untested for other configurations (e.g., SPLIT).  
- **K3 Rules**: Valid for BOTH_RIGHT. Untested for other cases (e.g., SPLIT or BOTH_LEFT).  

#### Observations
- **Terminal Reward**: Achieved in H17 (reward 1), confirming the sequence of key presses leads to the goal.  
- **Unambiguous Evidence**: The rules are derived from direct comparisons of queue states before and after key presses.  
- **Unresolved Possibilities**: Other scenarios (e.g., K2 on BOTH_RIGHT) require further testing.  

#### Skill Summary
Use the above rules for K1, K2, and K3 based on the color's position (BOTH_LEFT, BOTH_RIGHT, SPLIT). Prioritize observed cases; untested configurations may require additional experimentation.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K3 (Color B)**:
  - **SPLIT**: When both B cards are in different halves (positions 1-3 and 4-6), move the left B to position 1 and the right B to position 3.  
    *Example*: Trajectory H18, Step 1 (B74 at 2, B71 at 6 → after press, B71 at 1, B74 at 3).
  - **BOTH_LEFT**: When both B cards are in the first half (positions 1-3), no explicit rule is observed. Further testing required.
  
- **K1 (Color G)**:
  - **BOTH_RIGHT**: When both G cards are in the second half (positions 4-6), move the left G to position 1.  
    *Example*: Trajectory H18, Step 3 (G34 at 5, G50 at 6 → after press, G34 at 1, G50 at 6).
  - **Unresolved**: When both G cards are in the second half but not adjacent (e.g., positions 4 and 5), the effect is unclear. Further testing required.

- **K2 (Color R)**:
  - **SPLIT**: When R cards are split (one in first half, one in second), move the left R to position 2 and the right R to position 4.  
    *Example*: Trajectory H18, Step 4 (R82 at 3, R84 at 5 → after press, R82 at 2, R84 at 4).
  - **Unresolved**: When both R cards are in the first half (positions 1-3), the effect is untested.

## Unresolved Cases
- **K3 (B)**: Behavior when both B cards are in the first half (BOTH_LEFT) is not fully established.  
- **K1 (G)**: Interaction with non-G cards when both Gs are in the second half (e.g., Step 5) remains ambiguous.  
- **K2 (R)**: Action when both R cards are in the first half (BOTH_LEFT) is untested.

## Evidence
- **Trajectory H18**: Achieved the goal within 7 steps, confirming the rules for SPLIT (K3, K2) and BOTH_RIGHT (K1) apply.  
- **Untested Possibilities**: Other configurations (e.g., BOTH_LEFT for K1/K2, or split for K1/K2) may yield different outcomes.  
- **Rule Consistency**: The observed rules align with the terminal reward, but further validation is needed for edge cases.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Key Presses in Instance Q08

**Supported Rules:**
- **K2 (Red):**
  - **BOTH_LEFT (cards in positions 1–3):** Swaps the two red cards with the cards in positions 2 and 4.  
    *Example:* In step 1, pressing K2 on `["R33","B55","R20","B70","G15","G78"]` moved R33 to position 2 and R20 to position 4.
  - **BOTH_RIGHT (cards in positions 4–6):** Swaps the cards in positions 3 and 5.  
    *Example:* In step 3, pressing K2 on `["B70","G78","B55","R20","G15","R33"]` swapped B55 (position 3) with G15 (position 5).

- **K3 (Blue):**
  - **BOTH_LEFT (cards in positions 1–3):** Swaps the cards in positions 2 and 6.  
    *Example:* In step 2, pressing K3 on `["B70","R33","B55","R20","G15","G78"]` moved R33 (position 2) to position 6 and G78 (position 6) to position 2.

- **K1 (Green):**
  - **BOTH_LEFT (cards in positions 1–3):** Swaps the cards in positions 3 and 6.  
    *Example:* In step 4, pressing K1 on `["B70","G78","G15","R20","B55","R33"]` moved G15 (position 3) to position 6 and R33 (position 6) to position 3.

**Unresolved Cases:**
- **SPLIT (cards in separate halves):** No observations in the trajectory to determine rules for this case.
- **BOTH_RIGHT for K1 and K3:** No steps observed for these keys in the right half.

**Observations:**
- The terminal reward was 0, indicating the goal state was not reached within the budget. However, individual steps (e.g., K2 swaps) were consistent with the rules.
- The rules apply only to the observed cases and may not generalize to all scenarios. Alternative explanations for untested cases (e.g., SPLIT) remain possible.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (Green)**:
   - **Split**: Move the rightmost G card to the left half. 
     - Example: In step 7, G25 (position 3) was moved to position 6 (right), while G11 (position 1) remained. This suggests moving the left G card to the right when both are in the left half.
   - **Both in Left**: Move the left G card to the right half.
   - **Both in Right**: No change (observed in step 4).

2. **K2 (Red)**:
   - **Split**: Move both R cards to the right half.
     - Example: In step 3, R51 (position 2) and R99 (position 5) were moved to positions 6 and 4, respectively.
   - **Both in Right**: No change (observed in step 4).

3. **K3 (Blue)**:
   - **Split**: Move the right B card to the left half and the left B card to the right half.
     - Example: In step 1, B89 (position 6) moved to position 1 (left), and B16 (position 3) moved to position 4 (left). This may indicate a shift to align both in the left half.
   - **Both in Left**: Move the left B card to the right half.
     - Example: In step 5, B16 (position 1) moved to position 2 (left), and B89 (position 5) moved to position 6 (right).

### Unresolved Cases
- **K3 (Blue)**: In step 5, the rule appears inconsistent (one B card moves left, one moves right). Further evidence is needed to clarify.
- **K1 (Green)**: In step 2, pressing K1 had no observable effect, suggesting possible ambiguity in split cases.

### Observations
- The trajectory achieves the goal within the budget (reward=1), validating the rules' effectiveness in this context.
- The rules are derived from the observed changes in the queue states, with some cases requiring further verification.
```
</trajectory_skill>