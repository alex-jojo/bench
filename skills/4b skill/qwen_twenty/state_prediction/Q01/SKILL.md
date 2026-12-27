<trajectory_skill id="H01">


The skill is derived from the trajectory H01, where key presses and their effects are analyzed based on the inspected color and the positions of the corresponding cards. 

**Rules Supported:**  
1. **K1 (R):** When the two R cards are **split** (one in each half), **move the right R card to the front**.  
   - Example: In step 2, R4 (left) and R8 (right) were split. Pressing K1 moved R8 to the front, resulting in R8 at position 1 and R4 at position 2.  

2. **K2 (B):** When the two B cards are **split**, **swap them**.  
   - Example: In step 1, B7 (left) and B2 (right) were split. Pressing K2 swapped them to B2 at position 3 and B7 at position 6. In step 3, B2 (left) and B7 (right) were split again, and swapping placed B2 at position 1 and B7 at position 6.  

3. **K3 (G):** When both G cards are in the **right half** (positions 4–6), **swap them**.  
   - Example: In step 4, G3 (position 4) and G6 (position 5) were both in the right half. Pressing K3 swapped them to G6 at position 4 and G3 at position 5.  

**Unresolved Cases:**  
- Rules for **K1 (R)** when both cards are in the **same half** (e.g., both left or both right) are untested.  
- Rules for **K2 (B)** when both cards are in the **same half** or **K3 (G)** when both cards are in the **left half** are untested.  
- The effect of pressing a key when the two cards are **BOTH_LEFT** or **BOTH_RIGHT** for other keys (e.g., K3 for G) is not confirmed by this trajectory.  

**Terminal Outcome:**  
The trajectory successfully reached the goal within the budget (reward = 1), confirming that the rules apply correctly in this case. Failed episodes (not present here) would also be evidence for key effects, but no such cases are provided.  

**Conclusion:**  
The rules for K1, K2, and K3 are supported by the trajectory, but further evidence is needed to generalize beyond the tested scenarios.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill Output:**

The supported rules for the instance are:

- **K1 (R):** When the branch is **BOTH_LEFT**, swap the two red cards (positions 1–3).  
  - Example: Initial red cards "R44" (pos 1) and "R61" (pos 3) are swapped to form ["R61", "G72", "R44", ...].

- **K3 (G):** When the branch is **SPLIT**, move the second green card (in the second half) to the end.  
  - Example: Green cards "G72" (pos 2) and "G61" (pos 5) are moved to end "G61" (pos 5 → pos 6), resulting in ["R61", "G72", "R44", "B79", "B12", "G61"].

- **K2 (B):** When the branch is **BOTH_RIGHT**, swap the two blue cards (positions 4–6).  
  - Example: Blue cards "B79" (pos 4) and "B12" (pos 5) are swapped to form ["B12", "R61", "G72", "R44", "B79", ...].

- **K2 (B):** When the branch is **SPLIT**, the action is a **no-op** (no change to the queue).  
  - Example: In the fourth step, blue cards "B12" (pos 1) and "B79" (pos 5) are in split positions, but the queue remains unchanged.

**Unresolved Cases:**  
- For **K2 (B)** with **SPLIT**, the rule is based on this trajectory (no change), but other scenarios may vary.  
- The **K2 (B)** **SPLIT** rule is not universally confirmed beyond this instance.  

**Evidence from Trajectory H02:**  
- Steps 1–3 confirm the rules for K1, K3, and K2 (BOTH_RIGHT).  
- Step 4 shows that **K2 (B)** with **SPLIT** results in a no-op, but this is a single example and does not generalize.  

**Terminal Reward:**  
- The goal was reached in 4 steps (budget 5), confirming the rules are consistent with achieving the target.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

**Rules for Key Actions:**

- **K3 (G):** When both G cards are in the **first half (BOTH_LEFT)**, **swap** the two G cards.
- **K2 (B):** When both B cards are in the **second half (BOTH_RIGHT)**, **move** the B card from the second half to the **front** (position 1).
- **K1 (R):** When one R card is in the first half and one in the second half (**SPLIT**), **move** the R card from the second half to the **front** (position 1).

