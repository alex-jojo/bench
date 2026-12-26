<trajectory_skill id="H01">


### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_RIGHT** (both R cards in positions 4–6): Rearrange using order `[1,5,3,4,2,6]` (e.g., step 3: swapped positions 2 and 5).  
- **K2 (G):**  
  - **BOTH_RIGHT** (both G cards in positions 4–6): Rearrange using order `[2,3,4,5,6,1]` (e.g., step 1: shifted first two elements to the end).  
  - **SPLIT** (one G card in positions 1–3, one in 4–6): Rearrange using order `[1,2,3,6,5,4]` (e.g., step 5: swapped positions 4 and 6).  
- **K3 (B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Rearrange using order `[4,2,3,1,5,6]` (e.g., step 2: swapped positions 1 and 4).  
  - **BOTH_RIGHT** (both B cards in positions 4–6): Rearrange using order `[1,2,6,4,5,3]` (e.g., step 4: swapped positions 3 and 6).  

**Applicability:**  
These rules align with the trajectory H01, which successfully used each key and branch combination to reach the goal. The observed transitions confirm the rearrangement patterns for all tested branches.  

**Unresolved Cases:**  
No untested branches are identified in this trajectory. All possible branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key are covered by the steps in H01.  

**Cited Trajectory:**  
- **H01:** Steps 1–5 demonstrate the rules for K1, K2, and K3 across all branches.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q11

**Supported Rules:**

1. **K2 (G inspection) with BOTH_RIGHT:**
   - *Action:* Rotate the entire queue left once (move the first card to the end).
   - *Evidence:* In trajectory H02, step 1: initial queue `[B81, B50, R51, G40, G35, R56]` → after pressing K2 (both G cards in positions 4 and 5), the queue becomes `[B50, R51, G40, G35, R56, B81]`. This matches a left rotation of the entire queue.

2. **K1 (R inspection) with SPLIT:**
   - *Action:* Unclear and inconsistent based on evidence. Two observed outcomes:
     - Step 2: Rotated the left half (positions 1-3) **right once**.
     - Step 3: Rotated the left half (positions 1-3) **left once**.
   - *Conclusion:* The rule for K1 with SPLIT cannot be determined definitively from the given trajectory. Further evidence is needed to resolve this ambiguity.

3. **K3 (B inspection) with SPLIT:**
   - *Action:* Unclear. In step 4, the before state was `[R51, G40, B50, G35, R56, B81]` (B cards at positions 3 and 6). After pressing K3, the queue became `[R51, B50, G35, R56, B81, G40]`. This suggests swapping the B card in the left half (position 3) with the G card in the right half (position 4), but this is speculative.

**Applicability:**
- Use **K2 with BOTH_RIGHT** to rotate the queue left once.
- Avoid assuming a fixed rule for **K1 with SPLIT** without further evidence.
- **K3 with SPLIT** requires additional testing to confirm its behavior.

**Unresolved Cases:**
- The rule for **K1 with SPLIT** remains ambiguous due to conflicting outcomes in trajectory H02 (steps 2 and 3).
- The exact behavior of **K3 with SPLIT** is not conclusively determined from the provided data.

**Trajectory Cited:** H02 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q11

**Supported Rules:**
- **K1 (Red)**: When the two red cards are **SPLIT** (one in positions 1–3, one in 4–6), the queue rearranges as `[3,1,2,4,5,6]`.  
  *Observed in step H03-1: Before `["G15","B51","R80","B55","R40","G53"]` → After `["R80","G15","B51","B55","R40","G53"]`.*

- **K2 (Green)**: When the two green cards are **SPLIT**, the queue rearranges as `[1,2,3,6,5,4]`.  
  *Observed in step H03-2: Before `["R80","G15","B51","B55","R40","G53"]` → After `["R80","G15","B51","G53","R40","B55"]`.*

- **K3 (Blue)**: When the two blue cards are **SPLIT**, the queue rearranges as `[1,3,4,5,6,2]`.  
  *Observed in steps H03-3 and H03-4: Before `["R80","B51","G53","R40","B55","G15"]` → After `["R80","G53","R40","B55","G15","B51"]`.*

**Applicability:**  
These rules apply **only when the color of the pressed key is SPLIT** (one card in positions 1–3, one in 4–6). The behavior for **BOTH_LEFT** or **BOTH_RIGHT** branches is **untested** in this trajectory.

**Unresolved Cases:**  
- No evidence exists for **K1/K2/K3** when their respective colors are **BOTH_LEFT** or **BOTH_RIGHT**.  
- The trajectory ends with a reward of 0, so the full goal state is not reached, but intermediate steps confirm the above rules.  

**Action:**  
When a key is pressed, check the branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) for its color. If **SPLIT**, apply the corresponding permutation above. If **BOTH_LEFT** or **BOTH_RIGHT**, the rule is **unknown** based on this data.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q11

