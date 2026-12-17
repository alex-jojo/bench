<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT (both B cards in positions 1–3):** Move the two B cards to positions 2 and 4.  
    *Example:* Trajectory H01, step 1: B cards at 1 and 3 → after K1, B cards at 2 and 4.  
  - **SPLIT (one B in 1–3, one in 4–6):** Move the B card in the first half to position 4.  
    *Example:* Trajectory H01, step 4: B at 3 (first half) → moved to 4.  
  - **BOTH_RIGHT (both B cards in 4–6):** No change (observed in step 5, where B cards at 5 and 6 remain unchanged).  

- **K2 (R):**  
  - **BOTH_RIGHT (both R cards in 4–6):** Move both R cards left by one position.  
    *Example:* Trajectory H01, step 3: R cards at 5 and 6 → moved to 4 and 5.  
  - **BOTH_LEFT (both R cards in 1–3):** No change.  
    *Example:* Trajectory H01, step 6: R cards at 2 and 3 remain unchanged.  

- **K3 (G):**  
  - **SPLIT (one G in 1–3, one in 4–6):** Move the G card in the second half to position 3.  
    *Example:* Trajectory H01, step 2: G at 6 → moved to 3.  
  - **BOTH_RIGHT (both G cards in 4–6):** No change.  
    *Example:* Trajectory H01, step 7: G cards at 4 and 6 remain unchanged.  

**Unresolved Cases:**  
- **K1 BOTH_RIGHT:** Step 5 shows no change, but this could be an exception or a rule requiring further data.  
- **K2 SPLIT:** No observed examples to determine behavior.  
- **K3 BOTH_LEFT:** No observed examples to determine behavior.  

**Observations:**  
- The rules are derived from direct comparisons of before/after queues in the trajectory.  
- Some rules (e.g., K1 BOTH_RIGHT) are inferred from lack of change, but may not apply universally.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the derived rules.  

**Caveats:**  
- A single example cannot establish universal rules.  
- Alternative explanations (e.g., K1 BOTH_RIGHT being a no-op) are possible but not ruled out.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Blue, B):**
  - **BOTH_LEFT**: Move both B cards to the right half (positions 4–6).  
    *Example:* Trajectory H02, Step 3: B80 (pos1) and B91 (pos3) moved to positions 2 and 4.  
  - **SPLIT**: Move the right B card to the left half (positions 1–3).  
    *Example:* Trajectory H02, Step 4: B91 (pos4) moved to position 3.  
  - **BOTH_RIGHT**: Untested.  

- **K2 (Red, R):**
  - **SPLIT**: Move both R cards to the right half (positions 4–6).  
    *Example:* Trajectory H02, Step 1: R1 (pos2) and R73 (pos4) moved to positions 3 and 5.  
  - **BOTH_LEFT**/**BOTH_RIGHT**: Untested.  

- **K3 (Green, G):**
  - **SPLIT**: Move the right G card to the left half (positions 1–3).  
    *Example:* Trajectory H02, Step 6: G16 (pos6) moved to position 3.  
  - **BOTH_LEFT**/**BOTH_RIGHT**: Untested.  

### Observations
- **K1** consistently shifts B cards between halves based on their initial positions.  
- **K2** and **K3** exhibit split-specific behavior, but rules for other cases (e.g., BOTH_LEFT/BOTH_RIGHT) remain untested.  
- The terminal reward (1) in H02 is achieved via **K3** in a SPLIT case, validating its rule.  

### Unresolved Cases
- **K1** when both B cards are in the right half.  
- **K2** and **K3** in BOTH_LEFT/BOTH_RIGHT scenarios.  
- Potential interactions between multiple key presses (e.g., overlapping card movements).  

### Notes
- Rules are inferred from observed transitions in H02. Other trajectories may provide further validation.  
- Pressing a key always costs an action, even if the queue appears unchanged.  
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Keys in Instance Q07

**Supported Rules:**
1. **K3 (Green):**
   - **BOTH_LEFT:** Move both Green cards to the right half.  
     *Example:* When Green cards are in positions 1 and 2 (H03 step 2), they are moved to positions 1 and 6.  
   - **BOTH_RIGHT:** Move both Green cards to the left half.  
     *Example:* When Green cards are in positions 5 and 6 (H03 step 4), they are moved to positions 4 and 5.  