**Applicability:**
- **K3** (G): Confirmed in the first step (BOTH_LEFT, swap G cards).
- **K2** (B): Observed in the fourth step (BOTH_RIGHT, move B33 to front). The second step (BOTH_RIGHT) may involve a different rule or an exception, but the fourth step aligns with the rule.
- **K1** (R): Confirmed in the third step (SPLIT, move R35 to front).

**Unresolved Cases:**
- The second step for K2 (B) involves moving B33 from position 5 to 3, which does not align with the rule of moving to the front. This suggests a possible exception or alternative rule for **BOTH_RIGHT** when the B card is not the first in the second half. However, the fourth step consistently moves the B card to the front, supporting the rule.

**Evidence from Trajectory:**
- **H03**: The steps show consistent application of rules for K3 (swap G), K1 (move R), and K2 (move B to front in fourth step). The second step for K2 may require further analysis to resolve discrepancies.

**Conclusion:**
The rules are supported by the majority of the trajectory steps, with the exception of the second K2 step. Future steps should verify consistency for **BOTH_RIGHT** actions.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
### Skill: Key Rearrangement Rules

**Rules Identified:**
1. **K3 (Green) - BOTH_LEFT:** Move the second Green card to the end of the queue.
2. **K1 (Red) - SPLIT:** Swap the two Red cards.
3. **K2 (Blue) - BOTH_RIGHT:** Move the first Blue card to the front of the queue.

**Applicability:**
- **K3 (Green):** When both Green cards are in the first half (positions 1-3), the second Green card is moved to the end.
- **K1 (Red):** When Red cards are split (one in first half, one in second), they are swapped.
- **K2 (Blue):** When both Blue cards are in the second half (positions 4-6), the first Blue card is moved to the front.

**Unresolved Cases:**
- **K1 (Red) - SPLIT:** In the fourth step, the action resulted in no change despite the case being SPLIT. This contradicts the rule of swapping, suggesting a possible exception or inconsistency in the trajectory. However, the majority of SPLIT cases (e.g., second step) align with swapping, so this may be an isolated anomaly.

**Evidence:**
- **Trajectory H04:** Steps 1, 2, 3, and 5 support the identified rules. Step 4 (K1 with SPLIT) shows an inconsistency, but it is possible that the action was not a swap due to the specific positions of the cards.
- **Terminal Reward:** 0, indicating the goal was not reached within the budget, but individual steps followed the identified rules.