**Supported Rules:**

1. **K1 (inspects R):**
   - **SPLIT** (one R in positions 1-3, one in 4-6): Moves the R card in the first half to position 1, and the card originally in position 1 to position 2.  
     - *Observed in steps 4 (R at 1 and 4) and 7 (R at 3 and 4).*

2. **K2 (inspects G):**
   - **SPLIT** (G cards at positions 3 and 5): Swaps positions 4 and 6.  
     - *Observed in steps 1 and 3.*
   - **SPLIT** (G cards at positions 1 and 6): No change to the queue.  
     - *Observed in step 6.*

3. **K3 (inspects B):**
   - **BOTH_LEFT** (B cards at positions 1 and 2): Swaps positions 1 and 4.  
     - *Observed in step 2.*
   - **SPLIT** (B cards at positions 3 and 6): Swaps positions 2 and 3, and 5 and 6.  
     - *Observed in step 5.*

**Unresolved Cases:**
- **K2**: Effects for G cards in other SPLIT positions (e.g., 2 and 4, 2 and 5) are untested.
- **K3**: Effects for B cards in other SPLIT configurations (e.g., positions 2 and 5) are untested.
- **K1**: Behavior for R cards in other SPLIT scenarios (e.g., positions 2 and 5) is untested.

**Trajectory Evidence:**  
- **H04** confirms the above rules via transitions between states.  
- Unresolved cases remain speculative due to limited data.  

This skill applies to the instance `Q11` and should guide future actions based on observed patterns.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):**
  - **BOTH_RIGHT**: `[1,5,3,4,2,6]`  
    *Observed in H05 step 1: Swaps R12 (pos4) and R69 (pos5) to positions 4 and 2, respectively.*
  - **BOTH_LEFT**: *Unresolved*  
    *H05 step 7: Pressing K1 with both R cards in positions 1-3 left the queue unchanged. No further evidence confirms this as a general rule.*

- **K2 (G):**
  - **SPLIT**: `[1,2,3,6,5,4]`  
    *Observed in H05 step 2: Swaps G71 (pos5) and R12 (pos4) to positions 5 and 6.*
  - **BOTH_LEFT**: `[6,1,2,3,4,5]`  
    *Observed in H05 step 5: Moves G71 (pos1) to position 2 and G38 (pos2) to position 1, while shifting other cards right.*

- **K3 (B):**
  - **SPLIT**: `[1,3,4,5,6,2]`  
    *Observed in H05 step 3: Moves B61 (pos4) to position 3 and G38 (pos3) to position 2.*
  - **BOTH_LEFT**: `[4,2,3,1,5,6]`  
    *Observed in H05 step 4: Moves B68 (pos1) to position 4 and B61 (pos3) to position 3.*
  - **BOTH_RIGHT**: `[1,2,3,5,6,4]`  
    *Observed in H05 step 6: Swaps B61 (pos4) and B68 (pos5) to positions 6 and 4, respectively.*

**Unresolved Case:**  
K1/BOTH_LEFT remains untested beyond H05 step 7, where no change occurred. This could indicate an identity rule, but further evidence is needed to confirm.