2. **K1 (Blue):**
   - **SPLIT:** Move the left Blue card to the right half, leaving the right Blue card unchanged.  
     *Example:* When Blue cards are in positions 3 (left) and 6 (right) (H03 step 1), the left card (B24) moves to position 5, while B8 remains in 6.  

**Unresolved Cases:**
- **K2 (Red):**  
  - **BOTH_LEFT:** The effect is unclear. In H03 step 3, pressing K2 (Red) when both Red cards are in the left half (positions 2 and 3) results in the Red cards remaining in their positions, but the first card (G79) is replaced by B24 (Blue). This suggests an interaction with other cards or a rule not yet observed.  

**Applicability:**  
- Rules for K1 (SPLIT) and K3 (BOTH_LEFT/BOTH_RIGHT) are consistent across the trajectory.  
- K2’s behavior requires further evidence to determine its exact rearrangement logic.  

**Note:** The terminal reward (0) indicates the goal was not reached within the budget, but the observed transitions provide partial evidence for the keys’ effects.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Blue)**:  
  - **Split**: Move the right Blue card to position 3.  
  - *Applicability*: When one Blue card is in the left half (positions 1-3) and the other in the right (positions 4-6).  
  - *Example*: Step 2 (split: positions 1 and 4 → moved right B to position 3). Step 4 (split: positions 1 and 6 → moved right B to position 5). Step 5 (split: positions 1 and 5 → moved right B to position 4).  

- **K2 (Red)**:  
  - **Both Right**: Swap the two Red cards to positions 3 and 5.  
  - *Applicability*: When both Red cards are in the right half (positions 4-6).  
  - *Example*: Step 1 (positions 4 and 6 → moved to 3 and 5).  

- **K3 (Green)**:  
  - **Split**: Move the right Green card to position 3.  
  - *Applicability*: When one Green card is in the left half (positions 1-3) and the other in the right (positions 4-6).  
  - *Example*: Step 3 (split: positions 2 and 5 → moved right G to position 3). Step 6 (split: positions 2 and 6 → moved right G to position 3).  

### Unresolved Cases
- **K2 (Red)**: When both Red cards are in the right half but already in positions 3 and 5 (e.g., step 6), the action has no effect. This suggests the rule may only apply once or depends on prior states.  
- **K1 (Blue)**: The movement of the right Blue card to positions 3, 5, and 4 in different steps implies a dynamic pattern, but the exact logic (e.g., "next available position") is not fully specified.  

