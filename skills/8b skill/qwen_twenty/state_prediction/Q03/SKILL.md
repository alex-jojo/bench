<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **Key K1 (G)**  
   - **SPLIT**: When the two G cards are split (one in the left half [positions 1–3], one in the right half [positions 4–6]), the **left G card moves to position 1**, and the right G card remains in its original position.  
     *Example*: In step 4, G cards were at positions 3 and 6 (split). After pressing K1, G17 (left G) moved to position 1, and G36 (right G) stayed at position 6.

2. **Key K2 (R)**  
   - **BOTH_LEFT**: When both R cards are in the left half (positions 1–3), they **shift right by one position** (positions 2–4).  
     *Example*: In step 1, R cards were at positions 1 and 2 (BOTH_LEFT). After pressing K2, they moved to positions 2 and 3.  
   - **BOTH_RIGHT/SPLIT**: No change.  
     *Example*: In step 2 (R cards at positions 3 and 4, SPLIT) and step 5 (R cards at positions 4 and 5, BOTH_RIGHT), pressing K2 left the queue unchanged.

3. **Key K3 (B)**  
   - **BOTH_RIGHT**: When both B cards are in the right half (positions 4–6), they **shift left by one position** (positions 3–5).  
     *Example*: If B cards were at positions 5 and 6 (BOTH_RIGHT), pressing K3 would move them to positions 4 and 5.  
   - **BOTH_LEFT/SPLIT**: No change.  
     *Example*: In step 3 (B cards at positions 1 and 2, BOTH_LEFT) and step 7 (B cards at positions 2 and 6, SPLIT), pressing K3 left the queue unchanged.

#### **Unresolved Cases**
- **K1 (G)**: Behavior when both G cards are in the left or right half is untested (no observations in the trajectory).  
- **K2 (R)**: Behavior when both R cards are split (e.g., one in left, one in right) is untested.  
- **K3 (B)**: Behavior when both B cards are split is untested.  

#### **Evidence**
- **Trajectory H01** provides direct observations for the rules above.  
- The terminal reward of **0** indicates the goal was not reached, but the steps confirm the rules for the observed cases.  
- Unresolved cases cannot be inferred from the given data.  

This skill applies to the instance **Q03** and is derived from the public trajectory **H01**.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
## Skill: Rearrangement Rules for Key Presses

### Supported Rules
- **K1 (Green)**:
  - **BOTH_LEFT**: Shift both cards to the right by one position.  
    *Example*: Positions 2 & 3 → 3 & 4 (Trajectory H02, Step 2).
  - **SPLIT**: Move the left card to position 1, leaving the right card unchanged.  
    *Example*: Positions 3 & 4 → 1 & 4 (Trajectory H02, Step 3).

- **K2 (Red)**:
  - **BOTH_RIGHT**: Move the second card (position 6) to position 2, leaving the first (position 5) unchanged.  
    *Example*: Positions 5 & 6 → 5 & 2 (Trajectory H02, Step 4).

- **K3 (Blue)**:
  - **BOTH_LEFT**: Move the second card (position 3) to position 5, leaving the first (position 1) unchanged.  
    *Example*: Positions 1 & 3 → 1 & 5 (Trajectory H02, Step 1).

### Applicability
- Rules apply only to the observed cases in the trajectory. Untested scenarios (e.g., **BOTH_RIGHT** for K1, **SPLIT** for K2, or **BOTH_LEFT** for K2) require further validation.

### Unresolved Cases
- **K1 (Green)**: **BOTH_RIGHT** or **SPLIT** with different card positions.
- **K2 (Red)**: **SPLIT** or **BOTH_LEFT** scenarios.
- **K3 (Blue)**: **BOTH_RIGHT** or **SPLIT** configurations.

### Evidence
- Trajectory H02 confirms the rules for the observed cases. The terminal reward of 0 indicates the goal was not reached within the budget, but the steps provide critical insights into the key effects.
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys Based on Observed Trajectory

**Supported Rules:**
1. **K3 (B) - BOTH_LEFT**:  
   - **Rule**: Swap the right B card (position 3) with the card at position 5.  
   - **Applicability**: Observed in the first step of trajectory H03.  
   - **Example**: Initial state: B77 (pos3) and R54 (pos5) swapped to positions 5 and 3, respectively.  
   - **Unresolved**: No other instances of K3 in BOTH_LEFT are available to confirm generalization.

2. **K1 (G) - BOTH_RIGHT**:  
   - **Rule**: Move the left G card (position 4) to position 3, and the right G card (position 6) to position 5.  
   - **Applicability**: Observed in the second step of trajectory H03.  
   - **Example**: G8 (pos4) → pos3; G77 (pos6) → pos5.  
   - **Unresolved**: No other instances of K1 in BOTH_RIGHT are available.