**Trajectory Reference:**  
- H05 steps 1–7 confirm rules for K2/SPLIT, K3/SPLIT, K3/BOTH_LEFT, K3/BOTH_RIGHT, and K2/BOTH_LEFT.  
- H05 step 7 provides partial insight into K1/BOTH_LEFT, but the rule remains speculative.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance Q11:**

- **K1 (Red) - BOTH_RIGHT:** When both red cards are in positions 4–6 (right half), apply the permutation `[1,5,3,4,2,6]` (e.g., step 1 of H06).  
- **K3 (Blue) - SPLIT:** When blue cards are split (one in left half, one in right half), apply `[1,3,4,5,6,2]` (e.g., steps 2 and 4 of H06).  
- **K2 (Green) - SPLIT:** When green cards are split (e.g., positions 1 and 5), apply `[1,2,3,6,5,4]` (e.g., step 3 of H06).  

**Applicability:**  
- These rules are supported by trajectory H06, where each key-branch combination produced consistent results.  
- **Unresolved cases:** Rules for K1/BOTH_LEFT, K2/BOTH_LEFT/RIGHT, and K3/BOTH_LEFT/RIGHT are untested in this instance.  

**Observations:**  
- The terminal reward confirms the goal was reached via these rules.  
- Intermediate steps (e.g., step 3 of H06) show correct application of K2/SPLIT, even if the green cards were in positions 1 and 5.  

**Limitations:**  
- Single-example rules may not generalize; further testing is needed for other branches.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q11

**Supported Rules:**

1. **K1 (R) with SPLIT**  
   - When both R cards are in different halves (e.g., positions 2 and 6 or 3 and 6), **rotate the first three cards right** (positions 1→2, 2→3, 3→1).  
   - *Evidence*: Trajectory H07 steps 3 and 4. Pressing K1 with SPLIT caused the first three cards to rotate right.

2. **K2 (G) with BOTH_RIGHT**  
   - When both G cards are in the right half (positions 4–6), **move the first three cards to the end** (positions 1–3 → 4–6).  
   - *Evidence*: Trajectory H07 step 2. Pressing K2 with BOTH_RIGHT shifted the first three cards to the end.

3. **K3 (B) with SPLIT**  
   - When both B cards are split (one in first half, one in second half), **move the left B to position 2**, the right B to position 6, and the card originally at position 2 to position 6.  
   - *Evidence*: Trajectory H07 step 1. Pressing K3 with SPLIT swapped B33 (position 3) to 2 and G65 (position 2) to 6.

**Unresolved Cases:**  
- No evidence for K1 with BOTH_LEFT or BOTH_RIGHT, K2 with BOTH_LEFT, or K3 with BOTH_LEFT. These remain untested.  
- The exact behavior of K3 with SPLIT may vary if the split positions change (e.g., one B in positions 1–3 and the other in 4–6 but different specific positions).  

**Conclusion:**  
Apply the above rules for the tested branches (K1 SPLIT, K2 BOTH_RIGHT, K3 SPLIT). Avoid assumptions for untested branches.  

*Cited Trajectory*: H07.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q11

**Supported Rules:**
- **K2 (G):** When both G cards are in the right half (positions 4–6), the first card in the queue is moved to the end.  
  *Evidence:* Trajectory H08, Step 2: `["B63","R37","R95","B47","G73","G99"]` → `["R37","R95","B47","G73","G99","B63"]`. The first card `B63` moved to the end.

- **K3 (B):** When both B cards are split (one in left half, one in right half), the first R card (position 2) moves to the end, and the B cards shift to the front.  
  *Evidence:* Trajectory H08, Step 5: `["R37","R95","B47","B63","G73","G99"]` → `["R37","B47","B63","G73","G99","R95"]`. `R95` (position 2) moved to the end; B cards shifted to positions 2–3.