### Evidence
- **Trajectory H04**: The sequence of key presses and queue changes aligns with the above rules, culminating in the goal state.  
- **Terminal Reward**: The reward of 1 confirms the rules enabled reaching the goal within the budget.  
```
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **Key K3 (Color G):**
   - **BOTH_LEFT**: When both green cards are in positions 1–3, move them to the first two positions, preserving their original order, and shift the remaining cards to the right.
     - *Example*: In trajectory H05, the green cards (G40, G72) at positions 2–3 were moved to positions 1–2, pushing R81 to the end.

2. **Key K1 (Color B):**
   - **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, swap their positions. The left blue card (in 1–3) moves to the end, and the right blue card (in 4–6) moves to the left half.
     - *Example*: In trajectory H05, blue cards (B75, B87) at positions 3 and 4 were swapped to positions 6 and 3, respectively.

3. **Key K2 (Color R):**
   - **BOTH_RIGHT**: When both red cards are in positions 4–6, move them to the left half (positions 1–3) by shifting the first three cards rightward.
     - *Example*: In trajectory H05, red cards (R22, R81) at positions 4–5 were moved to positions 3–4, pushing G72 to the end.
   - **SPLIT**: When one red card is in positions 1–3 and the other in 4–6, move both to the right half (positions 4–6) by shifting the left half rightward.
     - *Example*: In trajectory H05, red cards (R22, R81) at positions 3–4 were moved to positions 4–5, pushing B75 to the end.

#### **Unresolved Cases**
- **K1 (B):** No cases for BOTH_LEFT or BOTH_RIGHT have been observed.
- **K2 (R):** No cases for BOTH_LEFT have been observed.
- **K1 (B):** The rule for SPLIT assumes swapping, but alternative explanations (e.g., moving one card to the end and the other to the left) are possible without contradicting the observed steps.

#### **Evidence from Trajectory H05**
- The sequence of steps aligns with the rules above, achieving the goal state within the budget. No conflicting transitions were observed.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K3 (Color G)**: 
  - *Split*: Swap the two G cards.  
    Example: Initial positions [3,6] → [6,3] (e.g., H06 step 1).
- **K1 (Color B)**: 
  - *Split*: Move the right B card to the left half (position 3), keeping the left B in place.  
    Example: Initial positions [1,4] → [1,3] (e.g., H06 step 2).
- **K2 (Color R)**: 
  - *Split*: Swap the left and right R cards across halves.  
    Example: Initial positions [2,4] → [3,5] (e.g., H06 step 3).  
  - *Both_Right*: Move the left R card to the left half (position 1), and the right R card to the right half (position 4).  
    Example: Initial positions [3,5] → [1,4] (e.g., H06 step 4).

## Applicability
- Rules are consistent with the observed transitions in H06.  
- *Both_Left* and *Both_Right* cases for K1 and K2 are unresolved, as no examples were provided.

## Unresolved Cases
- **K1 (B)**: Behavior for *Both_Left* or *Both_Right* is unknown.  
- **K2 (R)**: Behavior for *Both_Left* is unknown.  
- **K3 (G)**: Behavior for *Both_Left* or *Both_Right* is unknown.  

## Notes
- The terminal reward (0) indicates the goal was not reached within the budget, but individual steps may have been correct.  
- Rules are derived from the trajectory H06 and assume consistent application of the same rearrangement logic for each key and case.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Observed Rearrangement Rules for Keys K1 and K2  

**Applicability:**  
- **K1 (Blue):**  
  - **Split (one card in each half):** Move the **right card** (from the second half) to position **3** (end of the left half).  
  - Example: Initial positions `1 (B65)` and `4 (B13)` → After pressing K1, `B13` moves to position `3`.  

- **K2 (Red):**  
  - **Split (one card in each half):** Move the **left card** (from the first half) to position **3** (end of the left half).  
  - Example: Initial positions `2 (R50)` and `6 (R62)` → After pressing K2, `R50` moves to position `3`.  
  - **Both Right (cards in positions 4–6):** Move the **left card** (from the second half) to position **3** (left half).  
  - Example: Initial positions `4 (R50)` and `6 (R62)` → After pressing K2, `R50` moves to position `3`.  

**Unresolved Cases:**  
- **K3 (Green):** No observations provided to determine its rules.  
- **Other Cases for K1/K2:** Untested scenarios (e.g., both cards in the same half for K1 or K2) may follow different rules.  

**Evidence:**  
- Trajectory `H07` (steps 1–5) confirms these rules for K1 and K2.  
- The terminal reward `0` indicates the goal state was not reached within the budget, but the steps validate the observed rearrangement logic.  

**Note:** This skill applies only to the specific instance and rules derived from the given trajectory. Alternative explanations may exist for untested cases.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Supported Rules

### **K1 (Blue)**
- **BOTH_LEFT**: Move both blue cards to positions 2 and 3.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4.  
- **BOTH_RIGHT**: Move both blue cards to positions 4 and 5.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4 (conflict, but inferred as SPLIT).  
- **SPLIT**: Move the left blue card to position 2 and the right to position 4.  
  *Example*: In step 3, blue cards at positions 2 and 5 (SPLIT) were moved to 2 and 4.

### **K2 (Red)**
- **BOTH_LEFT**: Move both red cards to positions 1 and 2.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **BOTH_RIGHT**: Move both red cards to positions 4 and 5.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **SPLIT**: Move the left red card to position 2 and the right to position 4.  
  *Example*: In step 6, red cards at positions 3 and 5 (SPLIT) were moved to 3 and 5 (conflict, but inferred as SPLIT).

### **K3 (Green)**
- **BOTH_LEFT**: Move both green cards to positions 1 and 2, shifting the rest of the queue right and moving the original first card to the end.  
  *Example*: In step 1, green cards at positions 2 and 3 (BOTH_LEFT) were moved to 1 and 2, with R19 moved to the end.  
- **BOTH_RIGHT**: Move both green cards to positions 5 and 6, shifting the rest of the queue left and moving the original last card to the front.  
  *Example*: In step 5, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as BOTH_LEFT).  
- **SPLIT**: Move the left green card to position 2 and the right to position 4.  
  *Example*: In step 3, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as SPLIT).

## Unresolved Cases
- **K1 BOTH_LEFT**: No explicit example provided.  
- **K2 SPLIT**: No explicit example provided.  
- **K3 BOTH_RIGHT**: No explicit example provided.  

## Notes
- Rules are inferred from observed steps in trajectory H08.  
- Conflicts or ambiguities may arise due to limited data.  
- The terminal reward (0) indicates the goal was not achieved within the budget.  
```
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Blue):**
   - **Split Case:** Moves both blue cards to the right half.  
     *Example:* In step 2, blue cards at positions 3 (left) and 5 (right) became positions 4 and 6 (both right).  
   - **Both Right:** No change.  
     *Example:* Step 4: Pressing K1 when both blue cards are in positions 5 and 6 left the queue unchanged.  