3. **K1 (G) - SPLIT**:  
   - **Rule**: Move the left G card (position 3) to position 1; the right G card (position 5) remains.  
   - **Applicability**: Observed in the third step of trajectory H03.  
   - **Example**: G8 (pos3) → pos1; G77 (pos5) stays.  
   - **Unresolved**: No other instances of K1 in SPLIT are available.

4. **K2 (R) - BOTH_LEFT**:  
   - **Rule**: Shift both R cards right by one position.  
   - **Applicability**: Observed in the fourth step of trajectory H03.  
   - **Example**: R54 (pos2) → pos3; R88 (pos3) → pos4.  
   - **Unresolved**: No other instances of K2 in BOTH_LEFT are available.

**Observations:**
- The rules are derived from the single trajectory H03, which successfully reached the goal within the budget (reward=1).  
- Each rule applies to the specific case and key in the trajectory.  
- Unresolved cases (e.g., K3 in BOTH_LEFT with different initial positions) require further testing.  
- The terminal state matches the goal, confirming the rules' effectiveness in this instance.  

**Caveats:**  
- Rules are not universally applicable beyond the observed cases.  
- Alternative explanations (e.g., different rearrangement patterns) are possible but not ruled out by this data.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for K1, K2, K3 Based on Split Cases

**Rules for Split Cases (both cards of the color in different halves):**

- **K1 (Green):**  
  - **Action:** Move the left green card to the **left half's end** (position 3), and leave the right green card unchanged.  
  - **Example:** From positions 1 and 6 → positions 3 and 6.  

- **K2 (Red):**  
  - **Action:** Move the left red card to the **left half's start** (position 1), and leave the right red card unchanged.  
  - **Example:** From positions 3 and 6 → positions 1 and 6.  

- **K3 (Blue):**  
  - **Action:** Move the left blue card to the **left half's start** (position 1), and move the right blue card to the **right half's start** (position 4).  
  - **Example:** From positions 3 and 6 → positions 2 and 5 (first step), or from positions 2 and 5 → positions 1 and 4 (third step).  

**Applicability:**  
These rules apply **only to split cases** (one card in each half). The trajectory does not provide evidence for rules when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Unresolved Cases:**  
- Rules for **BOTH_LEFT** or **BOTH_RIGHT** scenarios are not tested in this instance.  
- The terminal reward (reward: 1) confirms the sequence of actions achieved the goal, but does not validate the rules for unobserved cases.  

**Evidence:**  
- Trajectory H04 (steps 1–4) demonstrates consistent behavior for split cases across all three keys.  
- No contradictions in the observed transitions.  

**Note:** This skill is specific to the split cases observed in the given trajectory and does not generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys Based on Card Positions

**Supported Rules:**

1. **Key K1 (G):**
   - **Case: SPLIT** (one G card in first half, one in second half): Move the **left G card to position 3**.
   - **Case: BOTH_LEFT** (both G cards in positions 1–3): Not explicitly tested in the trajectory. 
   - **Case: BOTH_RIGHT** (both G cards in positions 4–6): Not explicitly tested in the trajectory.

2. **Key K2 (R):**
   - **Case: BOTH_LEFT** (both R cards in positions 1–3): Move both R cards **right by one position** (e.g., positions 1 and 3 → 2 and 4).
   - **Case: SPLIT** (one R card in first half, one in second half): Not explicitly tested in the trajectory.
   - **Case: BOTH_RIGHT** (both R cards in positions 4–6): Not explicitly tested in the trajectory.

3. **Key K3 (B):**
   - **Case: SPLIT** (one B card in first half, one in second half): Move the **left B card to position 6**.
   - **Case: BOTH_LEFT** (both B cards in positions 1–3): Not explicitly tested in the trajectory.
   - **Case: BOTH_RIGHT** (both B cards in positions 4–6): Not explicitly tested in the trajectory.

**Applicability and Observations:**
- **K1 (G) SPLIT Rule**: Confirmed in **Step 2** (G cards at positions 1 and 6 → G22 moves to position 3). 
- **K2 (R) BOTH_LEFT Rule**: Confirmed in **Step 1** (R cards at positions 1 and 3 → R76 and R33 move to positions 2 and 4).
- **K3 (B) SPLIT Rule**: Confirmed in **Step 3** (B cards at positions 1 and 5 → B43 moves to position 6).
- **Unresolved Cases**: 
  - **K1 (G) SPLIT** in **Step 4** (G cards at positions 2 and 5) showed no change to G positions, but R cards swapped. This suggests either an untested rule or a possible error in the trajectory. 
  - Other cases (BOTH_LEFT/BOTH_RIGHT for all keys) remain untested in the provided data.