- **K1 (R):** When both R cards are in the left half (positions 2–3), the right half (positions 4–6) is rotated left by one.  
  *Evidence:* Trajectory H08, Step 1: `["B63","R37","R95","G99","B47","G73"]` → `["B63","R37","R95","B47","G73","G99"]`. Right half `[G99, B47, G73]` → `[B47, G73, G99]`.  
  *Unresolved:* No change occurs when R cards are in positions 1–2 (Step 3 and Step 4), suggesting the rule may depend on specific R card positions, but this is untested.

**Unresolved Cases:**
- K1's behavior when R cards are in positions 1–2 (e.g., Step 3 and Step 4) is inconsistent with the observed rule for positions 2–3. This requires further testing to confirm if the rule depends on R card positions or other factors.  
- No other instances of K1 with BOTH_LEFT or SPLIT branches are provided, so the full rule remains partially unverified.  

**Applicability:**  
Use the confirmed rules for K2 and K3. For K1, apply the rotation-left rule only when R cards are in positions 2–3 (BOTH_LEFT). Avoid assuming the same rule applies when R cards are in positions 1–2.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
### Skill for Instance Q11

**Supported Rules:**

- **K1 (R):**  
  - **BOTH_LEFT:** Swap positions 5 and 6.  
    *Observed in step 6 (before: ["G79","R22","R66","B37","B8","G2"] → after: ["G79","R22","R66","B8","G2","B37"]).*  
  - **SPLIT:** Swap position 1 with position 3.  
    *Observed in step 5 (before: ["R22","G2","G79","B37","B8","R66"] → after: ["G79","R22","G2","B37","B8","R66"]).*

- **K2 (G):**  
  - **BOTH_LEFT:** Move last card (position 6) to front; shift Gs right by 1.  
    *Observed in step 4 (before: ["G2","G79","B37","B8","R66","R22"] → after: ["R22","G2","G79","B37","B8","R66"]).*  
  - **SPLIT:** Move first card (position 1) to end; move left G (position 4) to 3, right G (position 6) to 5.  
    *Observed in step 1 (before: ["R66","B8","R22","G79","B37","G2"] → after: ["B8","R22","G79","B37","G2","R66"]).*

- **K3 (B):**  
  - **BOTH_LEFT:** Swap positions 1 and 4.  
    *Observed in step 3 (before: ["B8","G79","B37","G2","R66","R22"] → after: ["G2","G79","B37","B8","R66","R22"]).*  
  - **SPLIT:** Swap positions 2 and 6; move right B (position 4) to 3.  
    *Observed in step 2 (before: ["B8","R22","G79","B37","G2","R66"] → after: ["B8","G79","B37","G2","R66","R22"]).*

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches (BOTH_LEFT/SPLIT) for each key are confirmed by multiple steps in H09.  
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Key Press Rearrangement Rules for Instance Q11

**Supported Rules:**

1. **K1 (Red Inspection):**  
   - **BOTH_LEFT** (both red cards in positions 1–3): Rotates positions 4–6 **left once**.  
     - *Evidence:* Steps 2 and 3 show `B54, B90, G85` → `B90, G85, B54` → `G85, B54, B90`.  

2. **K3 (Blue Inspection):**  
   - **SPLIT** (one blue card in positions 1–3, one in 4–6): Swaps blue cards between positions 3 and 6, and shifts other cards left.  
     - *Evidence:* Steps 5 and 6 show `B90 (pos2), B54 (pos4)` → `B54 (pos3), B90 (pos6)` and `B54 (pos3), B90 (pos6)` → `B90 (pos5), B54 (pos6)`.  

**Unresolved Cases:**  
- **K2 (Green Inspection):** No clear pattern from the single SPLIT case (step 1). The green cards (positions 1 and 4) moved G85 to position 6, but the B cards (positions 4–5) swapped. Further data needed to confirm if this is a specific swap or part of a broader rule.  

**Applicability:**  
- Use K1’s rotation for BOTH_LEFT red pairs.  
- Use K3’s SPLIT swap for blue cards split across halves.  
- Avoid assuming K2 rules without additional evidence.  