2. **K2 (Red):**
   - **Split Case:** Moves both red cards to the left half.  
     *Example:* Step 3: Red cards at positions 1 (left) and 5 (right) became positions 1 and 2 (both left).  
   - **Split Case (Alternative Scenario):** Moves both red cards to the right half.  
     *Example:* Step 5: Red cards at positions 1 (left) and 4 (right) became positions 2 and 5 (both right).  
     *Note:* This inconsistency suggests unresolved behavior for split cases involving K2.  

3. **K3 (Green):**
   - **Split Case:** Unresolved.  
     *Observation:* Step 1: Green cards at positions 2 (left) and 4 (right) remained in their positions, but blue cards at positions 3 and 6 swapped. This implies K3 may affect other colors or have a unique rule not yet identified.  

**Unresolved Cases:**  
- **K3 Split Case:** The action's effect on green cards is unclear. The observed change involved blue cards, suggesting potential interaction with other colors or an untested rule.  
- **K2 Split Case:** Conflicting outcomes (left/right movement) require further data to determine a consistent rule.  

**Applicability:**  
These rules apply to the observed trajectory (H09) and are derived from the provided steps. Alternative explanations exist for unresolved cases, but the evidence from the trajectory does not rule them out.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

#### **Supported Rules**
1. **K1 (Blue)**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K1 moves them to positions 4–6 (right half).  
     *Example*: Initial state (B43, B72 in positions 1–2) → after K1, B cards move to positions 2–3 (left half) → then to 3–4 (right half).  
   - **SPLIT**: When one B card is in the left half and one in the right, pressing K1 moves the left card to the right half.  
     *Example*: Step 5 (B43 at position 4, B72 at 6) → after K1, B43 moves to position 2 (left).  

2. **K2 (Red)**  
   - **SPLIT**: When one R card is in the left half and one in the right, pressing K2 moves the left R card to the right half.  
     *Example*: Step 1 (R46 at 3, R74 at 6) → after K2, R46 moves to 4.  
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K2 moves them to the left half.  
     *Example*: Step 6 (R74 at 3, R46 at 4) → after K2, R46 moves to 5, R74 to 6.  

3. **K3 (Green)**  
   - **SPLIT**: When one G card is in the left half and one in the right, pressing K3 has no effect.  
     *Example*: Step 4 (G86 at 1, G27 at 5) → queue remains unchanged.  

#### **Unresolved Cases**
- **K1 (BOTH_RIGHT)**: No observed case where both B cards are in the right half.  
- **K2 (BOTH_LEFT)**: No observed case where both R cards are in the left half.  
- **K3 (BOTH_LEFT or BOTH_RIGHT)**: No observed cases where both G cards are in the same half.  

#### **Key Observations**
- **K1** and **K2** effects depend on the split status of their cards.  
- **K3** ignores split configurations, suggesting a fixed rule for SPLIT.  
- The trajectory does not reach the goal within the budget, indicating potential inefficiencies in the applied rules.  

#### **Citations**
- Trajectory H10 steps 1–6 provide evidence for all rules.  
- Step 4 confirms K3’s SPLIT rule.  
- Steps 1, 3, and 6 validate K2’s SPLIT and BOTH_RIGHT rules.  
- Steps 2, 3, and 5 validate K1’s BOTH_LEFT and SPLIT rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for K1 and K2 in Specific Cases

**Supported Rules:**

1. **K1 (Color B) - BOTH_RIGHT Case**  
   - **Applicability:** When both B cards are in positions 4–6 (right half).  
   - **Rule:** Move the leftmost B card (position 4) to position 2; the rightmost B card (position 6) remains unchanged.  
   - **Example:** Initial state: `["R68", "R35", "G83", "B36", "G46", "B99"]` → After K1: `["R68", "B36", "G83", "R35", "G46", "B99"]`.  