**Unresolved Possibilities:**
- The **K1 (G) SPLIT** rule may have exceptions or additional logic (e.g., swapping with other cards) not captured in the given steps. 
- The **K1 (G) SPLIT** in Step 4 might involve an interaction with other card types (e.g., R cards), though this contradicts the stated behavior of key actions. 

**Evidence-Based Rules:**
- Rules for **K1 (G) SPLIT**, **K2 (R) BOTH_LEFT**, and **K3 (B) SPLIT** are supported by observed transitions. 
- Other cases remain untested and require further exploration. 

**Citations:**
- **Step 1**: K2 (R) BOTH_LEFT → R cards shifted right.
- **Step 2**: K1 (G) SPLIT → G22 moved to position 3.
- **Step 3**: K3 (B) SPLIT → B43 moved to position 6.
- **Step 4**: K1 (G) SPLIT → No clear effect on G cards, but R cards swapped (untested scenario). 

This skill provides a foundation for applying key actions based on card positions, while acknowledging unresolved cases that require additional data.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for Key Presses in Instance Q03

#### Supported Rules
1. **Key K1 (G)**:
   - **Split (one card in left, one in right)**: Move the left G card **right by one position**.
   - **Both in left (positions 1-3)**: Move the left G card **right by one position**.
   - **Both in right (positions 4-6)**: Move the left G card **left by one position**.

2. **Key K2 (R)**:
   - **Split**: Move the left R card **right by one position**.
   - **Both in left**: Move the **right R card** **right by one position**.
   - **Both in right**: Move the left R card **left by one position**.

3. **Key K3 (B)**:
   - **Split**: Move the left B card **to the end of the queue**.
   - **Both in right**: Move the left B card **left by one position**.
   - **Both in left**: Move the left B card **to the end of the queue** (untested; inferred from K1/K2 patterns).

#### Applicability
- **Trajectory H06** confirms the rules for split cases (K1, K2, K3) and both-in-right (K2, K3). For K1, both-in-left is supported by steps 3 and 5. For K2, both-in-left is supported by step 6. K3's both-in-left rule remains untested but is inferred to align with K1/K2's behavior.

#### Unresolved Cases
- **Key K3's both-in-left scenario**: No explicit example in the trajectory. The rule is inferred but not validated.
- **Key K1's both-in-right scenario**: Not observed in the trajectory, so the rule is speculative.

#### Evidence
- **Step 1 (K3)**: Split B cards (1 and 5) → move left B (1) to end (6).
- **Step 2 (K2)**: Split R cards (1 and 5) → move left R (1) to 2.
- **Step 3 (K1)**: Split G cards (1 and 3) → move left G (1) to 2.
- **Step 4 (K3)**: Both B in right (5 and 6) → move left B (5) to 4.
- **Step 5 (K1)**: Split G cards (2 and 4) → move left G (2) to 3.
- **Step 6 (K2)**: Both R in left (2 and 3) → move right R (3) to 4.

#### Notes
- The rules are derived from observed transitions and assume consistent behavior across all cases. Unresolved cases require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules

**K1 (G):**
- **BOTH_LEFT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 4: G cards in positions 2 and 3 (left) → moved to 3 and 4.
- **BOTH_RIGHT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 1: G cards in positions 4 and 5 (right) → moved to 3 and 4.
- **SPLIT**: Move the left G card to position 1, leaving the right G card in its original position.  
  *Example:* Trajectory H07, Step 5: G cards in positions 3 and 4 (split) → left G (position 3) moved to 1.

**K2 (R):**
- **BOTH_RIGHT**: Move the rightmost R card to position 2 (left half).  
  *Example:* Trajectory H07, Step 2: R cards in positions 5 and 6 (right) → right R (position 6) moved to 2.
- **SPLIT**: Move the left R card to position 3 (left half).  
  *Example:* Trajectory H07, Step 6: R cards in positions 2 and 5 (split) → left R (position 2) moved to 3.
- **BOTH_LEFT** (untested): Likely move the left R card to position 5 (right half).  
  *Note:* No explicit test case exists for this scenario.

**K3 (B):**
- **SPLIT**: Swap the two B cards.  
  *Example:* Trajectory H07, Step 3: B cards in positions 1 and 6 (split) → swapped to positions 5 and 6.
- **BOTH_LEFT/BOTH_RIGHT** (untested): Likely swap cards to opposite halves.  
  *Note:* No explicit test case exists for this scenario.

### Unresolved Cases
- **K2 BOTH_LEFT**: Rule not tested; speculative behavior may involve moving the left R to the right half.
- **K1 SPLIT**: Only tested case involves left G moving to position 1; no evidence for other split configurations.
- **K3 BOTH_LEFT/BOTH_RIGHT**: No data to confirm rules for same-half scenarios.