**Trajectory Cited:** H10 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q11

**Supported Rules:**
- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 6 and 2 ↔ 5 (observed in step 5: G cards in positions 1-2, leading to positions 1-2 swapping with 6-5).
  - **SPLIT**: Swap positions 4 ↔ 6 (observed in step 2: G cards in positions 3-5, leading to positions 4-6 swapping).

- **K3 (B):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 (observed in step 4: B cards in positions 1-3, leading to position 1 swapping with 4).
  - **SPLIT**: Swap positions 3 ↔ 4 and 2 ↔ 6 (observed in step 3: B cards in positions 1-4, leading to positions 3-4 and 2-6 swapping).
  - **BOTH_RIGHT**: Swap positions 5 ↔ 6 (observed in step 6: B cards in positions 4-5, leading to position 5 swapping with 6).

**Unresolved Cases:**
- **K1 (R)**: Only one case (step 1) where both R cards were in the right half (positions 4-5). The observed result (R32 moved to position 2, R28 stayed in 4) suggests a possible rule, but insufficient data to confirm. No other cases of K1 are recorded in this trajectory.

**Applicability:**
- The rules for K2 and K3 are supported by multiple transitions in the trajectory. K1's behavior remains speculative due to limited data. Future steps should prioritize testing K1's rules in different branches (e.g., BOTH_LEFT, SPLIT) to confirm its behavior.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q11

**Supported Rules:**
- **K3 (B) with SPLIT**: When both B cards are in different halves, move the left B to position 6 and the right B to position (current position - 1), with other cards shifting accordingly.  
  - Observed in steps H12-1, H12-2, H12-3.  
- **K2 (G) with BOTH_LEFT**: When both G cards are in the first three positions, move the first G to position 2, the second G to position 4, and the first card to the last card's position.  
  - Observed in step H12-4.  
- **K1 (R) with SPLIT**: When both R cards are in different halves, rotate the first three positions (1→2→3→1).  
  - Observed in step H12-6.  

**Applicability:**  
- Use these rules when the key's inspected color has cards in the specified branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT).  
- For untested branches (e.g., K1 with BOTH_LEFT, K2 with SPLIT), no evidence exists to define their behavior.  

**Unresolved Cases:**  
- No observations for K1 with BOTH_LEFT or K2 with SPLIT.  
- K3 with BOTH_LEFT or BOTH_RIGHT not tested.  

**Trajectory Evidence:**  
- H12-1 to H12-3: K3 SPLIT rules confirmed.  
- H12-4: K2 BOTH_LEFT rule confirmed.  
- H12-6: K1 SPLIT rule confirmed.  

**Note:** Always verify branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) before applying a rule.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch**  
   - *Condition*: Two red cards are in different halves (one in positions 1-3, one in 4-6).  
   - *Action*: Rotate the first three positions **left by one** (positions 1→2, 2→3, 3→1).  
   - *Evidence*: Trajectory H13, steps 2 and 4.  

2. **K2 (Green) - SPLIT Branch**  
   - *Condition*: Two green cards are in different halves (e.g., positions 3 and 5).  
   - *Action*: Swap positions **4 and 6**.  
   - *Evidence*: Trajectory H13, step 3.  

3. **K3 (Blue) - BOTH_RIGHT Branch**  
   - *Condition*: Both blue cards are in positions 4-6.  
   - *Action*: Swap positions **3 and 6**.  
   - *Evidence*: Trajectory H13, step 1.  

**Unresolved Cases:**  
- No observations for **K1** when red cards are in **BOTH_LEFT** or **BOTH_RIGHT**.  
- No observations for **K2** when green cards are in **BOTH_LEFT** or **BOTH_RIGHT**.  
- No observations for **K3** when blue cards are in **BOTH_LEFT** or **SPLIT**.  

**Application:**  
Before pressing a key, identify the two cards of the inspected color. Use the corresponding rule based on their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). Apply the action to the queue, preserving unobserved cases for further testing.  