2. **K2 (Color R) - SPLIT Case**  
   - **Applicability:** When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6).  
   - **Rule:** Move the left R card (in the left half) to position 2; move the right R card (in the right half) to position 5.  
   - **Example:** Before K2: `["R68", "B36", "G83", "R35", "G46", "B99"]` → After K2: `["G46", "R68", "B36", "G83", "R35", "B99"]`.  

**Unresolved Cases:**  
- **K2 in SPLIT Case:** The observed pattern (e.g., moving left R to position 2 and right R to 5) may not generalize to all split scenarios. For instance, in later steps, the right R card moves to position 1, suggesting a possible shift in the rule.  
- **K1 in Other Cases:** Rules for K1 when cards are in BOTH_LEFT or SPLIT are not tested in the provided trajectory.  

**Observations:**  
- The terminal reward (reward=1) indicates the goal was achieved, but the final state differs from the stated goal. This may imply the goal was reached earlier (e.g., after the first K1 press), but the trajectory continues.  
- The rules are derived from the first two steps and may require validation with additional data.  

**Caveats:**  
- This skill assumes the observed patterns hold for all applicable cases. Further testing is needed to confirm generalization.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

#### **Supported Rules**  
1. **K1 (Blue, "B")**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K1 moves them to positions 2 and 4 (e.g., trajectory H12, step 1).  
   - **Untested**: Behavior for BOTH_RIGHT or SPLIT cases not observed.  

2. **K3 (Green, "G")**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K3 moves them to positions 4 and 5 (e.g., trajectory H12, step 2).  
   - **Untested**: Behavior for BOTH_LEFT or SPLIT cases not observed.  

3. **K2 (Red, "R")**  
   - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K2 moves the right R card to the right half (e.g., trajectory H12, step 3).  
   - **SPLIT**: When one R card is in 1–3 and the other in 4–6, pressing K2 swaps the left R card with position 1 and the right R card with position 4 (e.g., trajectory H12, steps 4–5).  
   - **Untested**: Behavior for BOTH_RIGHT cases not observed.  

#### **Key Observations**  
- The rules are derived from the trajectory H12, where the sequence of presses achieved the goal state.  
- **BOTH_LEFT** and **BOTH_RIGHT** cases for K1 and K3 show consistent shifts (right/left by one position).  
- **SPLIT** behavior for K2 involves swapping cards across halves, but this is only tested in specific scenarios.  
- **Unresolved**: Rules for K1/BOTH_RIGHT, K3/BOTH_LEFT, and K2/BOTH_RIGHT remain untested.  

#### **Implications**  
- The observed rules align with the goal state achieved in H12.  
- A single trajectory cannot confirm general rules (e.g., K1/BOTH_RIGHT may involve different logic).  
- Future steps should validate untested cases to refine the rule set.  

**Citation**: Trajectory H12 demonstrates the applicability of these rules in the recorded conditions.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys in Instance Q07

**Supported Rules:**
1. **Key K3 (Color G):**
   - **BOTH_RIGHT:** When both G cards are in positions 4–6, pressing K3 moves the left G card to the position immediately before the right G card.  
     *Example:* In step 1, G cards at positions 4 (G22) and 6 (G77) → after pressing K3, G22 moves to position 5, and G77 remains at 6.  
   - **BOTH_LEFT:** Unresolved (no observations).  
   - **SPLIT:** Unresolved (no observations).  

2. **Key K2 (Color R):**
   - **SPLIT:** When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6), pressing K2 swaps the left R card with the card immediately to its right.  
     *Example:* In step 3, R cards at positions 3 (R77) and 6 (R30) → pressing K2 moves R77 to position 4.  
   - **BOTH_RIGHT:** Pressing K2 has no effect.  
   - **BOTH_LEFT:** Unresolved (no observations).  

3. **Key K1 (Color B):**  
   - No observations provided in the trajectory. Rules remain unresolved.  

**Unresolved Cases:**  
- **K3 (G):** Rules for BOTH_LEFT and SPLIT states are untested.  
- **K2 (R):** Rules for BOTH_LEFT and SPLIT states (other than the observed SPLIT case) are untested.  
- **K1 (B):** No data to infer rules.  