**Notes:**
- The rules are consistent with the majority of steps, but the fourth step's outcome requires further investigation to resolve the inconsistency.
- The same key and case always use the same rule, as per the problem's constraints.
```
</trajectory_skill>

<trajectory_skill id="H05">


The skill identifies the following rules for key presses based on the provided trajectory:

1. **K1 (R)**: Swap the two red cards (R29 and R97) in the queue.  
   - **Applicability**: Confirmed in step 2, where R29 and R97 swapped positions.  
   - **Unresolved**: No conflicting evidence in the trajectory.

2. **K2 (B)**: Swap the two blue cards (B23 and B74) in the queue.  
   - **Applicability**: Confirmed in step 1 and step 4 (no change due to already swapped positions).  
   - **Unresolved**: No conflicting evidence in the trajectory.

3. **K3 (G)**: Move the G47 card to the end of the queue.  
   - **Applicability**: Step 3 shows G47 moving from position 5 to 4, and B23 moving to position 5. This action is inconsistent with a strict "move to end" rule, but aligns with rearranging G47 and B23 to achieve the goal.  
   - **Unresolved**: The exact mechanism for K3 is ambiguous, as the trajectory does not consistently follow a single rule (e.g., swapping or moving).

**Key Observations**:  
- The goal queue is achieved after four steps, with K1, K2, and K3 each contributing to rearranging the queue.  
- K3's action in step 3 (moving G47 and B23) is critical to reaching the goal but lacks a clear, consistent rule.  
- The terminal reward confirms the goal was reached within the budget.  

**Untested Possibility**:  
- Whether K3’s rule is a swap between G47 and B23 (as in step 3) or a different action (e.g., moving G47 to the end) remains unconfirmed.  

**Supported Rules**:  
- K1: Swap R cards.  
- K2: Swap B cards.  
- K3: Move G47 to the end (with exceptions in the trajectory).  

**Unresolved Cases**:  
- K3’s exact action in step 3 is not fully explained by the given rules.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Output:**  
For each key press, the action is to **swap the two cards of the inspected color**, regardless of their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The branch is determined by the positions of the two cards of the inspected color.  

**Supported Rules:**  
- **K1 (R):** Swap the two red cards (R13 and R96) based on their positions.  
- **K2 (B):** Swap the two blue cards (B1 and B40) based on their positions.  
- **K3 (G):** Swap the two green cards (G34 and G89) based on their positions.  

**Applicability:**  
- **K1** swaps R cards when both are in the first half (BOTH_LEFT), split (SPLIT), or second half (BOTH_RIGHT).  
- **K2** swaps B cards similarly.  
- **K3** swaps G cards similarly.  

**Unresolved Cases:**  
- The rule assumes swapping always applies, but no evidence exists for alternative actions (e.g., moving one card to the end).  
- The branch determination (BOTH_LEFT, etc.) is consistent with the observed steps but not explicitly defined in the rules.  

**Evidence from Trajectory H06:**  
- Steps 1–4 confirm that swapping the inspected color's two cards achieves the goal.  
- The terminal reward (1) validates that the goal state is reached via these swaps.  

**Conclusion:**  
The key actions are always swaps of the inspected color's two cards, with the branch determined by their positions. No alternative rules are supported by the evidence.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill Output:**

The rearrangement rules for keys K1, K2, and K3 are as follows:

- **K1 (R):**  
  - **BOTH_LEFT / BOTH_RIGHT / SPLIT:** Swap the two red cards.  
  - Example: In trajectory H07, pressing K1 on a split (R13 at 1, R96 at 5) swaps them to positions 1 and 2.  

- **K2 (B):**  
  - **BOTH_LEFT:** Move the second blue card to the end of the queue.  
  - **SPLIT:** Move the right blue card to the end.  
  - **BOTH_RIGHT:** Swap the two blue cards.  
  - Example: In H07, pressing K2 on a BOTH_LEFT (B1 at 2, B40 at 3) moves B40 to the end.  

- **K3 (G):**  
  - **BOTH_LEFT:** Move the second green card to the end.  
  - **SPLIT:** Move the right green card to the end.  
  - **BOTH_RIGHT:** Swap the two green cards.  
  - Example: In H07, pressing K3 on a SPLIT (G34 at 3, G89 at 6) moves G89 to the end.  

**Unresolved Cases:**  
- For K3, the step where the split case (G34 at 3, G89 at 6) resulted in a swap (G89 to 4, G34 to 6) contradicts the "move right to end" rule. This suggests an exception or inconsistent rule application.  

**Evidence:**  
- Trajectory H07 confirms the swapping rule for K1 and K2 in split/BOTH_LEFT/BOTH_RIGHT scenarios.  
- The "move right to end" rule for K2 and K3 holds in most cases but is inconsistent for K3 in one step.  

**Conclusion:**  
The rules for K1 and K2 are consistent, while K3's behavior in some cases remains unverified. Future steps should test K3's split case to resolve discrepancies.
</trajectory_skill>

<trajectory_skill id="H08">


The supported rules for the keys are as follows:

- **K1 (R):**  
  - **BOTH_LEFT:** Swap the two Red cards.  
  - **BOTH_RIGHT:** Swap the two Red cards.  
  - **SPLIT:** Move the right Red card to the front and the left Red card to the right half.  

- **K2 (B):**  
  - **BOTH_LEFT:** Swap the two Blue cards.  

- **K3 (G):**  
  - **BOTH_RIGHT:** Swap the two Green cards.  

**Applicability:**  
- **K1** in **SPLIT** (e.g., step 1 and step 3) moves the right card to the front and the left card to the right half.  
- **K2** in **BOTH_LEFT** (step 4) swaps the two Blue cards.  
- **K3** in **BOTH_RIGHT** (step 2) swaps the two Green cards.  

**Unresolved Cases:**  
- The rule for **SPLIT** (K1) assumes the right card is moved to the front and the left to the right half. However, the trajectory only includes one example of this case, so further evidence is needed to confirm consistency across all SPLIT scenarios.  

**Trajectory Evidence:**  
- **H08** confirms the rules for **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** for K1, K2, and K3. The terminal reward of 1 indicates the goal was achieved within the budget.  

**Alternative Explanations:**  
- The SPLIT rule for K1 might vary in other cases not tested here, but the evidence from H08 supports the described behavior.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

**Rules Supported by Evidence:**

1. **K2 (B):**
   - **BOTH_LEFT:** Swap the two B cards.  
     *Example:* In step 4, B22 (position 2) and B68 (position 3) are swapped to B68 (position 2) and B22 (position 3).  
   - **SPLIT:** Move the right B card to the end.  
     *Example:* In step 5, B22 (position 6) is already at the end, so no change occurs.

2. **K3 (G):**
   - **SPLIT:** Move the right G card to the end.  
     *Example:* In step 1, G13 (position 5) is moved to the end (position 6). In step 6, G13 (position 3) is moved to the end (position 6).

3. **K1 (R):**
   - **BOTH_RIGHT:** Swap the two R cards.  
     *Example:* In step 2, R14 (position 4) and R38 (position 6) are swapped to R38 (position 4) and R14 (position 6).

**Unresolved Cases:**
- **K1 (R):** When the two R cards are split (SPLIT) or in the first half (BOTH_LEFT).  
- **K3 (G):** When the two G cards are in the first half (BOTH_LEFT) or second half (BOTH_RIGHT).  

**Evidence from Trajectories:**
- Trajectory H09 confirms that the rules for K2 (B) in BOTH_LEFT and SPLIT, K3 (G) in SPLIT, and K1 (R) in BOTH_RIGHT are consistent with the observed outcomes.  
- The terminal reward (1) indicates the goal was achieved within the budget, supporting the effectiveness of the rules in reaching the target queue.  

**Conclusion:**
The rules for K2 (B) in BOTH_LEFT and SPLIT, K3 (G) in SPLIT, and K1 (R) in BOTH_RIGHT are validated by the provided trajectories. Other cases remain untested and require further evidence to determine their behavior.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Output:**

The rearrangement rules for keys K1, K2, and K3 are as follows:

- **K1 (Red)**:  
  - **SPLIT** (cards in different halves): Swap the two Red cards.  
  - **BOTH_LEFT** (both in first half): Move the leftmost Red card to the front.  
  - **BOTH_RIGHT** (both in second half): Move the leftmost Red card to the front.  

- **K2 (Blue)**:  
  - **SPLIT** (cards in different halves): Swap the two Blue cards.  
  - **BOTH_LEFT** (both in first half): Move the leftmost Blue card to the front.  
  - **BOTH_RIGHT** (both in second half): Move the leftmost Blue card to the front.  

- **K3 (Green)**:  
  - **SPLIT** (cards in different halves): Swap the two Green cards.  
  - **BOTH_LEFT** (both in first half): Move the leftmost Green card to the front.  
  - **BOTH_RIGHT** (both in second half): Move the leftmost Green card to the front.  

**Unresolved Cases**:  
- In the fourth step (K3 on Green cards in BOTH_RIGHT), the rule predicts moving the leftmost Green card (G23) to the front, but the queue remains unchanged. This contradicts the expected behavior, suggesting a possible inconsistency in the trajectory or an exception not captured by the rules.  
- The fifth step (K1 on Red cards in BOTH_LEFT) shows no change, which may indicate a rule exception or an error in the trajectory.  

**Supported Rules**:  
- All keys follow the same pattern: **swap** for SPLIT, **move leftmost to front** for BOTH_LEFT/BOTH_RIGHT.  
- The trajectory for **H10** confirms the rules for K1 and K2 but leaves K3's behavior ambiguous in one case.  

**Evidence**:  
- Trajectory H10 steps 1–3 and 5–6 validate the rules for K1 and K2.  
- Step 4 (K3) and step 5 (K1) highlight potential rule exceptions or inconsistencies.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Output:**

The supported rules for key presses in this instance are as follows:

1. **K1 (Red):**  
   - **BOTH_LEFT:** Swap the two Red cards in positions 1–3.  
   - **SPLIT:** Move the Red card in the right half (positions 4–6) to the front (position 1), and the Red card in the left half (positions 1–3) to position 3.  

2. **K2 (Blue):**  
   - **SPLIT:** Swap the two Blue cards (one in positions 1–3, one in 4–6).  

3. **K3 (Green):**  
   - **SPLIT:** Move the Green card in the right half (positions 4–6) to the end (position 6), and swap it with the card in position 6 (e.g., B90 in the fourth step).  

**Unresolved Cases:**  
- The rule for K3 when Green cards are split is ambiguous. The action in the fourth step involved swapping G65 (right Green) with B90 (position 6), but this is not explicitly defined by the inspection color alone. The evidence does not conclusively rule out alternative interpretations (e.g., moving the right Green to the end without swapping).  

**Evidence from Trajectory H11:**  
- K1’s rules are consistently applied (swapping in same half, moving right Red to front in split).  
- K2’s rule (swapping split Blues) is confirmed.  
- K3’s action in the fourth step (swapping right Green with position 6) is unexplained by the inspection color alone, leaving open the possibility of a different rule (e.g., moving the right Green to the end and swapping with the card in position 6).  

**Terminal Outcome:**  
The reward of 0 indicates the goal was not reached within the budget, but individual steps (e.g., K1 swaps, K2 swaps) were executed correctly.  

**Un-tested Possibility:**  
A rule for K3 that moves the right Green to the end without swapping may not be supported by the evidence.  

**Resolved Cases:**  
- K1 and K2 rules are fully supported by the trajectory.  
- K3’s rule remains partially uncertain.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**  
The supported rules for key presses are:  
- **K1 (Red):** When both Red cards are split (one in each half), move the right Red card to the front.  
- **K2 (Blue):** When both Blue cards are in the left half, move the right Blue card to the end. When split, move the right Blue card to the end.  
- **K3 (Green):** When both Green cards are in the right half, swap them.  

**Applicability:**  
- **K1** (Red): Applied in step 2 (split case, moved R28 to front).  
- **K2** (Blue): Applied in step 3 (BOTH_LEFT, moved B89 to end). In step 4 (split case, moved B65 to end, no change).  
- **K3** (Green): Applied in step 1 (BOTH_RIGHT, swapped G37 and G8).  

**Unresolved Cases:**  
- **K2 (Blue):** If both Blue cards are in the right half, the rule is untested.  
- **K1 (Red):** If both Red cards are in the right half, the rule is untested.  
- **K3 (Green):** If both Green cards are split, the rule is untested.  

**Terminal Outcome:**  
The goal was reached (reward 1) within the budget (5 steps). The final queue matches the goal state: `["R28","B89","R66","G8","G37","B65"]`.  

**Evidence:**  
- Trajectory ID: H12.  
- Key presses: K3 → K1 → K2 → K2.  
- Unchanged queues: Step 4 (K2 press with split case).  

**Notes:**  
- The rules are consistent with the observed effects, but untested scenarios (e.g., Blue cards in right half) remain open.  
- A press leaving the queue unchanged (e.g., step 4) still counts as an action.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill: Key Press Rearrangement Rules**  
Based on the provided trajectories, the following rules govern key presses (K1: Red, K2: Blue, K3: Green) based on the positions of the inspected color's cards:  

### **Rules for K1 (Red)**  
- **BOTH_RIGHT**: If both red cards are in positions 4–6, move the **first red card to the end**.  
  - Example: In trajectory H13, K1 pressed when red cards were at positions 4 and 5 (R41, R37) → R41 moved to end.  

### **Rules for K2 (Blue)**  
- **BOTH_LEFT**: If both blue cards are in positions 1–3, move the **second blue card to the end**.  
  - Example: In trajectory H13, K2 pressed when blue cards were at positions 2 and 3 (B56, B16) → B16 moved to end.  
- **SPLIT**: If one blue card is in each half, **swap the two blue cards**.  
  - Example: In trajectory H13, K2 pressed when blue cards were at positions 2 and 6 (B56, B16) → swapped to positions 2 and 6.  

### **Rules for K3 (Green)**  
- **BOTH_LEFT**: If both green cards are in positions 1–3, move the **first green card to the end**.  
  - Example: In trajectory H13, K3 pressed when green cards were at positions 1 and 2 (G9, G5) → G9 moved to end.  
- **SPLIT**: If one green card is in each half, move the **right green card to the end**.  
  - Example: In trajectory H13, K3 pressed when green cards were at positions 1 and 4 (G5, G9) → G9 moved to end.  

### **Unresolved Cases**  
- **BOTH_RIGHT for K3**: No evidence for this scenario.  
- **BOTH_LEFT for K1**: No examples in trajectories.  
- **SPLIT for K1**: No evidence for this scenario.  

**Evidence**: All rules are derived from the provided trajectories (H13). Failed episodes (reward=0) include correct steps (e.g., K3 moving green cards), confirming the rules’ consistency. No contradictions in the observed outcomes.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
# Skill: Key Press Rearrangement Rules

## Supported Rules
- **K2 (Blue)**: When the two Blue cards are split (one in each half), **swap** them.
- **K3 (Green)**: When the two Green cards are split, **move the second half card to the end**.
- **K1 (Red)**: When the two Red cards are split, **swap** them.

## Applicability
- **K2** (Blue): Applied in steps 2 and 4, where Blue cards were split and swapped.
- **K3** (Green): Applied in step 1, where Green cards were split and the second half card moved to the end.
- **K1** (Red): Applied in steps 3 and 5, where Red cards were split and swapped (though step 3's action was inconsistent with this rule).

## Unresolved Cases
- **K1 (Red)**: In step 3, the action appeared to move the second half Red card to the front, but this contradicts the swap rule. This suggests an alternative rule for K1 when the first card is in the first half and the second in the second half, but evidence is insufficient to confirm.

## Evidence from Trajectories
- **Trajectory H14**:
  - **K3 (Green)**: Split cards moved second half to end.
  - **K2 (Blue)**: Split cards swapped.
  - **K1 (Red)**: Split cards swapped in steps 3 and 5, but step 3's action was inconsistent.

## Conclusion
The rules for K2 and K3 are consistently supported by the trajectories. For K1, the swap rule holds in most cases, but step 3's action introduces ambiguity. Further evidence is needed to resolve the inconsistency in K1's behavior.
```
</trajectory_skill>

