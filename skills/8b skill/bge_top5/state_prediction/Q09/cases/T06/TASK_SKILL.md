<trajectory_skill id="H02">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q09

### Supported Rules
- **K1 (Red):**
  - **BOTH_LEFT:** Move the right red card to position 6 (end of right half).  
    *Example:* Trajectory H02, Step 2 (red cards at 2,3 → 2,6).  
  - **SPLIT:** Move the left red card to the next position in the right half.  
    *Example:* Trajectory H02, Step 3 (red at 2,6 → 3,6).  

- **K2 (Blue):**
  - **SPLIT:** Move the left blue card to position 5 (right half).  
    *Example:* Trajectory H02, Step 1 (blue at 1,4 → 5,4).  

- **K3 (Green):**
  - **SPLIT:** Move the right green card to position 4 (right half).  
    *Example:* Trajectory H02, Step 6 (green at 2,5 → 2,4).  

### Unresolved Cases
- **K1 SPLIT:** In some steps (e.g., Step 4), the left red card moves to position 4 (right half), but the exact pattern depends on adjacent card positions.  
- **K3 BOTH_RIGHT:** No observed case; rules for this scenario are untested.  
- **K2 BOTH_LEFT/BOTH_RIGHT:** No observed cases; rules for these scenarios are untested.  

### Observations
- The terminal reward (1) confirms the goal was achieved within the budget.  
- Pressing a key with no effect (e.g., Step 7) indicates the queue was already in the goal state.  
- All rules are derived from the provided trajectory (H02) and its transitions.  
```
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
## Skill: Rearrangement Rules for Keys K2 and K3 in Instance Q09

### Supported Rules
**Key K2 (Blue):**
- **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 moves the rightmost blue card to position 6.  
  *Example:* Step 2: Before `["B90","B42","R53","R69","G86","G64"]` → After `["B90","R53","R69","G86","G64","B42"]` (B42 moves from position 2 to 6).  
- **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, pressing K2 moves the left blue card to position 5.  
  *Example:* Step 4: Before `["B90","G86","R69","R53","G64","B42"]` → After `["G64","G86","R69","R53","B90","B42"]` (B90 moves from position 1 to 5).  
- **BOTH_RIGHT**: When both blue cards are in positions 4–6, pressing K2 has no effect.  
  *Example:* Step 5: Before `["G64","G86","R69","R53","B90","B42"]` → After remains unchanged (B90 and B42 stay in positions 5 and 6).  

**Key K3 (Green):**
- **SPLIT**: When one green card is in positions 1–3 and the other in 4–6, pressing K3 swaps their positions.  
  *Example:* Step 1: Before `["B90","B42","G64","R53","R69","G86"]` → After `["B90","B42","R53","R69","G86","G64"]` (G64 and G86 swap positions 3 ↔ 5).  
- **BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K3 moves the leftmost green card to position 2.  
  *Example:* Step 3: Before `["B90","R53","R69","G86","G64","B42"]` → After `["B90","G86","R69","R53","G64","B42"]` (G86 moves from position 4 to 2).  
- **BOTH_LEFT**: Unresolved. No observed case where both green cards are in positions 1–3.  

### Unresolved Cases
- **Key K3 (Green) BOTH_LEFT**: No trajectory step demonstrates this scenario.  
- **Key K1 (Red)**: No steps involving K1 were recorded.  

### Notes
- The terminal reward is 0, indicating the goal state was not achieved within the budget.  
- Rules are derived from observed transitions; untested scenarios (e.g., K3 BOTH_LEFT) remain ambiguous.  
```
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Key Presses in Instance Q09

**Supported Rules:**
1. **K3 (Green) - BOTH_LEFT (both cards in positions 1–3):**  
   - Moves the two Green cards to positions **2 and 4**.  
   - Example: Initial Green positions [1, 3] → After K3 press → [2, 4].  

2. **K2 (Blue) - SPLIT (one card in 1–3, one in 4–6):**  
   - **No observable effect** on the queue.  
   - Example: Blue cards at [3, 6] before and after K2 press.  

3. **K1 (Red) - SPLIT (one card in 1–3, one in 4–6):**  
   - Moves the **left card** (in 1–3) to the next position (e.g., position 1 → 2).  
   - Example: Red cards at [1, 5] before K1 press → [2, 5] after.  