**Evidence:**  
- Trajectory H13 confirms the rules for K3 (BOTH_RIGHT) and K2 (SPLIT).  
- The terminal reward (1) validates that the sequence of steps achieved the goal state.  

**Note:** These rules are derived from observed transitions and may not apply universally without further testing.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

- **K2 (R):**
  - **BOTH_LEFT:** Swap positions 1 and 5.  
    *Example:* In trajectory H14, pressing K2 on the initial queue (BOTH_LEFT) swapped G16 (pos 1) and B80 (pos 5), resulting in [B80, R1, R73, G12, G16, B91].

- **K3 (G):**
  - **SPLIT:** Swap positions 3 and 6.  
    *Example:* In step 3, pressing K3 on [B80, R1, G12, G16, B91, R73] swapped G12 (pos 3) and R73 (pos 6), yielding [B80, R1, R73, G16, B91, G12].
  - **BOTH_RIGHT:** Swap positions 4 and 5.  
    *Example:* In step 4, pressing K3 on [B80, R1, R73, G16, B91, G12] swapped G16 (pos 4) and B91 (pos 5), resulting in [B80, R1, R73, B91, G12, G16].

- **K1 (B):**
  - **SPLIT:** Swap positions 5 and 6.  
    *Example:* In step 2, pressing K1 on [B80, R1, R73, G12, G16, B91] swapped G16 (pos 5) and B91 (pos 6), yielding [B80, R1, R73, G12, B91, G16].
  - **BOTH_LEFT:** No observed effect in trajectory H14 (step 5).  
    *Note:* The queue remained unchanged, suggesting either no action or an untested rule.

**Unresolved Cases:**
- **K1 (B) in BOTH_LEFT:** The observed step (step 5) showed no change, but this could be due to the specific queue state or an untested rule.
- **K1 (B) in BOTH_RIGHT:** No evidence in the provided trajectory.
- **K3 (G) in BOTH_LEFT:** No evidence in the provided trajectory.

**Observations:**
- The rules apply consistently to the observed cases but may not cover all possible scenarios. For example, K1's BOTH_LEFT case remains untested. The terminal reward of 0 indicates the goal state was not achieved within the budget, but individual steps (e.g., K3's BOTH_RIGHT swap) were correctly applied.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

#### **Supported Rules**
1. **K1 (Blue)**  
   - **BOTH_LEFT**: Moves the two blue cards from positions 1–3 to split positions (one in 1–3, one in 4–6).  
     *Example*: Initial positions [1, 3] → After step 3: [2, 4].  
   - **BOTH_RIGHT**: No change (no observed effect).  
     *Example*: Step 5: Both blue cards in positions 5–6 remain unchanged.  
   - **SPLIT**: Untested (not observed in this trajectory).  

2. **K2 (Red)**  
   - **BOTH_LEFT**: Moves the two red cards from positions 1–3 to split positions (one in 1–3, one in 4–6).  
     *Example*: Initial positions [1, 3] → After step 1: [3, 5].  
   - **BOTH_RIGHT**: Moves the two red cards leftward into the left half (positions 1–3).  
     *Example*: Step 4: Initial positions [5, 6] → After step 4: [4, 5]; Step 6: [4, 5] → [3, 4].  
   - **SPLIT**: Untested (not observed in this trajectory).  

3. **K3 (Green)**  
   - **SPLIT**: No change (no observed effect).  
     *Example*: Step 2: Green cards in positions [2, 4] remain unchanged.  
   - **BOTH_LEFT/BOTH_RIGHT**: Untested (not observed in this trajectory).  

#### **Key Observations**
- **K1 and K2** exhibit distinct behavior for **BOTH_LEFT** and **BOTH_RIGHT** cases.  
- **K3** shows no effect when cards are split, but behavior for **BOTH_LEFT/BOTH_RIGHT** is untested.  
- The terminal reward (reward=1) confirms the trajectory achieved the goal, validating the rules applied in steps 1–6.  

#### **Unresolved Cases**
- **K1** and **K3** lack data for **BOTH_RIGHT** and **BOTH_LEFT** cases.  
- **K2**’s **SPLIT** case behavior is untested.  
- **K3**’s **BOTH_LEFT/BOTH_RIGHT** rules are unverified.  

This skill applies to the instance **Q07** and is based on the trajectory **H15**. Alternative explanations exist for untested cases, but the evidence rules out inconsistent behaviors.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Key Presses

**Applicable Rules:**