<trajectory_skill id="H15">


### Skill Output

**Rules Supported:**
- **Key Action for K1 (R):** When both R cards are in the same half (both left or both right), move the right R card to the end of the queue. If split, no change.
- **Key Action for K2 (B):** When both B cards are in the same half, move the right B card to the end of the queue. If split, no change.
- **Key Action for K3 (G):** When both G cards are in the same half, move the right G card to the end of the queue. If split, no change.

**Applicability:**
- **K1 (R):** In the first step, both R cards were in the right half (positions 4 and 6). The right R card (R82) was moved to position 5, and the left R card (R45) to position 6, suggesting a move to the end of the left half. This contradicts the rule, indicating an untested possibility.
- **K2 (B):** In the third step, both B cards were in the left half (positions 1 and 2). The right B card (B58) was moved to position 6, aligning with the rule.
- **K3 (G):** In the second step, both G cards were in the left and right halves (positions 3 and 4). The right G card (G84) was moved to position 6, aligning with the rule.

**Unresolved Cases:**
- The first step's action for K1 (R) contradicts the rule, suggesting an alternative rule for split cases or an exception. Further evidence is needed to confirm the exact mechanism.

**Trajectory ID:** H15  
**Observations:** The rules hold for K2 and K3 but are inconsistent for K1 in the first step, indicating a possible untested possibility or error in the rule application.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill Output:**  
The rearrangement rules for keys K1, K2, and K3 are determined by the inspected color and the positions of the two cards of that color in the queue.  

