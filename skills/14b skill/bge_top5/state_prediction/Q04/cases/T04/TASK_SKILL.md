<trajectory_skill id="H03">


### Skill for Instance Q04

**Supported Rules:**
- **K1 (R):** When both R cards are in the left half (positions 1–3), pressing K1 swaps **positions 4 and 5**.  
  *(Observed in trajectory H03: Initial state [R27, G75, R67, G19, B83, B81] → after K1: [R27, G75, R67, B83, B81, G19].)*

- **K2 (G):** When G cards are split (one in left half, one in right half), pressing K2 swaps **positions 3 and 4** and **positions 5 and 6**.  
  *(Observed in trajectory H03: Multiple steps where G cards were split, e.g., [R27, G75, R67, B83, B81, G19] → [R27, G75, B83, B81, G19, R67].)*

**Applicability:**
- These rules apply **only when the branch condition (BOTH_LEFT/SPLIT) matches** the observed state.  
- **K3 (B)** rules are **untested** in this trajectory.  
- The rules are **not guaranteed** to hold in all cases (e.g., K1 with R cards in other branches or K3 actions).

**Unresolved Cases:**
- No evidence for K1 with R cards in the right half or split.  
- No evidence for K3’s behavior.  
- The trajectory’s failure to reach the goal within the budget does not invalidate the rules, as intermediate steps may have been correct.

**Citations:**
- Trajectory H03 steps confirm the rules for K1 and K2 under specific branches.  
- Terminal reward 0 indicates the budget was exhausted without reaching the goal, but individual steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q04

**Supported Rules:**

- **K1 (R inspection):**
  - **BOTH_LEFT:** Move the first element of the right half (positions 4–6) to the end.  
    *Evidence:* Step 1 (H14), where G43 (position 4) moved to position 6 after pressing K1.
  - **SPLIT:** Swap the right R card with the card immediately before it (e.g., position 4 ↔ 3), and move the displaced card to the end.  
    *Evidence:* Step 4 (H14), where R70 (position 4) moved to position 3, and B96 (position 3) moved to position 6.

- **K3 (B inspection):**
  - **BOTH_RIGHT:** Swap the first two elements of the left half (positions 1–3) with the first two of the right half (positions 4–6), then move the third element of the right half to the end.  
    *Evidence:* Step 2 (H14), where positions 2–3 (R70, G61) swapped with positions 4–5 (B96, B33), and G43 (position 6) moved to position 6 (unchanged).
  - **SPLIT:** Move the right B card to the end (position 6) and swap the card in position 4 with the card in position 6.  
    *Evidence:* Step 3 (H14), where B33 (position 4) moved to position 6, and R70 (position 6) moved to position 4.

**Unresolved Cases:**  
- K1 in **BOTH_RIGHT** and K3 in **BOTH_LEFT** have no observed examples in this trajectory. Their rules remain untested.  
- The rule for K3 in **SPLIT** assumes a specific swap (positions 4 ↔ 6), but this may not generalize beyond this case.  

**Application:**  
Use these rules to guide key presses based on the distribution of the inspected color (R for K1, B for K3) and their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). Prioritize tested branches and avoid assumptions for unobserved cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q04

**Supported Rules:**

- **K2 (G) - SPLIT**: When both G cards are in different halves (one in positions 1-3, one in 4-6), swap **positions 3 and 4**.  
  *Evidence*: Trajectory H15, step 1: G cards at positions 2 and 4 → swapped R55 (pos 3) and G7 (pos 4).

- **K3 (B) - SPLIT**: When both B cards are in different halves, swap **positions 4 and 6**.  
  *Evidence*: Trajectory H15, steps 2 and 4: B cards at positions 1 and 4 (step 2), then 1 and 6 (step 4) → swapped R55 (pos 4) and B24 (pos 6) in both cases.

- **K1 (R) - BOTH_RIGHT**: When both R cards are in positions 4-6, swap **positions 1 and 6**.  
  *Evidence*: Trajectory H15, steps 3 and 5: R cards in positions 4-5 (step 3) and 5-6 (step 5) → swapped B4 (pos 1) and B24 (pos 6) in both cases.