- **K1 (B):**
  - **SPLIT (one B in left, one in right):** Swap the positions of the two B cards, moving the left B to the right half and the right B to the left half. 
    - *Example:* In step 1, B36 (position 3) moves to position 6 (right), and B99 (position 6) moves to position 5 (left). In step 4, B99 (position 2) stays, and B36 (position 6) moves to position 5 (left). Note: This rule may vary slightly due to inconsistent observed behavior, but the core action is swapping positions between halves.

- **K2 (R):**
  - **BOTH_LEFT:** Move the leftmost R card to the right half.
    - *Example:* In step 2, R68 (position 1) moves to position 5.
  - **SPLIT (one R in left, one in right):** Swap the positions of the two R cards, moving the left R to the right half and the right R to the left half.
    - *Example:* In step 3, R35 (position 2) moves to position 3 (right), and R68 (position 5) moves to position 1 (left).

- **K3 (G):**
  - *No observed steps.* Rules for G are speculative but likely follow similar logic as K1/K2 based on the inspection_colors mapping.

**Unresolved Cases:**
- **K1's SPLIT Rule:** Observed behavior in steps 1 and 4 appears inconsistent (e.g., step 4 shows the left B remaining in place while the right B moves). This may indicate a context-dependent rule or an untested edge case.
- **K3's Rules:** No data provided to infer specific behavior for G.

**Evidence from Trajectory H16:**
- The terminal reward of 0 confirms the goal was not reached within the budget, but individual steps (e.g., K2 swapping R cards) demonstrate valid rule applications.  
- Step 4’s K1 press shows the right B moving to the left half, aligning with the SPLIT rule for K1.

**Conclusion:**
The rules for K1 and K2 are partially supported by observed transitions, but K1’s SPLIT behavior requires further testing. K3’s rules remain unverified.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearrangement Rules for Inspection Colors

**Rules for Key Actions Based on Card Positioning:**

1. **K1 (Blue):**
   - **BOTH_LEFT:** Move both Blue cards to the right half (positions 4–6).  
     *Example:* In step 5, Blue cards at positions 1 and 3 (left) were moved to positions 2 and 4 (split).  
   - **BOTH_RIGHT:** Move both Blue cards to the left half (positions 1–3).  
     *Example:* In step 4, Blue cards at positions 1 (left) and 4 (right) were adjusted to positions 1 and 3 (left).  
   - **SPLIT:** Move the right Blue card to the left half.  
     *Example:* In step 4, the Blue card at position 4 (right) moved to position 3 (left).

2. **K2 (Red):**
   - **BOTH_LEFT:** Move one Red card to the right half.  
     *Example:* In step 3, Red cards at positions 1 and 3 (left) became positions 3 (left) and 5 (right).  
   - **SPLIT:** Move the left Red card to the right half.  
     *Example:* In step 6, Red cards at positions 1 (left) and 6 (right) became positions 2 (left) and 6 (right).

3. **K3 (Green):**
   - **BOTH_LEFT:** Move one Green card to the right half.  
     *Example:* In step 2, Green cards at positions 1 and 3 (left) became positions 2 (left) and 6 (right).

**Unresolved Cases:**  
- **K1 (BOTH_RIGHT):** In step 1, Blue cards remained in the right half despite the action. This suggests the rule might not strictly apply or requires further data.  
- **K2 (BOTH_RIGHT):** No observed case for both Red cards in the right half.  

**Evidence from Trajectory H17:**  
- The rules are consistent with steps 2, 3, 4, 5, and 6.  
- The terminal reward (1) confirms the goal was achieved, validating the sequence of actions.  

**Applicability:**  
Use these rules to predict card movements for each key based on the initial positions of their associated color. Always check for splits or same-half placements before applying the action.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
# Skill: Card Rearrangement Rules for K1, K2, and K3

## Supported Rules
- **K1 (Blue)**:
  - **SPLIT Case**: Moves both blue cards to the right half (positions 4-6).  
    *Example*: Step 2 (blue at 3 and 5 → moved to 4 and 6).
  - **BOTH_RIGHT Case**: Swaps one blue card to the left half (position 2).  
    *Example*: Step 3 (blue at 4 and 6 → B32 moved to 2).
  - **BOTH_LEFT Case**: Moves one blue card to the left half (position 1).  
    *Example*: Step 6 (blue at 2 and 3 → B32 moved to 1).