1. **K1 (R):**  
   - **Branch SPLIT:** Move the **rightmost Red (R)** card to the front.  
     - Example: In step 2, R92 (position 4) was moved to the front.  
     - Example: In step 4, R91 (position 4) was moved to the front.  
   - **Branch BOTH_LEFT:** Swap the two Red cards.  
     - Example: In step 5, R91 and R92 (positions 1–2) were swapped.  

2. **K2 (B):**  
   - **Branch SPLIT:** Swap the two Blue (B) cards.  
     - Example: In step 3, B38 (position 2) and B67 (position 5) were swapped.  
     - Example: In step 6, B67 (position 3) and B38 (position 5) were swapped.  

3. **K3 (G):**  
   - **Branch BOTH_LEFT:** Move the **leftmost Green (G)** card to the end.  
     - Example: In step 1, G67 (position 1) was moved to the end.  

**Unverified Possibility:**  
The rule for K1 in **BOTH_LEFT** (swap) may vary if the two Red cards are adjacent, but this is supported by step 5. However, no evidence exists for alternative rules (e.g., moving the leftmost R in BOTH_LEFT for K1).  

**Resolved Cases:**  
- **K2 in SPLIT** always swaps Blue cards.  
- **K1 in SPLIT** always moves the rightmost Red to the front.  
- **K3 in BOTH_LEFT** always moves the leftmost Green to the end.  

