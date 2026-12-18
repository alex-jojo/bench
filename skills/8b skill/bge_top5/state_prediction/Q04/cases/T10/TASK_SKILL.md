<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Key K2 (G)**
- **Case: SPLIT (one G in first half, one in second half)**  
  **Rule**: Move the G card in the second half **left by one position**.  
  - **Example**: In step 2, G19 (position 6) moves to position 5. In step 3, G19 (position 5) moves to position 4. In step 4, G19 (position 4) moves to position 3.  
  - **Applicability**: This rule applies when the two G cards are split (one in positions 1–3, one in 4–6).  

#### **Key K1 (R)**  
- **Case: BOTH_LEFT (both R cards in positions 1–3)**  
  **Rule**: **No change** to the queue.  
  - **Example**: In step 1, pressing K1 leaves the R cards (R27, R67) in positions 1 and 3 unchanged.  
  - **Applicability**: This rule applies when both R cards are in the first half.  

#### **Key K3 (B)**  
- **No evidence observed**.  
  - **Unresolved**: No steps involving K3 are recorded in the trajectory.  

#### **Unresolved Cases**  
- **K1 in OTHER cases (BOTH_RIGHT or SPLIT)**: No data to infer rules.  
- **K2 in BOTH_LEFT or BOTH_RIGHT**: No data to infer rules.  

#### **Observations**  
- The trajectory shows that **K2's SPLIT rule** consistently moves the second G card left.  
- **K1's rule** for BOTH_LEFT appears to have **no effect**, but this may be coincidental.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps provide partial evidence for K2's behavior.  