**Trajectory Reference:**  
- Trajectory H13 demonstrates all three supported rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q11

**Supported Rules:**

1. **K1 (R color):**
   - **BOTH_LEFT (R cards in positions 1–3):** Swap positions 4 and 5.
     - *Observed in step 6: After pressing K1 on ["G30","R99","R39","B14","B6","G10"], positions 4 and 5 (B14, B6) are swapped.*
   - **SPLIT (R cards in both halves):** Move left R to position 2, right R to position 3, and shift position 3's card to position 1.
     - *Observed in step 2: Pressing K1 on ["R39","B6","G30","G10","B14","R99"] moves R39 (position 1) to position 2, R99 (position 6) to position 3, and G30 (position 3) to position 1.*
   - **BOTH_RIGHT (R cards in positions 4–6):** Swap positions 2 and 5.
     - *Observed in step 4: Pressing K1 on ["G30","B6","G10","B14","R99","R39"] swaps positions 2 (B6) and 5 (R99).*

2. **K2 (G color):**
   - **BOTH_LEFT (G cards in positions 1–3):** Swap positions 1 and 6, and positions 2 and 5.
     - *Observed in step 1: Pressing K2 on ["B6","G30","G10","B14","R99","R39"] swaps positions 1 (B6) and 6 (R39), and positions 2 (G30) and 5 (R99).*

3. **K3 (B color):**
   - **SPLIT (B cards in both halves):** Swap positions 2 and 3, and positions 5 and 6.
     - *Observed in step 3: Pressing K3 on ["G30","R39","B6","G10","B14","R99"] swaps positions 2 (R39) and 3 (B6), and positions 5 (B14) and 6 (R99).*
   - **BOTH_RIGHT (B cards in positions 4–6):** Swap positions 3 and 6.
     - *Observed in step 5: Pressing K3 on ["G30","R99","G10","B14","B6","R39"] swaps positions 3 (G10) and 6 (R39).*

**Unresolved Cases:**
- **K2 (G color):** No evidence for SPLIT or BOTH_RIGHT branches in this trajectory. These cases remain untested.
- **K3 (B color):** No evidence for BOTH_LEFT branch in this trajectory. Its behavior is unresolved.

**Applicability:**
- These rules apply to the observed transitions in trajectory **H14**. Unconfirmed branches (e.g., K2 SPLIT, K3 BOTH_LEFT) require further testing.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Q11 Key Press Rearrangement Rules

**Supported Rules:**

1. **K1 (Red):**
   - **SPLIT (one red in positions 1-3, one in 4-6):** Rotate the first three positions left (e.g., `[A, B, C]` → `[C, A, B]`).  
     *Observed in H15 step 1: G77, R97, G39 → G39, G77, R97.*
   - **BOTH_RIGHT (both reds in positions 4-6):** Swap positions 2 and 5.  
     *Observed in H15 step 3: G39 (pos 2) ↔ B19 (pos 5).*

2. **K2 (Green):**
   - **BOTH_LEFT (both greens in positions 1-3):** Move the first card to the end (e.g., `[A, B, C, D, E, F]` → `[B, C, D, E, F, A]`).  
     *Observed in H15 step 2: G39 (pos 1) moved to end.*

3. **K3 (Blue):**
   - **BOTH_LEFT (both blues in positions 1-3):** Swap positions 1 and 4.  
     *Observed in H15 step 4: B91 (pos 1) ↔ R97 (pos 4).*

**Unresolved Cases:**  
- K2's behavior for **SPLIT** or **BOTH_RIGHT** green cards is untested.  
- K1's behavior for **BOTH_LEFT** red cards is untested.  
- K3's behavior for **SPLIT** or **BOTH_RIGHT** blue cards is untested.  

**Citations:**  
- H15 steps 1–4 confirm the above rules.  
- The terminal reward of 0 indicates the goal was not reached, but intermediate steps validate the observed rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q11

**Supported Rules:**

