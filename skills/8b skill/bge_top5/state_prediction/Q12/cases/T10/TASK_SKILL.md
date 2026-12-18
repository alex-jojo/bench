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