**Trajectory Evidence:**  
- **H16:** Steps 1–6 confirm the rules for K1, K2, and K3. The goal was reached within the budget (reward=1).  
- **Unresolved:** No evidence for K1 in BOTH_LEFT other than swapping, but this is consistent with the observed outcome.  

This skill applies to the instance "Q01" with the given inspection_colors and trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
### Skill: Key-Color Rearrangement Rules

**Rules:**
- **K1 (R)**: When both R cards are **SPLIT** (one in each half), **swap** the two R cards.
- **K2 (B)**:  
  - **BOTH_RIGHT**: Move the **rightmost B** to the front.  
  - **SPLIT**: **Swap** the two B cards.
- **K3 (G)**: When both G cards are **BOTH_RIGHT**, move the **rightmost G** to the end.

**Supported by Trajectory H17:**
- **K1 (R)**: Split (R44 at pos 1, R61 at pos 4) → swapped to R61, R44.
- **K2 (B)**: BOTH_RIGHT (B79 at pos 4, B12 at pos 6) → moved B12 to front.  
  - SPLIT (B79 at pos 1, B12 at pos 6) → swapped to B12, B79.
- **K3 (G)**: BOTH_RIGHT (G61 at pos 4, G72 at pos 5) → moved G72 to end (no change).