### Observations
- All tested cases align with the described rules, achieving the goal in 6 steps (reward 1).  
- Key actions consistently manipulate card positions based on color and split/alignment states.  
- Untested cases require further validation but follow logical patterns inferred from existing data.
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Supported Rules:**
1. **Key K1 (Color G):**
   - **Case SPLIT (one G in each half):** Moves the left G card to the front (position 1) while leaving the right G card in place.  
     *Example:* In step 2, G14 (position 3) was moved to position 1, and G27 (position 6) remained in place.  
   - **Case BOTH_LEFT (both G in positions 1-3):** Swaps the G cards with the first two cards of the right half (positions 4-6).  
     *Example:* In step 4, G14 and G27 (positions 1-2) were swapped with the first two cards of the right half (positions 4-5), resulting in G14 moving to position 2 and G27 to position 3.

2. **Key K2 (Color R):**
   - **Case SPLIT (one R in each half):** Moves the left R card to the front (position 1).  
     *Example:* In step 7, R94 (position 3) was moved to position 1, and R25 (position 5) remained in place.  
   - **Case BOTH_RIGHT (both R in positions 4-6):** Swaps the R cards with the first two cards of the left half (positions 1-3).  
     *Example:* In step 3, R25 and R94 (positions 4-5) were swapped with the first two cards of the left half (positions 1-2), moving B69 (position 2) to position 6.

3. **Key K3 (Color B):**
   - **Case BOTH_LEFT (both B in positions 1-3):** Swaps the B cards with the last two cards of the right half (positions 5-6).  
     *Example:* In step 1, B20 and B69 (positions 1-2) were swapped with G14 (position 5) and G27 (position 6), moving G14 to position 3 and G27 to position 6.

**Unresolved Cases:**
- **Key K3 in BOTH_RIGHT:** Not observed in the trajectory. The rule for this case remains untested.  
- **Key K1 in BOTH_RIGHT:** Not observed in the trajectory. The rule for this case remains untested.  
- **Key K2 in BOTH_LEFT:** Not observed in the trajectory. The rule for this case remains untested.

**Observations:**
- The terminal reward (reward: 1) confirms the goal was achieved within the budget, validating the sequence of steps.  
- The rules are inferred from the observed transformations in the trajectory, with some cases requiring further testing.  
- The rules prioritize moving cards to specific positions based on the color and case, ensuring alignment with the goal configuration.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03

## Supported Rules
1. **K1 (G)**:
   - **BOTH_LEFT**: Moves both G cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: Initial G cards at positions 2 and 3 → after K1 press, they are at positions 3 and 4 (split).
   - **SPLIT**: Swaps the left and right G cards.  
     *Example*: If G cards are in split positions, they are swapped to the opposite half.

2. **K2 (R)**:
   - **SPLIT**: Moves the right R card to the left half (positions 1-3), while the left R card remains.  
     *Example*: R cards at positions 2 (left) and 5 (right) → after K2 press, R cards are at positions 2 and 3 (split).
   - **BOTH_LEFT**: Moves both R cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: R cards at positions 2 and 3 (left) → after K2 press, they are at positions 3 and 4 (split).

3. **K3 (B)**:
   - **SPLIT**: Swaps the left and right B cards, moving the left B to the right half and the right B to the left half.  
     *Example*: B cards at positions 1 (left) and 6 (right) → after K3 press, B cards are at positions 5 (left) and 6 (right).
   - **BOTH_RIGHT**: No change (untested).  
     *Example*: B cards at positions 5 and 6 (right) → after K3 press, they remain in positions 5 and 6 (untested).

## Unresolved Cases
- **K3 (B) BOTH_RIGHT**: The rule for both B cards in the right half is unclear. Step 3 shows no change, but step 6 suggests a potential split. Further evidence is needed.
- **K1 (G) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.
- **K2 (R) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.

## Observations
- The trajectory shows that K1, K2, and K3 have distinct rearrangement patterns based on the position of their respective colors.
- The goal state was achieved in step 5 (after K2 press), but the reward was 0 due to budget exhaustion.
- All rules are inferred from observed transitions and must be validated with additional data.
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **Key K3 (Color B):**
   - **Case: BOTH_RIGHT** (both B cards in positions 4–6)  
     *Rule:* Move the left B card to position 2; the right B card remains unchanged.  
     *Evidence:* Trajectory H10, Step 1: Before `["G55","G47","R13","B59","R14","B64"]` → After `["G55","B59","R13","G47","R14","B64"]` (B59 moves from position 4 to 2).