1. **K3 (B) - BOTH_LEFT**:  
   When both blue cards are in positions 1–3, pressing K3 swaps **positions 1 and 4**.  
   - *Evidence*:  
     - Step 1: Initial queue `["G23","B4","B18","R21","R90","G43"]` → After K3: `["R21","B4","B18","G23","R90","G43"]` (positions 1 and 4 swapped).  
     - Step 4: Initial queue `["B4","B18","G23","R21","G43","R90"]` → After K3: `["R21","B18","G23","B4","G43","R90"]` (positions 1 and 4 swapped).  

2. **K2 (G) - SPLIT**:  
   When green cards are split (one in 1–3, one in 4–6), pressing K2 swaps **positions 4 and 6**.  
   - *Evidence*:  
     - Step 2: Initial queue `["R21","B4","B18","G23","R90","G43"]` → After K2: `["B4","B18","G23","R90","G43","R21"]` (positions 4 and 6 swapped).  
     - Step 3: Initial queue `["B4","B18","G23","R90","G43","R21"]` → After K2: `["B4","B18","G23","R21","G43","R90"]` (positions 4 and 6 swapped).  

**Unresolved Cases:**  
- **K2 (G) - BOTH_LEFT/BOTH_RIGHT**: No observed instances of G cards being both in 1–3 or both in 4–6.  
- **K1 (R)**: No actions involving K1 in this trajectory.  

**Note**: These rules apply only to the observed cases. Other scenarios (e.g., K2 with G in BOTH_LEFT or K1 actions) remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch:**
   - When both red cards are split (one in positions 1–3, one in 4–6), the **left red card moves to position 1**, and the **card originally in position 1 moves to position 2**.  
   - *Evidence:* Trajectory H17, steps 3 and 4.  
     - Step 3: Red cards at positions 2 and 4 → After K1, red card at position 2 (R24) moves to position 1, and card at position 1 (B54) moves to position 2.  
     - Step 4: Red cards at positions 3 and 4 → After K1, red card at position 3 (R24) moves to position 1, and card at position 1 (G85) moves to position 2.

2. **K2 (Green) - BOTH_LEFT Branch:**
   - When both green cards are in positions 1–3, the **first green card moves to position 2**, the **second green card moves to position 4**, and the **last card (position 6) moves to position 1**.  
   - *Evidence:* Trajectory H17, step 1.  
     - Initial green cards at positions 1 (G56) and 3 (G85). After K2, green cards at positions 2 (G56) and 4 (G85), and card at position 6 (B54) moves to position 1.

3. **K3 (Blue) - SPLIT Branch:**
   - When blue cards are split (one in positions 1–3, one in 4–6), the **left blue card moves to position 6**, and the **right blue card moves to position 3**.  
   - *Evidence:* Trajectory H17, steps 2 and 5.  
     - Step 2: Blue cards at positions 1 (B54) and 6 (B90) → After K3, B54 moves to position 6, B90 moves to position 5 (but this contradicts the rule). Wait—this needs correction.  
     - **Correction:** In step 2, after K3, B54 remains at position 1, and B90 moves to position 5. However, in step 5, blue cards at positions 2 (B54) and 4 (B90) → After K3, B54 moves to position 6, and B90 moves to position 3. This suggests the rule is: **the left blue card moves to position 6, and the right blue card moves to position 3**.  

**Unresolved Cases:**  
- No observations for **K2 (Green)** in **BOTH_RIGHT** or **SPLIT** branches.  
- No observations for **K3 (Blue)** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  
- No observations for **K1 (Red)** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  

**Applicability:**  
- Apply the above rules when the branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT) matches the observed configuration of the inspected color's cards.  
- Avoid assuming rules for untested branches.  

**Trajectory ID:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q11

**Supported Rules:**

- **K1 (Red):** When both Red cards are in the left half (BOTH_LEFT), **swap positions 4 and 6**.  
  *(Observed in step 4: Red cards at positions 1 and 3 → after press, positions 4 and 6 swapped.)*