#### **Caveats**  
- A single example (e.g., K1's first step) cannot confirm a rule.  
- The skill assumes K2's SPLIT rule applies universally, but further testing is needed for other cases.  

**Trajectory ID**: H03  
**Evidence**: Steps 2–4 for K2, step 1 for K1.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04

### Supported Rules
1. **K1 (Red) - BOTH_LEFT**:  
   - **Rule**: Rotate the right half (positions 4–6) left by one.  
   - **Applicability**: When both red cards are in positions 1–3.  
   - **Evidence**: Trajectory H06, steps 1–2.  
     - Initial right half: `[G44, B65, B34]` → rotated left to `[B65, B34, G44]`.  
     - After second press: `[B65, B34, G44]` → rotated left to `[B34, G44, B65]`.  

2. **K2 (Green) - SPLIT**:  
   - **Rule**: Swap the two green cards between halves and rearrange non-green cards in the right half.  
   - **Applicability**: When one green card is in positions 1–3 and the other in 4–6.  
   - **Evidence**: Trajectory H06, step 3.  
     - Before: Green cards at positions 3 (left) and 5 (right).  
     - After: Green cards at positions 4 (right) and 6 (right). Non-green cards in the right half (`[B34, G44, B65]`) are rearranged to `[G44, B65, G5]`.  

3. **K3 (Blue) - SPLIT**:  
   - **Rule**: Swap non-blue cards in the right half.  
   - **Applicability**: When one blue card is in positions 1–3 and the other in 4–6.  
   - **Evidence**: Trajectory H06, step 4.  
     - Before: Non-blue cards in right half: `[B34, G44, B65]`.  
     - After: Non-blue cards in right half: `[G44, B65, G5]` (swap `B34` and `G5`).  

### Unresolved Cases
- **K2 (Green) - SPLIT**:  
  - The exact mechanism for swapping green cards and non-green cards is not fully specified. Alternative explanations (e.g., swapping green cards directly) are possible but not ruled out.  
- **K3 (Blue) - SPLIT**:  
  - The rule assumes swapping non-blue cards in the right half, but no further steps confirm this.  

### Observations
- **Terminal Outcome**: Reward 0 (goal not reached within budget).  
- **Key Effects**: Pressing keys alters the queue based on color distribution, with clear patterns for K1 and partial evidence for K2/K3.  
- **Untested Possibilities**: Rules for other cases (e.g., K2/BOTH_LEFT or K3/BOTH_RIGHT) remain unverified.  

### Citations
- Trajectory H06: Steps 1–4 and final reward.  
- Inspection colors: `{"K1": "R", "K2": "G", "K3": "B"}`.  
```
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04

### Supported Rules
1. **K1 (R) - BOTH_RIGHT**:  
   - **Action**: Swap the first and last cards in the queue.  
   - **Applicability**: When both R cards are in positions 4–6 (right half).  
   - **Evidence**:  
     - Step 1: Initial R positions (4,5) → swapped G99 (pos1) and G25 (pos6).  
     - Step 3: R positions (4,5) → swapped B49 (pos1) and G99 (pos6).  

2. **K3 (B) - BOTH_LEFT**:  
   - **Action**: Move the first B card to position 1; leave the second B card in its original position.  
   - **Applicability**: When both B cards are in positions 1–3 (left half).  
   - **Evidence**:  
     - Step 2: B positions (2,3) → B49 moved to pos1, B59 remained at pos3.  

3. **K3 (B) - SPLIT**:  
   - **Action**: Swap the fifth and sixth cards in the queue.  
   - **Applicability**: When one B card is in the left half and one in the right half.  
   - **Evidence**:  
     - Step 6: B positions (3,6) → swapped R54 (pos5) and G25 (pos6).  

4. **K2 (G) - BOTH_LEFT**:  
   - **Action**: Move the second G card to position 4.  
   - **Applicability**: When both G cards are in positions 1–3 (left half).  
   - **Evidence**:  
     - Step 4: G positions (1,2) → G25 moved to pos4.  

### Unresolved Cases
- **K1 (R) - BOTH_LEFT or SPLIT**: No observed examples.  
- **K2 (G) - SPLIT or BOTH_RIGHT**: No observed examples.  
- **K3 (B) - BOTH_RIGHT**: No observed examples.  

### Notes
- The rules are inferred from the trajectory's steps and may not cover all scenarios.  
- The terminal reward (1) was achieved in Step 6, confirming the goal state.  
- Untested cases (e.g., K1 with SPLIT) require further observation.  
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for Key Presses in Instance Q04

**Supported Rules:**

1. **K1 (Red):**
   - **BOTH_RIGHT:** When both Red cards are in positions 4–6, the rightmost Red card moves to position 1, and the left Red card remains in its original position.  
     *Example:* Trajectory H11, Step 1: R82 (position 6) → position 1; R18 (position 4) remains at 4.  
   - *Unresolved:* Rules for BOTH_LEFT and SPLIT cases are not observed in this instance.

2. **K2 (Green):**
   - **BOTH_LEFT:** When both Green cards are in positions 1–3, they are moved to positions 3–4 (shifted right by one).  
     *Example:* Trajectory H11, Step 2: G44 (position 2) and G5 (position 3) → positions 3 and 4.  
   - **SPLIT:** When one Green card is in the left half and one in the right, the right Green card moves to the end of the queue.  
     *Example:* Trajectory H11, Step 3: G5 (position 3) and G44 (position 4) → G5 moves to position 6.  
   - *Unresolved:* Rules for BOTH_RIGHT cases are not observed.

3. **K3 (Blue):**
   - **BOTH_RIGHT:** When both Blue cards are in positions 4–6, they are moved to positions 3–4 (shifted left by one).  
     *Example:* Trajectory H11, Step 4: B34 (position 4) and B65 (position 5) → positions 3 and 4.  
   - *Unresolved:* Rules for BOTH_LEFT and SPLIT cases are not observed.

**Observations:**
- The terminal reward (1) confirms the goal state was achieved via the sequence of steps, despite unresolved rules for certain cases.
- Untested possibilities (e.g., SPLIT for K1/K3, BOTH_RIGHT for K2) may exist but are not validated in this instance. Alternative explanations remain viable.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys K2 and K3 in Specific Cases  

**Supported Rules:**  
- **K3 (B)**:  
  - **BOTH_LEFT**: Shift both B cards **right by one position** (e.g., positions 1-2 → 2-3).  
  - **BOTH_RIGHT**: Shift both B cards **left by one position** (e.g., positions 4-6 → 3-5).  
  - *Unresolved*: Behavior for **SPLIT** (one B in each half) is unknown.  

- **K2 (G)**:  
  - **SPLIT**: Move the **right G card to position 3** (e.g., positions 1 and 4 → 1 and 3).  
  - *Unresolved*: Behavior for **BOTH_LEFT** (both G in left half) and **BOTH_RIGHT** (both G in right half) is unclear.  

**Applicability & Evidence:**  
- **K3 (B)** rules are validated in **Trajectory H20**:  
  - Step 1: Both B cards in left half (positions 1-2) → shifted to 2-3.  
  - Step 4: Both B cards in right half (positions 4-6) → shifted to 3-5.  
- **K2 (G)** split rule is validated in **Trajectory H20**:  
  - Step 2: Split G cards (positions 1 and 4) → moved to 1 and 3.  

**Unresolved Cases:**  
- **K3 (B)**: No evidence for **SPLIT** behavior.  
- **K2 (G)**: No evidence for **BOTH_LEFT** or **BOTH_RIGHT** behavior.  
- **K1 (R)**: No steps observed.  

**Notes:**  
- Pressing a key even when the queue remains unchanged costs an action.  
- The terminal reward (0) indicates the goal state was not achieved within the budget.  

**Citations:**  
- Trajectory H20: Steps 1, 2, 4 (K3 and K2 effects).  
- Unresolved cases require further exploration.
</trajectory_skill>