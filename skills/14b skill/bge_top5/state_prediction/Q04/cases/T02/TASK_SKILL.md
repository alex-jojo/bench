<trajectory_skill id="H01">


### Skill for Instance Q04

**Supported Rules:**

1. **K3 (Blue):**  
   - **BOTH_LEFT** (both blue cards in positions 1–3): Swap positions **1 ↔ 3**.  
     *Evidence:* Trajectory H01 steps 1–2 show this swap when pressing K3 with blue cards in positions 1–3.

2. **K2 (Green):**  
   - **BOTH_RIGHT** (both green cards in positions 4–6): Move the rightmost green card to position 1 and the leftmost green card to position 5 (equivalent to swapping positions **1 ↔ 6** and **4 ↔ 5**).  
     *Evidence:* Trajectory H01 step 3 shows this when pressing K2 with green cards in positions 4–6.  
   - **BOTH_LEFT** (both green cards in positions 1–3): Swap positions **2 ↔ 4**.  
     *Evidence:* Trajectory H01 step 5 confirms this when pressing K2 with green cards in positions 1–3.

**Unresolved Cases:**  
- **K2 (Green) with SPLIT** (one green card in positions 1–3, the other in 4–6): The rearrangement is not fully determined by the trajectory. For example, in H01 step 4, pressing K2 with green cards in positions 1 and 5 resulted in swapping positions 3 ↔ 6, but this may not generalize without further evidence.

**Applicability:**  
- Use the above rules for K3 and K2 in their respective branches (BOTH_LEFT, BOTH_RIGHT).  
- Avoid assuming SPLIT behavior for K2 until more data is available.  

**Trajectory Reference:**  
- Confirmed by H01 steps 1–5, with reward 1 achieved via the described rules.
</trajectory_skill>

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

<trajectory_skill id="H12">


### Skill for Instance Q04

**Supported Rules:**
- **K3 (B) - BOTH_LEFT:** Rotates the first three positions **left once**.  
  *Evidence:* In trajectory H12, step 4: before `[G24, B10, B97, ...]` → after `[B97, G24, B10, ...]`.  
- **K1 (R) - BOTH_RIGHT:** Swaps the **first and last** positions of the queue.  
  *Evidence:* In trajectory H12, step 5: before `[B97, ..., R48]` → after `[R48, ..., B97]`.

**Applicability:**
- These rules apply **only** when the two cards of the inspected color are in the specified branch (BOTH_LEFT for K3, BOTH_RIGHT for K1).  
- **Unresolved cases:**  
  - K1 with SPLIT (step 3) and K2 with SPLIT/BOTH_RIGHT (steps 1–2) lack sufficient evidence to define a rule.  
  - No observations for K1/BOTH_LEFT or K2/BOTH_LEFT/SPLIT.  

**Unconfirmed Possibilities:**  
- Other rearrangements for K2 or K1 in untested branches may exist but are not supported by this trajectory.  

**Caveat:**  
A single trajectory cannot confirm universal rules; further testing is needed for untested branches.  

---  
*Trajectory ID: H12*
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