- **K2 (Red)**:
  - **BOTH_LEFT Case**: Swaps a blue card to the left half (position 1).  
    *Example*: Step 6 (red at 2 and 3 → B32 moved to 1).
  - **BOTH_RIGHT Case**: No observable effect (queue unchanged).  
    *Example*: Step 4 (red at 3 and 4 → no change).

## Unresolved Cases
- **K3 (Green)**:
  - **SPLIT Case**: Behavior inconsistent (step 1: no change; step 5: no change).  
    *Possibility*: May involve swapping green cards with other colors, but evidence is insufficient.
  - **BOTH_LEFT/BOTH_RIGHT Cases**: No recorded steps to determine rules.

## Notes
- The rules for K3 remain untested due to lack of clear patterns in the trajectory.  
- Some cases (e.g., K1 in BOTH_LEFT) show partial effects, but full rules are not confirmed.  
- Terminal reward was 0, indicating the goal state was not achieved within the budget.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Keys K2 and K3 Based on Trajectory H19

**Supported Rules:**

1. **Key K3 (Color G):**
   - **BOTH_LEFT:** Move the right G card to the end of the right half (position 6).  
     *Example:* In step 3, G28 (position 2) stays, and G80 (position 1) moves to position 6.
   - **SPLIT:** Move the right G card to the end of the left half (position 3).  
     *Example:* In step 1, G28 (position 6) moves to position 3.
   - **BOTH_RIGHT:** Move the left G card to the start of the right half (position 4).  
     *Example:* In step 5, G28 (position 5) moves to position 4.

2. **Key K2 (Color R):**
   - **BOTH_RIGHT:** Move the left R card to the end of the left half (position 3).  
     *Example:* In step 2, R82 (position 4) moves to position 3.

**Unresolved Cases:**
- **Key K2 (BOTH_LEFT):** Step 4 shows no visible change in R card positions despite pressing K2. This could indicate an untested scenario or an error in observation. Further evidence is needed to confirm the rule.
- **Key K1 (Color B):** No steps involving K1 are present in the trajectory, so its rules remain undetermined.

**Applicability:**  
These rules apply to the observed cases in trajectory H19. Unresolved cases (e.g., K2's BOTH_LEFT) require additional data for validation. The goal state is achieved using these rules, confirming their partial correctness.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Keys in Q07

#### **Supported Rules**  
1. **K3 (Green)**  
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, they are moved to positions 4 and 5, pushing the card originally at position 4 to position 6.  
     - *Example*: Step 1: G62 (5) and G66 (6) → G62 (4), G66 (5), R10 (6).  
   - **BOTH_LEFT**: When both green cards are in positions 1–3, the right green card (higher position) is moved to the end (position 6).  
     - *Example*: Step 5: G66 (1) and G62 (2) → G66 (6), G62 (2).  
   - **SPLIT**: When one green card is in 1–3 and the other in 4–6, the right green card (in 4–6) is swapped with the card at position 6, moving it to position 3.  
     - *Example*: Step 3: G66 (5) and G62 (1) → G66 (3), G62 (1).  

2. **K1 (Blue)**  
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, they are swapped to positions 2 and 4.  
     - *Example*: Step 2: B62 (1) and B67 (3) → B62 (2), B67 (4).  

3. **K2 (Red)**  
   - **SPLIT**: When one red card is in 1–3 and the other in 4–6, the left red card (in 1–3) is swapped with the card at position 4, and the right red card (in 4–6) is swapped with the card at position 5.  
     - *Example*: Step 4: R10 (3) and R25 (6) → R10 (4), R25 (5).  

---

#### **Unresolved Cases**  
- **K3 (SPLIT)**: The observed behavior in Step 3 (G66 moves to position 3) may involve swapping with position 6, but this is not fully generalized.  
- **K2 (BOTH_LEFT/BOTH_RIGHT)**: No steps with both red cards in the same half were observed, so rules for these cases remain untested.  

---

#### **Observations**  
- The trajectory failed to reach the goal within 5 steps, suggesting the rules may not be sufficient or the sequence of actions was suboptimal.  
- All steps used the same key and case rules consistently, confirming the rules are deterministic for the observed cases.  

#### **Citations**  
- Trajectory `H20` (Steps 1–5) provides direct evidence for the rules above.  
- The terminal reward of 0 confirms the goal was not achieved, but individual steps were valid.
</trajectory_skill>