2. **Key K1 (Color G):**
   - **Case: SPLIT** (one G card in left half, one in right half)  
     *Rule:* Move the left G card to position 3; the right G card remains unchanged.  
     *Evidence:* Trajectory H10, Step 2: Before `["G55","B59","R13","G47","R14","B64"]` → After `["R13","B59","G55","G47","R14","B64"]` (G55 moves from position 1 to 3).

3. **Key K2 (Color R):**
   - **Case: SPLIT** (one R card in left half, one in right half)  
     *Rule:* Move the left R card to the next position in the left half (incrementally).  
     *Evidence:* Trajectory H10, Steps 3–4:  
     - Step 3: Before `["R13","B59","G55","G47","R14","B64"]` → After `["G55","R13","B59","G47","R14","B64"]` (R13 moves from position 1 to 2).  
     - Step 4: Before `["G55","R13","B59","G47","R14","B64"]` → After `["B59","G55","R13","G47","R14","B64"]` (R13 moves from position 2 to 3).

**Unresolved Cases:**
- **BOTH_LEFT** (both cards of a color in positions 1–3): No evidence in the trajectory to determine rules for this case for any key.  
- **Other SPLIT scenarios**: For example, if the left card is in the right half (unlikely per the SPLIT definition).  

**Notes:**  
- Rules apply only to the observed cases. Untested scenarios (e.g., BOTH_LEFT) may behave differently.  
- The terminal reward (reward: 0) indicates the goal was not achieved within the budget, but individual steps may still be correct.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
## Skill: Rearrangement Rules for Keys in Instance Q03

### Supported Rules
1. **K1 (G)**:  
   - **Case: SPLIT** (cards in positions 2 and 4)  
     - **Action**: Reverse the first three positions of the queue.  
     - *Evidence*: Steps 1 and 3 show K1 swaps positions 1-3 (e.g., `R12, G96, R35` → `R35, G96, R12`).  

2. **K3 (B)**:  
   - **Case: BOTH_RIGHT** (cards in positions 5 and 6)  
     - **Action**: Swap positions 2 and 4 (G cards).  
     - *Evidence*: Step 2 swaps `G96` (position 2) and `G95` (position 4) when B cards are in the right half.  

### Unresolved Cases
- **K2 (R)**:  
  - **Case: SPLIT** (cards in positions 2/4 or 3/4):  
    - *Possibility 1*: Reverse first three positions (as in step 4).  
    - *Possibility 2*: Swap positions 3 and 4 (as in step 5).  
    - *Evidence*: Inconsistent behavior requires further testing.  

- **K3 (B)**:  
  - **Case: SPLIT** (cards in positions 1/5):  
    - *Possibility*: Move B cards to the right half (e.g., step 6).  
    - *Evidence*: No clear rule yet; depends on specific positions.  

### Notes
- **Applicability**: Rules apply only when the specified color and case match.  
- **Unresolved**: K2 and K3 rules for split cases require additional data.  
- **Terminal Goal**: Achieved via K3 in step 7, rearranging B cards to positions 4 and 6.  
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**
1. **Key K1 (Color G):**
   - **Split Case:** Move the left G card to the front (position 1), while the right G card remains in its original position.
   - **Applicability:** Observed in Step 3 (before: positions 3 and 4; after: positions 1 and 4).

2. **Key K2 (Color R):**
   - **Split Case:** Move the left R card to the front (position 1), while the right R card remains in its original position.
   - **Applicability:** Observed in Steps 1 and 4 (before: positions 3/6 and 3/6; after: positions 1/6 and 1/6). 
   - **Unresolved Case:** In Step 5, pressing K2 when R cards are in positions 1 and 6 (split) resulted in the left R moving to position 2 instead of 1. This suggests a potential inconsistency or alternative rule for K2 in split cases involving already-front cards. Further analysis is required.

3. **Key K3 (Color B):**
   - **BOTH_RIGHT Case:** Move the left B card to position 2, while the right B card remains in its original position.
   - **Applicability:** Observed in Step 2 (before: positions 4 and 5; after: positions 2 and 5).

**Unresolved Cases:**
- **K2 Split Case (Step 5):** The observed effect contradicts the established rule for K2 in split cases. This could indicate an exception, a different rule, or a misinterpretation of the queue state. Further evidence from other trajectories is needed to confirm the exact behavior.

**Evidence Basis:**
- Trajectory H12 (ID: H12) provides the observed transitions. The rules are derived from the consistent patterns in Steps 1, 3, and 4, while Step 5 introduces ambiguity. The terminal reward of 0 confirms the goal was not reached within the budget, but this does not directly affect the rule derivation.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (G):**
  - **SPLIT (left and right):** Move the left G to position 3. *Evidence:* Trajectory H13, step 2 (G66 at position 1 → position 3).
  - **BOTH_RIGHT (positions 5 and 6):** Move the two Gs to positions 4 and 5. *Evidence:* Trajectory H13, step 4 (G66 and G75 at positions 5 and 6 → 4 and 5).