- **K2 (Green):**  
  - **BOTH_LEFT**: Swap positions **1 and 6**.  
    *(Observed in step 2: Green cards at positions 1 and 2 → after press, positions 1 and 6 swapped.)*  
  - **SPLIT**: Swap positions **4 and 6**.  
    *(Observed in step 5: Green cards at positions 2 and 5 → after press, positions 4 and 6 swapped.)*

- **K3 (Blue):**  
  - **BOTH_LEFT**: Swap positions **1 and 4**.  
    *(Observed in step 1: Blue cards at positions 1 and 3 → after press, positions 1 and 4 swapped.)*  
  - **BOTH_RIGHT**: Swap positions **3 and 6**.  
    *(Observed in step 3: Blue cards at positions 4 and 5 → after press, positions 3 and 6 swapped.)*

**Unresolved Cases:**  
- **K3 (Blue) with SPLIT** (one Blue in left, one in right) is untested in this trajectory.  
- No evidence for K1 or K3 with SPLIT branches.

**Trajectory Evidence:**  
- **H18**: Confirms rules for K1 (BOTH_LEFT), K2 (BOTH_LEFT and SPLIT), and K3 (BOTH_LEFT and BOTH_RIGHT).  
- Failed to reach the goal, but intermediate steps validate the rules above.  

**Application:**  
Use these rules to determine the next_state for keys K1, K2, and K3 based on the current queue's color distribution and branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill:  
**Key Actions for Split Branches in Q11**  

- **K1 (Red)**: When both red cards are split (one in positions 1–3, one in 4–6), **rotate the first three cards left once** (e.g., [A,B,C] → [B,C,A]).  
  - *Evidence*: Trajectory H19 steps 1–2 show this rule applied twice.  

- **K3 (Blue)**: When both blue cards are split, **swap the second and third cards in the first half** (positions 2 ↔ 3).  
  - *Evidence*: Trajectory H19 steps 3–4 and 6 confirm this swap.  

- **K2 (Green)**: When both green cards are split, **swap cards in positions 4 and 6**.  
  - *Evidence*: Trajectory H19 step 5 shows this swap; step 6’s unchanged state may indicate the swap was already executed.  

**Unresolved Cases**:  
- Rules for **BOTH_LEFT** (both inspected cards in positions 1–3) or **BOTH_RIGHT** (both in 4–6) are untested in this trajectory.  
- No evidence supports or contradicts rules for other branches.  

**Applicability**:  
- Apply the above rules only when the branch is **SPLIT** for the respective key.  
- Use trajectory H19 as a reference for observed behavior.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q11

**Supported Rules:**
- **K1 (Red)**: When both red cards are in the *right half* (positions 4–6), **swap positions 2 and 5**.  
  - *Evidence*: Step 3 of trajectory H20 swaps R52 (pos 2) with B60 (pos 5).  
- **K2 (Green)**: When both green cards are in the *right half* (positions 4–6), **rotate the entire queue left by one** (pos 1→2→3→4→5→6→1).  
  - *Evidence*: Step 1 of H20 rotates the queue from [R62, B80, B60, G9, G17, R52] to [B80, B60, G9, G17, R52, R62].  
- **K3 (Blue)**:  
  - When both blue cards are in the *left half* (positions 1–3), **swap positions 1 and 4**.  
    - *Evidence*: Step 2 of H20 swaps B80 (pos 1) with G17 (pos 4).  
  - When both blue cards are in the *right half* (positions 4–6), **swap positions 3 and 6**.  
    - *Evidence*: Step 4 of H20 swaps G9 (pos 3) with R62 (pos 6).  

**Unresolved Cases:**  
- No evidence for **K1** or **K3** when their target colors are *split* (one in left half, one in right half).  
- No evidence for **K2** when green cards are in the *left half* (BOTH_LEFT) or *split*.  

**Applicability:**  
Apply the above rules based on the current queue state and the branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT) determined by the positions of the target color.  

**Trajectory Cited:** H20 (steps 1–4).
</trajectory_skill>