**Unresolved Cases:**  
- **K3 (Green) - BOTH_RIGHT (both cards in positions 4–6):** Not tested in this trajectory.  
- **K2 (Blue) - BOTH_LEFT or BOTH_RIGHT:** Not tested.  
- **K1 (Red) - BOTH_LEFT or BOTH_RIGHT:** Not tested.  

**Observations:**  
- The trajectory shows that pressing K3 (Green) with BOTH_LEFT shifts Green cards right by one position.  
- K2 (Blue) and K1 (Red) have no effect when cards are split, but K1 (Red) moves the left card in split cases.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps may still be valid.  

**Caveats:**  
- Rules are inferred from limited data; further testing is required for untested cases.  
- Actions that leave the queue unchanged (e.g., K2 in split cases) still cost an action.  

**Cited Trajectory:** H05 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (Red, R)**:  
  - **Case: SPLIT** (one R card in left half, one in right half)  
    - **Rule**: Swap the two R cards.  
    - **Example**: Trajectory step 3 (before: `R6` at 1, `R73` at 4 → after: `R73` at 1, `R6` at 2).  

- **K2 (Blue, B)**:  
  - **Case: SPLIT** (one B card in left half, one in right half)  
    - **Rule**: Swap positions 1 and 5.  
    - **Example**: Trajectory steps 1 and 5 (before: positions 3 and 6 → after: positions 1 and 5 swapped).  

- **K3 (Green, G)**:  
  - **Case: BOTH_RIGHT** (both G cards in positions 4–6)  
    - **Rule**: Swap position 4 (right half) with position 3 (left half).  
    - **Example**: Trajectory step 2 (before: G97 at 4, G59 at 5 → after: G97 at 2, B15 at 4).  

## Unresolved Cases
- **K3 (G)**:  
  - **Case: SPLIT** (one G card in left half, one in right half)  
    - **Observation**: No explicit steps to infer a rule.  
    - **Possibility**: May involve swapping with adjacent positions or other logic.  

## Applicability
- Rules apply only to the cases observed in the trajectory. Untested cases (e.g., K3 in SPLIT or K2 in BOTH_LEFT) require further evidence.  
- The terminal reward (reward: 1) confirms the goal was achieved via these rules, validating their correctness in the recorded steps.  
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**
1. **K2 (B) - BOTH_RIGHT:**  
   When both B cards are in positions 4–6 (right half), pressing K2 rotates the first three positions **clockwise**.  
   - *Example:* Initial queue `["G59","R73","G97","B15","R6","B53"]` → after K2 press: `["G97","G59","R73","B15","R6","B53"]` (first three positions rotated).  
   - *Second press:* `["G97","G59","R73","B15","R6","B53"]` → `["R73","G97","G59","B15","R6","B53"]` (rotated again).  

2. **K1 (R) - SPLIT:**  
   When one R card is in the left half (positions 1–3) and one in the right half (positions 4–6), pressing K1 moves the **left R card one position to the right**.  
   - *Example:* Before `["R73","G97","G59","B15","R6","B53"]` (R at 1 and 5) → after K1 press: `["B15","R73","G97","G59","R6","B53"]` (R at 2).  
   - *Second press:* Before `["B15","R73","G97","G59","R6","B53"]` (R at 2 and 5) → after K1 press: `["G59","B15","R73","G97","R6","B53"]` (R at 3).  

3. **K3 (G) - SPLIT:**  
   When one G card is in the left half (positions 1–3) and one in the right half (positions 4–6), pressing K3 moves the **right G card to position 3**.  
   - *Example:* Before `["G59","B15","R73","G97","R6","B53"]` (G at 1 and 4) → after K3 press: `["G59","B15","G97","R6","B53","R73"]` (G at 1 and 3).  

**Unresolved Cases:**  
- **K2 (B) - BOTH_LEFT:** No evidence provided.  
- **K3 (G) - BOTH_LEFT or BOTH_RIGHT:** No evidence provided.  
- **K1 (R) - BOTH_LEFT or BOTH_RIGHT:** No evidence provided.  

**Observations:**  
- The terminal reward is **0**, indicating the goal was not reached within the budget.  
- The trajectory includes correct individual steps (e.g., K2's rotation, K1's R card movement, K3's G card movement), but the overall sequence failed to achieve the target.  

**Caveats:**  
- Rules are inferred from the given steps and may not generalize to all scenarios.  
- The same rule applies consistently for the same key and case (e.g., K2's BOTH_RIGHT always rotates the first three positions).  

**Trajectory ID:** H20, **Steps:** 1–5.
</trajectory_skill>