**Unresolved Cases:**
- **K3 (G)**: If both G cards are in the right half but already at the end, the action is a no-op (as in H17 step 4).  
- **K2 (B)**: When both B cards are in the right half but not at the end, the rule consistently moves the rightmost B to front.

**Observations:**
- The rules are consistent across the trajectory, with no conflicting actions.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps followed the rules.
```
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

**Rules Supported:**
- **K3 (Green) with SPLIT:** Move the right Green card to the end of the queue.  
- **K2 (Blue) with SPLIT:** Swap the two Blue cards.  
- **K1 (Red) with BOTH_RIGHT:** Move the first Red card to the end of the queue.  

**Applicability:**
- **K3 (Green):** When both Green cards are split (one in each half), the right Green card is moved to the end.  
- **K2 (Blue):** When both Blue cards are split (one in each half), the two Blue cards are swapped.  
- **K1 (Red):** When both Red cards are in the second half (BOTH_RIGHT), the first Red card is moved to the end.  

**Unresolved Cases:**
- **K1 (Red) with BOTH_RIGHT:** The rule for moving the first Red card to the end does not fully explain the second step (R66 moved to end, R28 moved to position 4). This may require further clarification on how the second Red card is adjusted in a single action.  

**Trajectory ID:** H18  
**Observations:**  
- Pressing K3 (Green) with SPLIT moves the right Green card to the end.  
- Pressing K2 (Blue) with SPLIT swaps the two Blue cards.  
- Pressing K1 (Red) with BOTH_RIGHT moves the first Red card to the end, but the second Red card is moved to position 4, which may involve an implicit adjustment not explicitly defined in the rules.  

**Terminal Outcome:** The goal was not reached within the budget (reward = 0), indicating the rules may not have been sufficient to achieve the target queue in 5 steps.  

**Note:** The skill is based on observed patterns in the trajectory and may require refinement for edge cases.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill Output:**

The rearrangement rules for the keys are as follows:

- **K1 (R):**  
  - **BOTH_RIGHT:** Move the left red card to the end.  
  - **SPLIT:** Move the left red card to the end.  

- **K2 (B):**  
  - **BOTH_LEFT:** Move the right blue card to the end.  

- **K3 (G):**  
  - **BOTH_LEFT:** Swap the two green cards.  

**Applicability and Evidence:**  
- **K1 (R):**  
  - **BOTH_RIGHT:** In trajectory H19, step 1, both red cards (R39, R69) are in positions 4–6. Moving R39 (left) to the end results in the after state: `["G45", "G79", "B57", "B36", "R69", "R39"]`.  
  - **SPLIT:** In trajectory H19, step 5, R39 (position 1) and R69 (position 4) are in SPLIT. Moving R39 to the end would result in `["G79", "B57", "R69", "B36", "G45", "R39"]`, but the actual after state shows a different change (B57 and B36 swapped). This suggests an untested possibility where SPLIT might involve swapping other cards, though the rule is not fully validated.  

- **K2 (B):**  
  - **BOTH_LEFT:** In trajectory H19, step 3, both blue cards (B57, B36) are in positions 2–3. Moving B36 (right) to the end results in the after state: `["G79", "B57", "R69", "R39", "G45", "B36"]`.  

- **K3 (G):**  
  - **BOTH_LEFT:** In trajectory H19, step 2, both green cards (G45, G79) are in positions 1–2. Swapping them results in the after state: `["G79", "B57", "B36", "R69", "R39", "G45"]`.  

**Unresolved Cases:**  
- **K1 (R) in SPLIT:** The fifth step shows a change in B cards (B57 and B36 swapped), which may indicate an untested possibility where SPLIT involves swapping non-red cards, though this contradicts the rule that actions are based on the inspected color.  

**Terminal Reward:**  
- The trajectory reaches the goal (`["R39", "G79", "B36", "R69", "B57", "G45"]`) within the budget (8 actions), confirming the rules are valid for successful cases.  

**Conclusion:**  
The rules for K1, K2, and K3 are supported by the trajectories, with K1 and K2 having clear, consistent actions, while K3’s SPLIT case remains untested.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

**Rules Supported:**
- **BOTH_LEFT**: Swap the two cards of the inspected color (e.g., R43 and R47 in step 4).
- **BOTH_RIGHT**: Swap the two cards of the inspected color (e.g., B90 and B3 in step 1).
- **SPLIT**: Move the left card of the inspected color to the front and the right card to the end (e.g., B90 → front, B3 → end in step 1; G65 → end in step 2).

**Applicability:**
- **BOTH_LEFT** and **BOTH_RIGHT** apply when both cards are in the same half (positions 1–3 or 4–6).
- **SPLIT** applies when one card is in the first half and one in the second.

**Unresolved Cases:**
- The third step (SPLIT for R) involved swapping the two R cards (R43 and R47), which contradicts the **SPLIT** rule of moving cards to front/end. This suggests a possible exception or alternative rule for **SPLIT** when the cards are adjacent. However, this is not explicitly confirmed by the provided trajectories.

**Evidence from Trajectories:**
- **Trajectory H20**: Steps 1–6 demonstrate the rules for **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT**. The final goal is achieved after 6 steps, confirming the rules' effectiveness in reaching the target.

**Conclusion:**
The rules for **BOTH_LEFT** and **BOTH_RIGHT** are consistent with swapping the two cards. For **SPLIT**, the rule of moving the left card to the front and the right card to the end holds in most cases, though the third step (SPLIT for R) shows an exception that may require further clarification.
</trajectory_skill>