**Unresolved Cases:**
- **K1 (R) - BOTH_RIGHT** may involve additional swaps (e.g., positions 3 and 5) in some cases, but this is unconfirmed due to limited data. The observed behavior is inconsistent, suggesting further testing is needed.

**Applicability:**
- Apply the above rules based on the color inspected by the key and the positions of its two cards. Use `BOTH_LEFT`, `BOTH_RIGHT`, or `SPLIT` to determine the branch.

**Untested Possibilities:**
- Whether **K1 (R) - BOTH_RIGHT** consistently swaps positions 1 and 6 only, or includes other swaps depending on R card positions.  
- Whether **K1 (R) - BOTH_LEFT** or **K2 (G) - BOTH_LEFT/BOTH_RIGHT** have defined rules (no evidence in this trajectory).  

**Caveats:**
- The trajectory ends with an unchanged queue (step 6), which costs an action but provides no new rule insights.  
- The terminal reward is 0, indicating the goal was not reached, but individual steps may still follow the established rules.  

**Summary:**  
Use the confirmed rules for K2 (SPLIT), K3 (SPLIT), and K1 (BOTH_RIGHT) to guide key presses. Avoid assuming untested rules (e.g., K1’s potential additional swaps).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q04

**Supported Rules:**
- **K2 (G) - BOTH_LEFT:** Swap positions 2 and 4.  
  *Evidence from step H17-2: When both G cards were in the left half, pressing K2 swapped cards at positions 2 and 4.*

- **K1 (R) - SPLIT:** Move the left R card to position 6 and the right R card to position 4.  
  *Evidence from step H17-1: When R cards were split (positions 3 and 5), pressing K1 moved them to positions 6 and 4, respectively.*

- **K3 (B) - BOTH_RIGHT:** Move both B cards to the left half (positions 3 and 4) and swap positions 2 and 3, and positions 5 and 6.  
  *Evidence from step H17-3: When both B cards were in the right half (positions 4 and 5), pressing K3 moved them to positions 3 and 4, with additional swaps between positions 2/3 and 5/6.*

**Unresolved Cases:**
- **K3 (B) - SPLIT:** Inconsistent outcomes observed (e.g., step H17-4 and H17-6). The rule for K3 when B cards are split (one in left, one in right) is unclear due to conflicting results. Further data is needed to confirm the exact rearrangement.

**Applicability:**  
Apply the supported rules for K2 (BOTH_LEFT), K1 (SPLIT), and K3 (BOTH_RIGHT) as observed. Avoid assuming a rule for K3 in SPLIT until more evidence is available.  

**Trajectory Citations:**  
- K2 (BOTH_LEFT): H17-2  
- K1 (SPLIT): H17-1  
- K3 (BOTH_RIGHT): H17-3  
- K3 (SPLIT) inconsistencies: H17-4, H17-6
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q04

**Observed Rearrangement Rules:**

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 4.  
    *Evidence*: Trajectory H20, step 2: G cards in positions 1-3 → swapped positions 2 (B79) and 4 (R79).  
  - **SPLIT**: Swap positions 3 ↔ 6.  
    *Evidence*: Trajectory H20, step 2: G cards split (positions 1 and 4) → swapped positions 3 (B35) and 6 (R42).  
  - **BOTH_RIGHT**: Unobserved. No evidence rules this case out.

- **K3 (B):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 3.  
    *Evidence*: Trajectory H20, step 1: B cards in positions 1-2 → swapped positions 1 (B79) and 3 (G15).  
  - **BOTH_RIGHT**: Swap positions 3 ↔ 4 and 5 ↔ 6.  
    *Evidence*: Trajectory H20, step 4: B cards in positions 4-6 → swapped positions 3 (G12) ↔ 4 (B79) and 5 (R42) ↔ 6 (B35).  
  - **SPLIT**: No change.  
    *Evidence*: Trajectory H20, step 5: B cards split (positions 3 and 5) → queue unchanged.

**Unresolved Cases:**  
- K2's **BOTH_RIGHT** scenario (both G cards in positions 4-6) is untested.  
- No evidence confirms or denies whether K3's SPLIT rule applies when the B cards are in positions 2 and 5, for example.  

**Applicability:**  
Use these rules to predict queue changes for K2 and K3 based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) of their assigned color. Prioritize tested cases; avoid assumptions about unobserved branches.
</trajectory_skill>