- **K2 (R):**
  - **BOTH_RIGHT (positions 4 and 5):** Swap the two R cards with the first two positions in the left half (positions 1 and 2). *Evidence:* Trajectory H13, step 1 (R26 and R95 at 4 and 5 → swapped with G66 and G75 in positions 1 and 2).
  - **BOTH_LEFT (positions 2 and 3):** Move the R cards to the right by one position each. *Evidence:* Trajectory H13, step 5 (R95 and R26 at 2 and 3 → 3 and 4).

- **K3 (B):**
  - **BOTH_LEFT (positions 1 and 2):** Swap the two B cards with the next two positions (positions 3 and 4). *Evidence:* Trajectory H13, step 3 (B84 and B87 at 1 and 2 → swapped with R95 and R26 in positions 3 and 4).

### Unresolved Cases
- **K2 (R) BOTH_LEFT:** The rule for moving R cards when both are in the left half is inferred but not fully validated by other steps. *Evidence:* Trajectory H13, step 5 shows movement but lacks direct confirmation.
- **K3 (B) SPLIT:** No observed case for split configuration. *Evidence:* No split scenario in the provided trajectory.

### Notes
- The rules are derived from observed changes in the queue for specific key presses and color positions. Unresolved cases may require further testing.
```
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Keys Based on Color Positions

**Supported Rules:**

1. **Key K2 (Color R):**  
   - **BOTH_RIGHT** (both R cards in positions 4–6):  
     Swaps the two R cards with the cards in positions 2 and 6.  
     *Example:* In trajectory H14, pressing K2 when R cards were at positions 4 and 5 swapped B35 (position 2) and G49 (position 6), leaving R cards unchanged in positions 4 and 5.  

2. **Key K1 (Color G):**  
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Shifts the two G cards to the right by one position.  
     *Example:* In trajectory H14, pressing K1 when G cards were at positions 1 and 2 moved them to positions 2 and 3.  

3. **Key K3 (Color B):**  
   - **BOTH_RIGHT** (both B cards in positions 4–6):  
     Moves the left B card to position 2, leaving the right B card in place.  
     *Example:* In trajectory H14, pressing K3 when B cards were at positions 4 and 6 moved B33 (position 4) to position 2.  
   - **SPLIT** (one B card in each half):  
     Moves the left B card to position 1, leaving the right B card in place.  
     *Example:* In trajectory H14, pressing K3 when B cards were at positions 2 and 6 moved B33 (position 2) to position 1.  

**Unresolved Cases:**  
- **K2 (R) in SPLIT**: No examples provided to determine the rule.  
- **K3 (B) in BOTH_LEFT**: No examples provided to determine the rule.  

**Evidence from Trajectory H14:**  
- The terminal reward of 1 confirms the goal state was achieved within the budget.  
- All steps show consistent application of the above rules, with no contradictions.  

**Note:** These rules are derived from observed transitions and apply to the specific instance. Alternative explanations may exist for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
## Skill: Rearrangement Rules for Key Presses

### Supported Rules
- **K3 (Blue)**:
  - **Split**: Move the left card to position 1 and the right card to position 3.  
    *Example*: Initial positions 2 and 4 → after positions 1 and 3 (step 1).
- **K2 (Red)**:
  - **Both Right (positions 4–6)**: Move the right card to position 2, leaving the left card at position 4.  
    *Example*: Initial positions 4 and 6 → after positions 2 and 4 (step 3).
  - **Split**: Move the left card to position 3, leaving the right card at position 4.  
    *Example*: Initial positions 2 and 4 → after positions 3 and 4 (step 4).
- **K1 (Green)**:
  - **Unclear**: No consistent pattern observed. Steps 2 and 6 show no change in Green card positions despite split cases, suggesting possible untested behavior or alternative rules.

### Unresolved Cases
- **K1 (Green)**: Rules for split and both-right cases remain unverified. The observed steps may involve indirect swaps or unrecorded interactions. Further evidence is required to confirm behavior.

### Notes
- **Consistency**: K3 and K2 rules align with observed transformations. K1's behavior requires additional data for validation.
- **Terminal Outcome**: The trajectory ends without reaching the goal, indicating the rules may not fully solve the task within the budget.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Supported Rules:**

1. **Key K1 (Green):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **front (position 1)**.  
     *Example:* In step 3, green cards were at positions 5 and 6 (both right). After pressing K1, they shifted to positions 4 and 5 (both right). However, in step 5, when green cards were split (positions 3 and 4), the left card moved to position 1.  
     *Note:* This rule applies to split cases observed in the trajectory.

2. **Key K2 (Red):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **next position (current position +1)**.  
     *Example:* In step 1, red cards were split (positions 1 and 4). After pressing K2, the left card (position 1) moved to position 2. In step 2, the left card (position 2) moved to position 3.  
     *Note:* This rule applies to split cases observed in the trajectory.

3. **Key K3 (Blue):**
   - **Split Case (one card in left half, one in right):** Move the left card to the **end of the right half (position 5)**.  
     *Example:* In step 4, blue cards were split (positions 1 and 6). After pressing K3, the left card (position 1) moved to position 5.  
     *Note:* This rule applies to split cases observed in the trajectory.

**Unresolved Cases:**  
- Rules for **both-left** and **both-right** scenarios for any key are not tested in the provided trajectory. These cases may require additional data for confirmation.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the observed rules for the split cases.  

**Evidence:**  
- Trajectory H16 (steps 1–6) confirms the rules for split cases for K1, K2, and K3.  
- Untested possibilities (e.g., both-left or both-right scenarios) are not ruled out but are not supported by the given data.  

**Applicability:**  
These rules are valid for the observed split cases. Other cases may behave differently and require further verification.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearrangement Rules for Keys Based on Trajectory H17

**Supported Rules:**

1. **Key K2 (Red):**
   - **Case: BOTH_RIGHT**  
     When both red cards are in positions 4–6, pressing K2 moves the right red card (position 6) to position 2, while the left red card (position 4) remains in position 4.  
     *Example:* Trajectory H17, Step 1: Before `["G80","G56","B34","R24","B70","R7"]` (positions 4 and 6), after `["G80","R7","B34","R24","B70","G56"]` (positions 2 and 4).  
     *Unresolved:* No further steps for K2; rule may not generalize beyond this case.

2. **Key K3 (Blue):**
   - **Case: BOTH_LEFT**  
     When both blue cards are in positions 1–3, pressing K3 moves them to positions 1 and 5.  
     *Example:* Trajectory H17, Step 4: Before `["B34","R24","B70","G56","G80","R7"]` (positions 1 and 3), after `["B34","R24","G80","G56","B70","R7"]` (positions 1 and 5).  
   - **Case: SPLIT**  
     When blue cards are split (one in 1–3, one in 4–6), pressing K3 moves them to positions 2 and 4 (from 3 and 5) or positions 1 and 3 (from 2 and 4).  
     *Example:* Trajectory H17, Step 2: Before `["G80","R7","B34","R24","B70","G56"]` (positions 3 and 5), after `["R7","B34","R24","B70","G56","G80"]` (positions 2 and 4).  
     *Example:* Trajectory H17, Step 3: Before `["R7","B34","R24","B70","G56","G80"]` (positions 2 and 4), after `["B34","R24","B70","G56","G80","R7"]` (positions 1 and 3).  
   - **Case: BOTH_RIGHT**  
     When both blue cards are in positions 4–6, pressing K3 moves them to positions 4 and 6 (no change).  
     *Example:* Trajectory H17, Step 5: Before `["B34","R24","G80","G56","B70","R7"]` (positions 1 and 5, SPLIT), after `["R24","G80","G56","B70","R7","B34"]` (positions 4 and 6, BOTH_RIGHT).  

**Unresolved Cases:**  
- The rule for K2 when both red cards are in the left half (BOTH_LEFT) is untested.  
- For K3, the behavior when both blue cards are in the right half (BOTH_RIGHT) may require further observation.  

**Observations:**  
- The terminal reward (reward: 1) in H17 confirms the goal state `["R24","G80","G56","B70","R7","B34"]` was achieved.  
- The sequence of steps demonstrates that K3's rules are consistent with cycling blue cards through positions based on their initial case.  
- K2's rule for BOTH_RIGHT is confirmed but may not apply to other cases.  

**Citations:**  
- Trajectory H17, Steps 1–5.  
- Public task context: Queue changes before and after key presses.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Rearrangement Rules for Keys Based on Trajectory H18

**Supported Rules:**

1. **Key K1 (Green):**  
   - **Case: BOTH_RIGHT**  
     When both green cards are in positions 4–6 (right half), pressing K1 moves them to **split** positions.  
     - **Rule:** The left green card moves to position 3, and the right green card moves to position 5.  
     - *Example:* Initial positions [4, 6] → After K1: [3, 5].  

2. **Key K2 (Red):**  
   - **Case: SPLIT**  
     When one red card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K2 moves the **left red card to the front** (position 1), leaving the right red card unchanged.  
     - *Example:* Initial positions [3, 5] → After K2: [1, 5].  

3. **Key K3 (Blue):**  
   - **Case: SPLIT**  
     When one blue card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K3 moves the **left blue card to the end** (position 6) and the **right blue card to position 3**.  
     - *Example:* Initial positions [1, 4] → After K3: [6, 3].  
     - *Unresolved Case:* In later steps (e.g., positions [3, 6]), pressing K3 moves both blue cards left by one position ([3, 6] → [2, 5]). This suggests an alternative rule for split cases involving overlapping positions, but further evidence is needed to confirm.  

**Applicability:**  
- The rules for K1 and K2 are consistent with the observed steps.  
- The rule for K3 in the **SPLIT** case is partially supported but may have exceptions.  

**Unresolved Cases:**  
- The behavior of K3 in split scenarios where the left blue card is already in the left half (e.g., positions [3, 6]) requires additional data to generalize.  

**Citation:**  
- Trajectory H18 steps 1–5 provide the basis for these rules. The terminal reward of 0 indicates the goal was not achieved, but the steps confirm the key effects.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Keys Based on Split Cases

**Supported Rules:**
1. **Key K1 (Green) in Split Case:**  
   - When both green cards are in split positions (one in 1–3, one in 4–6), the left green card (from positions 1–3) moves to position 1, and the right green card (from positions 4–6) remains in its original position. The card originally at position 1 swaps with the left green card.  
   - **Applicability:** Observed in trajectory H19, step 1 (initial split of G59 at position 3 and G44 at 6).  
   - **Example:** Before: `["B24", "R39", "G59", "R81", "B38", "G44"]` → After: `["G59", "R39", "B24", "R81", "B38", "G44"]` (G59 moves to position 1, B24 swaps to position 3).

2. **Key K3 (Blue) in Split Case:**  
   - When both blue cards are in split positions (one in 1–3, one in 4–6), the left blue card (from positions 1–3) moves to position 2, and the right blue card (from positions 4–6) moves to position 4. The cards adjacent to the blue cards shift accordingly.  
   - **Applicability:** Observed in trajectory H19, steps 2–4 (split of B24 at position 3 and B38 at 5).  
   - **Example:** Before: `["G59", "R39", "B24", "R81", "B38", "G44"]` → After: `["R39", "B24", "R81", "B38", "G44", "G59"]` (B24 moves to 2, B38 moves to 4).

**Unresolved Cases:**  
- **K3 in Split Case (Further Steps):** The rule for subsequent presses (e.g., moving blue cards to positions 1 and 3) is not fully confirmed. The observed behavior in step 5 (final press) suggests additional shifts, but the exact pattern requires more data.  
- **Generalization:** Rules apply only to the split case as observed; other cases (BOTH_LEFT/BOTH_RIGHT) are not tested in this trajectory.

**Evidence:**  
- Trajectory H19 achieves the goal via K3 presses, confirming the split rules for K3.  
- The terminal reward (1) validates that the rules enable reaching the target state.  

**Note:** These rules are specific to the observed cases and may not apply universally. Alternative explanations (e.g., different rearrangement orders) are possible but not ruled out by the provided data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**  
For each key, the rearrangement depends on the **case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the cards of its associated color. The rules are as follows:  

1. **K1 (G):**  
   - **BOTH_LEFT:** Swap the two G cards with the two B cards in the right half.  
   - **SPLIT:** Swap the G card in the left half with the G card in the right half.  

2. **K2 (R):**  
   - **BOTH_LEFT:** Swap the two R cards with the two B cards in the right half.  
   - **SPLIT:** Swap the R card in the left half with the R card in the right half.  

3. **K3 (B):**  
   - **BOTH_RIGHT:** Swap the two B cards with the two G cards in the left half.  
   - **SPLIT:** Swap the B card in the left half with the B card in the right half.  

**Applicability:**  
- These rules are derived from trajectory **H20**, where key presses altered the queue by swapping cards of the key's color with corresponding cards in the opposite half (for BOTH_LEFT/BOTH_RIGHT) or swapping split cards (for SPLIT).  
- **Unresolved Cases:**  
  - The exact mechanism for **SPLIT** cases (e.g., how cards are identified for swapping) remains ambiguous, as the observed swaps may depend on additional factors not explicitly detailed in the trajectory.  
  - The rules assume that the "corresponding" cards in the opposite half are determined by their positions, but this requires further validation with additional examples.  

**Evidence:**  
- **Trajectory H20** confirms that pressing **K3** when both B cards are in the right half (BOTH_RIGHT) swaps them with G cards in the left half.  
- **K2** in BOTH_LEFT swaps R cards with B cards in the right half.  
- **K1** in SPLIT swaps G cards between halves.  

**Note:** This skill is based on the observed behavior in the provided trajectory and does not account for edge cases or alternative interpretations not tested here.
</trajectory_skill>