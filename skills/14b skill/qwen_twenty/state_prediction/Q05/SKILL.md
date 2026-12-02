<trajectory_skill id="H01">


### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):**  
  - **BOTH_RIGHT:** Move the leftmost B in positions 4–6 to position 1.  
  - **SPLIT:** Move the left B (positions 1–3) to position 6, and the right B (positions 4–6) to position 4.  

- **K2 (R):**  
  - **BOTH_RIGHT:** Move the leftmost R in positions 4–6 to position 2.  

- **K3 (G):**  
  - **BOTH_RIGHT:** Move the leftmost G in positions 4–6 to position 1.  
  - **SPLIT:** Move the right G (positions 4–6) to position 1, and the left G (positions 1–3) to position 2.  
  - **BOTH_LEFT:** Move the rightmost G in positions 1–3 to position 6.  

**Applicability:**  
These rules are derived from observations in trajectory **H01**, where:  
- **K1** acted on split and both-right B cards (steps 4–5).  
- **K2** acted on both-right R cards (step 1).  
- **K3** acted on both-right, split, and both-left G cards (steps 2–3, 6).  

**Unresolved Cases:**  
- **K2** behavior for SPLIT or BOTH_LEFT is untested.  
- **K1** behavior for BOTH_LEFT is untested.  
- **K3** behavior for SPLIT may involve additional swaps not fully confirmed.  

**Evidence:**  
- Trajectory **H01** confirms the above rules for observed cases.  
- No conflicting observations in the provided data.  

**Note:** A single trajectory cannot confirm universal rules, but these patterns are consistent with the evidence.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q05

**Supported Rules:**

- **K1 (B):**
  - **BOTH_LEFT**: Swap positions 3 and 5 (observed in step 5: [B8, B47, G37, R10, R45, G44] → [B8, B47, R45, R10, G37, G44]).
  - **BOTH_RIGHT**: Swap positions 1 and 4 (observed in step 3: [G37, R10, R45, B47, B8, G44] → [B47, G37, R10, R45, B8, G44]).

- **K2 (R):**
  - **BOTH_LEFT**: Swap position 1 with 4, and shift red cards to positions 2 and 3 (observed in step 1: [R10, R45, G37, B8, G44, B47] → [B47, R10, R45, G37, B8, G44]).

- **K3 (G):**
  - **BOTH_RIGHT**: Swap positions 1 and 4 (observed in step 2: [B47, R10, R45, G37, B8, G44] → [G37, R10, R45, B47, B8, G44]).
  - **SPLIT**: Swap positions 1 and 5, and positions 2 and 4 (observed in step 4: [B47, G37, R10, R45, B8, G44] → [B8, B47, G37, R10, R45, G44]).

**Applicability:**  
These rules apply when the respective key's color cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The effects are deterministic based on the observed trajectory.

**Unresolved Cases:**  
- **K3 (G)**: The SPLIT case is only observed once; further testing is needed to confirm consistency.  
- **K1 (B)**: The SPLIT case (blues in both halves) is untested.  
- **K2 (R)**: Effects when red cards are not in the left half (e.g., SPLIT or BOTH_RIGHT) are untested.  

**Trajectory Evidence:**  
- **H02**: Confirms rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (BOTH_RIGHT, SPLIT).  
- **No contradictions** in the observed transitions.  

**Note:** A single example does not confirm universal rules, but the observed patterns align with the trajectory's success.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B inspection):**  
   - *When the two B cards are in SPLIT positions (one in positions 1-3, one in 4-6), pressing K1 causes a left rotation of the entire queue.*  
   - **Evidence:**  
     - Trajectory H03: Steps 2, 3, and 4 show that pressing K1 when B cards are split results in a left rotation (e.g., `[R88, G88, B32, R52, G93, B36]` → `[G88, B32, R52, G93, B36, R88]`).  
     - Consistent across multiple steps in the same trajectory.

2. **K2 (R inspection):**  
   - *When the two R cards are in SPLIT positions, pressing K2 swaps the two G cards (positions 2 and 5 in the initial state).*  
   - **Evidence:**  
     - Trajectory H03: Step 1 shows pressing K2 with R cards split (positions 1 and 4) swaps G93 (position 2) and G88 (position 5).

**Unresolved Cases:**

- **K3 (G inspection):** No observations in this trajectory. The effect of pressing K3 in any state remains untested.  
- **Other states for K1/K2:** Rules for K1/K2 when B/R cards are in `BOTH_LEFT` or `BOTH_RIGHT` positions are not observed here.  

**Applicability:**  
- Use the above rules for K1 and K2 when their respective inspected colors are in SPLIT positions.  
- Avoid assuming these rules apply to other states (e.g., `BOTH_LEFT` or `BOTH_RIGHT`) or to K3 without further evidence.  

**Citations:**  
- Trajectory H03: Steps 1–4 confirm the observed behavior for K1 (B split → rotation) and K2 (R split → G swap).
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K3 (G) - Split Case:**  
   When both G cards are split (one in positions 1–3, one in 4–6), pressing **K3** swaps their positions across the halves. For example, G77 (position 3) and G86 (position 5) → G77 moves to position 1, G86 to position 4. Subsequent presses continue this pattern, gradually moving the G cards toward the left half.  
   - *Evidence:* Steps 1–3 of trajectory **H04**.

2. **K2 (R) - Split Case:**  
   When both R cards are split, pressing **K2** swaps their positions between the halves. For example, R79 (position 2) and R16 (position 5) → R16 moves to position 2, R79 to position 5.  
   - *Evidence:* Step 4 of **H04**.

3. **K1 (B):**  
   - **BOTH_RIGHT Case:** When both B cards are in positions 4–6, pressing **K1** moves the leftmost B to the front. For example, B26 (position 4) and B22 (position 6) → B26 moves to position 1.  
   - **SPLIT Case:** When B cards are split (one in positions 1–3, one in 4–6), pressing **K1** swaps their positions. For example, B26 (position 1) and B22 (position 6) → B22 moves to position 5, B26 to position 6.  
   - *Evidence:* Steps 5–6 of **H04**.

**Unresolved Cases:**  
- **K1 (B):** Effects when both B cards are in the left half (positions 1–3) are untested.  
- **K2 (R):** Effects when both R cards are in the same half (BOTH_LEFT or BOTH_RIGHT) are untested.  
- **K3 (G):** Effects when both G cards are in the same half (BOTH_LEFT or BOTH_RIGHT) are untested.  

**Applicability:**  
This skill applies to the observed cases in **H04**. Other scenarios (e.g., untested cases above) require further evidence.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q05

**Observed Rules:**
- **K2 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K2 swaps the first red card (position 1) with the last blue card (position 6), and the second red card (position 3) moves to position 4.  
  *Evidence: Step 1 of H05 (before: R88 at 1, R52 at 3 → after: R88 at 2, R52 at 4; B36 at 1).*

- **K3 (G) - SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K3 swaps the green cards to positions 4 and 6.  
  *Evidence: Step 2 of H05 (before: G93 at 2, G88 at 5 → after: G93 at 4, G88 at 6).*

- **K3 (G) - BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K3 swaps the first green card (position 4) with the third card (position 3) and the second green card (position 6) remains.  
  *Evidence: Step 3 of H05 (before: G93 at 4, G88 at 6 → after: G93 at 1, G88 at 6).*

- **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 moves the right blue card (position 5) to position 3.  
  *Evidence: Step 4 of H05 (before: B32 at 5 → after: B32 at 3).*

- **K1 (B) - BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K1 leaves the queue unchanged.  
  *Evidence: Step 7 of H05 (no change after pressing K1 with B32 and B36 in positions 1–2).*

**Unresolved Cases:**
- **K2 (R) - SPLIT**: No observed effect (trajectory does not test this case).
- **K3 (G) - BOTH_LEFT**: No observed effect (trajectory does not test this case).
- **K1 (B) - BOTH_RIGHT**: No observed effect (trajectory does not test this case).

**Applicability:**  
Use the tested rules for their respective cases. Avoid assuming effects for untested scenarios (e.g., K2 on split reds).  

**Trajectory Evidence:**  
- H05: Steps 1–7 (observed transitions for K2, K3, K1 in specific cases).
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q05

**Observed Rules from Trajectory H06:**

1. **K1 (B) - Split Case**  
   When both blue cards are split (one in positions 1–3, one in 4–6), pressing **K1** moves the left blue card to the **front** (position 1) and the right blue card to **position 4**.  
   - *Evidence*: Steps 3 and 5 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, G12, G35, B77, ...]` → After: `[B77, ..., B97, ...]` (B77 moves to front, B97 to position 4).  

2. **K2 (R) - BOTH_LEFT Case**  
   When both red cards are in the left half (positions 1–3), pressing **K2** swaps the first two elements of the queue and moves the red cards to **positions 3 and 4**.  
   - *Evidence*: Step 7 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, R40, R20, ...]` → After: `[G12, B97, R40, R20, ...]`.  

3. **K2 (R) - BOTH_RIGHT Case**  
   When both red cards are in the right half (positions 4–6), pressing **K2** swaps **positions 2 and 4**.  
   - *Evidence*: Step 2 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, B77, G35, G12, R40, R20]` → After: `[B97, G12, G35, B77, R40, R20]`.  

4. **K3 (G) - BOTH_RIGHT Case**  
   When both green cards are in the right half (positions 4–6), pressing **K3** swaps **positions 1 and 4**.  
   - *Evidence*: Step 6 (trajectory H06).  
   - *Example*:  
     - Before: `[B77, R40, R20, B97, G35, G12]` → After: `[B97, R40, R20, B77, G35, G12]`.  

**Unresolved Cases:**  
- **K2 (R) - SPLIT Case**: Only observed in step 1 (trajectory H06), where pressing K2 when red cards were split (positions 2 and 6) caused R40 to move to position 5 and other positional swaps. Further testing is needed to confirm if this is a consistent rule or an isolated effect.  
- **K3 (G) - BOTH_LEFT Case**: Only observed in step 4 (trajectory H06), where pressing K3 when green cards were in positions 1–2 caused G35 to move to position 6. The exact mechanism (e.g., swapping with position 6) requires additional validation.  

**Applicability:**  
Use the above rules when the color state (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed conditions. For untested cases (e.g., K2/SPLIT, K3/BOTH_LEFT), avoid assuming the rule unless further evidence confirms it.  

**Cited Trajectory:**  
- *H06*: Steps 1–7 (all transitions).  
- *Reward*: 1 (goal reached within budget).
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q05

**Observed Rule for K1 (B):**  
When the two B cards are in a **SPLIT** configuration (one in positions 1–3, the other in 4–6), pressing **K1** moves the **first card in the queue to the end**. This pattern is confirmed in steps 1, 3, and 5 of trajectory H07.  

**Unresolved Cases:**  
- **K2 (R):** Pressing K2 when R cards are SPLIT (step 2) swaps B cards (B40 and B44), but this effect is untested for other configurations.  
- **K3 (G):** Pressing K3 when G cards are in **BOTH_RIGHT** (step 4) swaps B cards (B40 and B44), but this behavior is untested for other G configurations (e.g., BOTH_LEFT or SPLIT).  

**Evidence Summary:**  
- **Supported:** K1’s effect on split B cards is consistent.  
- **Unruled Out:** K2 and K3 may have other rules, but insufficient data exists to confirm or reject them.  

**Trajectory Cited:** H07 (steps 1, 3, 5 for K1; steps 2, 4 for K2/K3).
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q05

**Observed Rules:**
- **K2 (R):**  
  - **SPLIT**: When the two red cards are in different halves, pressing K2 swaps their positions across the queue.  
    - Example: In *H08* step 1, red cards at positions 2 (R24) and 4 (R87) → after pressing K2, R87 moves to position 3, and R24 to position 5.  
  - **BOTH_RIGHT**: When both red cards are in the right half, pressing K2 swaps them to the left half.  
    - Example: In *H08* step 4, red cards at positions 1 (R24) and 3 (R87) → after pressing K2, R24 moves to position 2, and R87 to position 4.  

- **K3 (G):**  
  - **SPLIT**: When green cards are split, pressing K3 moves the right-side green card to the left and the left-side green card to the right.  
    - Example: In *H08* step 7, green cards at positions 2 (G4) and 5 (G33) → after pressing K3, G33 moves to position 1, and G4 to position 3.  

- **K1 (B):**  
  - **BOTH_LEFT**: When blue cards are both in the left half, pressing K1 moves the second blue card (farther from the front) to the right half.  
    - Example: In *H08* step 5, blue cards at positions 1 (B98) and 3 (B34) → after pressing K1, B34 moves to position 5.  
  - **BOTH_RIGHT**: When blue cards are both in the right half, pressing K1 swaps the first non-blue card in the left half with the first blue card in the right half.  
    - Example: In *H08* step 8, blue cards at positions 5 (B34) and 6 (B98) → after pressing K1, R87 (position 4) moves to position 1, and B34 moves to position 5.  

**Unresolved Cases:**  
- The exact rearrangement rules for **K1 (BOTH_LEFT)** and **K2 (BOTH_LEFT)** are partially observed but not fully confirmed.  
- No evidence yet for **K3 (BOTH_LEFT)** or **K3 (BOTH_RIGHT)**.  

**Applicability:**  
- Use the observed rules for K2 (SPLIT, BOTH_RIGHT), K3 (SPLIT), and K1 (BOTH_LEFT, BOTH_RIGHT) in future tasks.  
- Avoid assuming rules not supported by *H08* (e.g., K3 in BOTH_LEFT/RIGHT).  

**Citations:**  
- *H08* steps 1, 4, 5, 7, 8 illustrate the effects of key presses under different position cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q05

**Supported Rules:**

1. **K1 (B) - BOTH_RIGHT:**  
   When both blue cards are in positions 4–6 (right half), pressing K1 moves the **leftmost blue card** (position 4) to the front (position 1).  
   - *Observed in trajectory H09, step 2: B26 (position 4) → position 1.*

2. **K1 (B) - SPLIT:**  
   When blue cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps their positions:  
   - The **left blue card** moves to the end (position 6).  
   - The **right blue card** moves to position 5.  
   - *Observed in trajectory H09, step 4: B26 (position 1) → 6; B22 (position 6) → 5.*

3. **K3 (G) - BOTH_RIGHT:**  
   When both green cards are in positions 4–6 (right half), pressing K3 moves the **leftmost green card** (position 4) to the front (position 1).  
   - *Observed in trajectory H09, step 1: G86 (position 4) → position 1.*

**Unresolved Cases:**

- **K2 (R) - SPLIT:**  
  In trajectory H09, step 3, pressing K2 when red cards are split (positions 3 and 4) caused **green cards in positions 2 and 5** to swap. This effect is untested in other scenarios and may not generalize.  
  - *No other transitions in this trajectory or instance provide evidence for K2’s behavior in other cases (e.g., BOTH_LEFT, BOTH_RIGHT).*

**Conclusion:**  
The rules for K1 and K3 are supported by observed transitions. K2’s behavior when red cards are split is observed but untested. Future tasks should verify K2’s effects in other configurations (e.g., BOTH_LEFT or BOTH_RIGHT) to confirm consistency.  

**Trajectory Evidence:**  
- H09: Steps 1–4 (K3, K1, K2, K1) demonstrate the above rules.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q05

**Observed Rules:**

1. **K3 (G):**  
   - **BOTH_LEFT (both Gs in positions 1–3):** Moves the rightmost G in the left half to the end of the queue.  
     - *Example:* Trajectory H10, Step 1: G95 (position 3) → position 6. Step 2: G95 (position 2) → position 6.  
   - **Untested:** Effects when both Gs are in the right half (positions 4–6).  

2. **K1 (B):**  
   - **BOTH_RIGHT (both Bs in positions 4–6):** Moves the first B in the right half to the front.  
     - *Example:* Trajectory H10, Step 3: B58 (position 4) → position 1.  
   - **BOTH_LEFT (both Bs in positions 1–3):** Swaps non-B cards in positions 3 and 5 (speculative, based on Step 5).  
     - *Example:* Trajectory H10, Step 5: R18 (position 3) ↔ G14 (position 5).  
   - **Untested:** Effects when Bs are split (one in left, one in right).  

3. **K2 (R):**  
   - **SPLIT (one R in left, one in right):** Swaps the positions of the two R cards.  
     - *Example:* Trajectory H10, Step 7: R96 (position 2) ↔ R18 (position 5).  
   - **BOTH_RIGHT (both Rs in positions 4–6):** Moves the first R in the right half to position 2.  
     - *Example:* Trajectory H10, Step 6: R96 (position 4) → position 2.  
   - **Untested:** Effects when both Rs are in the left half (positions 1–3).  

**Unresolved Cases:**  
- K3 (G) with both Gs in the right half.  
- K1 (B) with split Bs.  
- K2 (R) with both Rs in the left half.  

**Applicability:**  
- Use the above rules to prioritize key presses based on the current positions of the inspected color's cards.  
- Avoid untested cases (e.g., K3 with Gs in the right) unless forced by the queue state.  

**Cited Trajectory:** H10 (Steps 1–7).
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B inspection):**  
   - **When both blue cards are in positions 4–6 (BOTH_RIGHT):**  
     Move the leftmost blue in the right half to position 1.  
     *Example:* Trajectory H11, step 1: `["G80","G57","R63","B40","R74","B44"]` → `["B40","G80","G57","R63","R74","B44"]` (B40 at position 4 → position 1).  

2. **K2 (R inspection):**  
   - **When both red cards are in positions 4–6 (BOTH_RIGHT):**  
     Swap the leftmost red in the right half with the card in position 2.  
     *Example:* Trajectory H11, step 2: `["B40","G80","G57","R63","R74","B44"]` → `["B40","R63","G57","G80","R74","B44"]` (R63 at position 4 ↔ G80 at position 2).  
   - **When both red cards are in positions 1–3 (BOTH_LEFT):**  
     Move the leftmost red to position 2 and the rightmost red to position 4.  
     *Example:* Trajectory H11, step 4: `["R74","B40","R63","G57","G80","B44"]` → `["B44","R74","B40","R63","G57","G80"]` (R74 at position 1 → 2; R63 at position 3 → 4).  

3. **K3 (G inspection):**  
   - **When green cards are split (one in positions 1–3, one in 4–6):**  
     Swap the left green (in positions 1–3) with the card in position 1.  
     *Example:* Trajectory H11, step 3: `["B40","R63","G57","G80","R74","B44"]` → `["R74","B40","R63","G57","G80","B44"]` (G57 at position 3 ↔ R74 at position 1).  

**Unresolved Cases:**  
- K1: Effects when blues are split or both in the left (positions 1–3).  
- K3: Effects when both greens are in the left or right.  
- K2: Effects when reds are split (one in positions 1–3, one in 4–6).  

**Evidence-Based Applicability:**  
- Rules 1–3 are supported by trajectory H11.  
- Unresolved cases remain untested and may have alternative explanations.  

**Caveat:**  
A single example cannot establish universal rules. Further testing is required for unobserved cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):** When both blue cards are in the left half (positions 1–3), swap positions 3 and 5.  
  *Evidence:* Step 2 of trajectory H12 (before: [B63, B49, G55, G72, R50, R85]; after: [B63, B49, R50, G72, G55, R85]).

- **K2 (R):** When both red cards are in the right half (positions 4–6), swap positions 2 and 4.  
  *Evidence:* Step 1 of trajectory H12 (before: [B63, G72, G55, B49, R50, R85]; after: [B63, B49, G55, G72, R50, R85]).

- **K3 (G):**  
  - When both green cards are in the right half (positions 4–6), swap positions 1 and 4.  
    *Evidence:* Step 3 of H12 (before: [B63, B49, R50, G72, G55, R85]; after: [G72, B49, R50, B63, G55, R85]).  
  - When green cards are split (one in left, one in right), swap positions 1 and 5.  
    *Evidence:* Step 4 of H12 (before: [G72, B49, R50, B63, G55, R85]; after: [G55, G72, B49, R50, B63, R85]).  
  - When both green cards are in the left half (positions 1–3), swap positions 2 and 6, and swap positions 4 and 5.  
    *Evidence:* Step 5 of H12 (before: [G55, G72, B49, R50, B63, R85]; after: [G55, B49, R50, B63, R85, G72]).

**Unresolved Cases:**  
- No evidence exists for K3 when green cards are split in other configurations (e.g., one in position 1 and one in 6).  
- No evidence for K1 or K2 when their respective colors are split or both in the right/left in other scenarios.  

**Applicability:**  
These rules apply to the observed conditions in trajectory H12. They are provisional and may not generalize to untested states.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B) - Split B Cards:**
   - When the two B cards are split (one in positions 1–3, one in 4–6), pressing **K1** swaps the **first card** with the **second B card** (in the right half) and the **last card** with the **first B card** (in the left half).  
   - *Evidence:* Step 3 of trajectory H13. Before: `[R96, G95, B70, R18, G14, B58]` → After: `[G95, B70, R18, G14, B58, R96]`.

2. **K2 (R) - BOTH_RIGHT R Cards:**
   - When the two R cards are both in the right half (positions 4–6), pressing **K2** swaps the **two B cards** in the left half (positions 1–3).  
   - *Evidence:* Step 6 of trajectory H13. Before: `[G14, B58, G95, B70, R18, R96]` → After: `[G14, B70, G95, B58, R18, R96]`.

3. **K3 (G) - Split G Cards:**
   - When the two G cards are split (one in positions 1–3, one in 4–6), pressing **K3** moves the **card at position 5** to the front and the **first card** to position 2.  
   - *Evidence:* Steps 1, 4, and 5 of trajectory H13. Example: Before `[G14, B70, R18, G95, R96, B58]` → After `[R96, G14, B70, R18, G95, B58]`.

**Unresolved Cases:**
- **K3 (G) - BOTH_LEFT or BOTH_RIGHT:** No evidence in this trajectory. The behavior of K3 when both G cards are in the same half is untested.
- **K1 (B) - BOTH_LEFT or BOTH_RIGHT:** No evidence for these configurations.
- **K2 (R) - Split or BOTH_LEFT:** Only the `BOTH_RIGHT` case is confirmed.

**Conclusion:**  
The observed rules apply to the tested configurations in trajectory H13. These actions were critical in achieving the goal. Untested scenarios (e.g., K3 with both G cards in the same half) require further exploration.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q05

**Observed Rules:**
1. **K1 (B) - Split Case:**  
   When both blue cards are split (one in left half, one in right), pressing **K1** moves the **left blue card to the front (position 1)** and the **right blue card to position (original position - 1)**.  
   - **Evidence:**  
     - Step 3: B71 (pos 3) → pos 2; B43 (pos 6) → pos 5.  
     - Step 4: B71 (pos 2) → pos 1; B43 (pos 5) → pos 4.  
   - **Unconfirmed Case:** Step 1 shows B43 (pos 1) → pos 6 and B71 (pos 4) → pos 3, which may be a special case or anomaly.

2. **K2 (R) - Split Case:**  
   When both red cards are split, pressing **K2** **swaps them**.  
   - **Evidence:** Step 2: R41 (pos 2) ↔ R37 (pos 5).  
   - **Unconfirmed Case:** Step 5 shows no swap of R cards (pos 3 ↔ 6), but unrelated G cards swapped (pos 2 ↔ 5). This may indicate a missing condition or data inconsistency.

**Unresolved Cases:**  
- **K1 (B) - Split Case:** Step 1’s behavior (B43 → pos 6, B71 → pos 3) does not align with the general rule.  
- **K2 (R) - Split Case:** Step 5’s lack of R-swap and G-swap suggests potential interactions with other card positions or unobserved rules.  

**Applicability:**  
- The rules apply when the inspected color is split.  
- **BOTH_LEFT** and **BOTH_RIGHT** cases are untested in this trajectory.  

**Conclusion:**  
Use the observed split rules for K1 and K2, but treat untested scenarios (e.g., K1 with left B in pos 1, K2 with R in different split positions) as unresolved.  

---  
**Trajectory ID:** H14  
**Observations:** Steps 1–7 confirm split-case behavior for K1 (partial) and K2 (partial).
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q05

**Key Rules Observed:**

1. **K1 (B) - Both Blue Cards in Right Half (Positions 4–6):**  
   - **Action:** Swap position 1 with position 4.  
   - **Evidence:** In trajectory H15, initial queue `[R27, R60, G8, G85, B90, B69]` → after K1, `[G85, R27, R60, G8, B90, B69]`. Position 1 (R27) and position 4 (G85) swapped.

2. **K2 (R) - Both Red Cards in Left Half (Positions 1–3):**  
   - **Action:** Swap position 1 with position 6.  
   - **Evidence:** In trajectory H15, queue `[G85, R27, R60, G8, B90, B69]` → after K2, `[B69, G85, R27, R60, G8, B90]`. Position 1 (G85) and position 6 (B69) swapped.

3. **K3 (G) - Green Cards Split (One in Left, One in Right):**  
   - **Action:** Move leftmost green to position 1, rightmost green to position 3.  
   - **Evidence:** In trajectory H15, queue `[B69, G85, R27, R60, G8, B90]` → after K3, `[G8, B69, G85, R27, R60, B90]`. G8 (position 5) moved to 1, G85 (position 2) moved to 3.

4. **K3 (G) - Both Green Cards in Left Half (Positions 1–3):**  
   - **Action:** Swap positions 1 and 2.  
   - **Evidence:** In trajectory H15, queue `[G8, B69, G85, R27, R60, B90]` → after K3, `[G8, G85, R27, R60, B90, B69]`. Positions 1 (G8) and 2 (B69) swapped.

---

**Unresolved Cases:**  
- No evidence for K1 when blue cards are split or both in left.  
- No evidence for K2 when red cards are split or both in right.  
- No evidence for K3 when both green cards are in right half.  

**Applicability:**  
- Rules apply only to the observed conditions in trajectory H15.  
- Actions may vary in untested scenarios.  

**Cited Trajectory:** H15 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q05

**Observed Rules:**
1. **K3 (G) - BOTH_LEFT (G cards in positions 1–3):**  
   - When both G cards are in the left half (e.g., positions 1 and 2), pressing K3 moves the second G to the end (position 6) and swaps the first G with the first R card (e.g., step 6: G5 moved from position 2 to 6, R90 moved to position 2).  
   - *Evidence:* Step 6: `["G30", "G5", "R90", "R99", "B61", "B52"]` → `["G30", "R90", "R99", "B61", "B52", "G5"]`.

2. **K3 (G) - SPLIT (G cards in left and right halves):**  
   - When G cards are split (e.g., positions 3 and 6), pressing K3 moves the left G to position 4 and swaps the right G with the leftmost B (e.g., step 1: G5 moved from 3→4, B52 and B61 swapped).  
   - *Evidence:* Step 1: `["B52", "R90", "G5", "R99", "B61", "G30"]` → `["B61", "B52", "R90", "G5", "R99", "G30"]`.

3. **K3 (G) - BOTH_RIGHT (G cards in positions 4–6):**  
   - When both G cards are in the right half (e.g., positions 4 and 6), pressing K3 moves the left G to the front (position 1) and swaps the right G with the leftmost B (e.g., step 3: G5 moved from 4→1, B61 moved from 1→4).  
   - *Evidence:* Step 3: `["B61", "B52", "R99", "G5", "R90", "G30"]` → `["G5", "B52", "R99", "B61", "R90", "G30"]`.

4. **K1 (B) - BOTH_LEFT (B cards in positions 1–3):**  
   - When both B cards are in the left half (e.g., positions 1 and 2), pressing K1 swaps the third and fifth cards (e.g., step 2: R90 and R99 swapped).  
   - *Evidence:* Step 2: `["B61", "B52", "R90", "G5", "R99", "G30"]` → `["B61", "B52", "R99", "G5", "R90", "G30"]`.

5. **K2 (R) - SPLIT (R cards in positions 3 and 5):**  
   - When R cards are split, pressing K2 moves the right R to position 2 and swaps the left R with the second G (e.g., step 4: R90 moved from 5→2, G5 moved from 4→5).  
   - *Evidence:* Step 4: `["G5", "B52", "R99", "B61", "R90", "G30"]` → `["G5", "R90", "R99", "B61", "B52", "G30"]`.

6. **K2 (R) - BOTH_LEFT (R cards in positions 2–3):**  
   - When both R cards are in the left half, pressing K2 swaps the first two cards (G30 and G5) and moves the R cards to positions 2–3 (e.g., step 5: G30 and G5 swapped, R90 and R99 remained).  
   - *Evidence:* Step 5: `["G5", "R90", "R99", "B61", "B52", "G30"]` → `["G30", "G5", "R90", "R99", "B61", "B52"]`.

---

**Unresolved Cases:**
- **K1 (B) - SPLIT/BOTH_RIGHT:** No observations test K1's behavior when B cards are split or in the right half.
- **K2 (R) - BOTH_RIGHT:** No observations test K2's behavior when R cards are in the right half.
- **K3 (G) - SPLIT/BOTH_RIGHT:** While patterns are observed, the exact mechanics (e.g., whether swaps are deterministic or depend on other factors) remain partially ambiguous.

**Applicability:**
- The above rules apply **only when the observed conditions match** (e.g., specific positions of the inspected color).  
- **Unconfirmed** whether these rules hold universally or if exceptions exist (e.g., different rearrangements in other states).  

**Trajectory Evidence:**
- **H16** confirms the above rules for K1, K2, and K3 under specific split/both cases.  
- **No reward** indicates the goal was not reached within the budget, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q05

**Supported Rules:**
- **K1 (B):** When both blue cards are in positions 1–3 (**BOTH_LEFT**), swap positions **3 ↔ 5**.
- **K2 (R):** When both red cards are in positions 4–6 (**BOTH_RIGHT**), swap positions **2 ↔ 4**.
- **K3 (G):** When green cards are split (one in 1–3, one in 4–6, **SPLIT**), swap positions **3 ↔ 5**.

**Applicability:**
- These rules are confirmed by transitions in trajectory **H17**:
  - **K1** in **BOTH_LEFT** (step 1): Swapped B71 (pos 3) ↔ G29 (pos 5).
  - **K2** in **BOTH_RIGHT** (steps 2 and 7): Swapped positions 2 ↔ 4 (e.g., G34 ↔ R41).
  - **K3** in **SPLIT** (step 3): Swapped positions 3 ↔ 5 (G29 ↔ B71).

**Unresolved Cases:**
- **K1** in **SPLIT** or **BOTH_RIGHT** (not observed in H17).
- **K2** in **SPLIT** or **BOTH_LEFT** (e.g., step 4: red cards in positions 3 and 6).
- **K3** in **BOTH_LEFT** or **BOTH_RIGHT** (not tested in H17).

**Note:** A single trajectory cannot confirm "always" or "never" rules. For example, K3's **SPLIT** rule might not apply if green cards are in positions 2 and 5 (not tested).
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q05

**Supported Rules:**

- **K1 (Blue):**  
  When both blue cards are in the **right half** (positions 4–6), pressing K1 swaps the **first blue card** (position 4) with **position 1**.  
  *Evidence:* Step 3 of trajectory H18 (before: [G25, G19, R69, B10, B72, R86]; after: [B10, G25, G19, R69, B72, R86]).

- **K3 (Green):**  
  - If both green cards are in the **right half** (positions 4–6), pressing K3 swaps the **first green card** (position 4) with **position 1**.  
    *Evidence:* Step 1 of H18 (before: [B72, R69, B10, G19, G25, R86]; after: [G19, R69, B10, B72, G25, R86]).  
  - If both green cards are in the **left half** (positions 1–3), pressing K3 swaps the **second green card** (position 3) with **position 6**.  
    *Evidence:* Step 4 of H18 (before: [B10, G25, G19, R69, B72, R86]; after: [B10, G19, R69, B72, R86, G25]).  
  - If green cards are **split** (one in left, one in right), pressing K3 swaps the two green cards.  
    *Evidence:* Step 2 of H18 (before: [G19, R69, B10, B72, G25, R86]; after: [G25, G19, R69, B10, B72, R86]).

**Unresolved Cases:**  
- **K2 (Red):** No observations in H18; behavior is untested.  
- **K1 (Blue) with split blues:** Not observed in H18.  
- **K3 (Green) with split greens in other configurations:** Only one split case tested (step 2).  

**Applicability:**  
This skill applies to the observed conditions in trajectory H18. Alternative explanations (e.g., different positions for swaps) remain possible without additional data.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):**  
  - When **SPLIT** (one B card in positions 1–3, one in 4–6), swap the B cards to **positions 2 and 4** (observed in H19 step 2).  
  - When **BOTH_LEFT**, no change (observed in H19 step 4).  

- **K2 (R):**  
  - When **SPLIT** (one R card in positions 1–3, one in 4–6), swap the R cards to **positions 2 and 5** (observed in H19 step 6).  
  - When **BOTH_RIGHT**, move the leftmost R card to **position 2** (observed in H19 step 5).  

- **K3 (G):**  
  - When **BOTH_LEFT**, move the two G cards to **positions 1 and 6** (observed in H19 step 1).  
  - When **BOTH_RIGHT**, no change (observed in H19 step 3).  

**Unresolved Cases:**  
- K1’s effect when **BOTH_RIGHT** (not tested).  
- K3’s effect when **SPLIT** (not tested).  
- K2’s effect when **BOTH_LEFT** (not tested).  

**Evidence:**  
- H19 steps 2, 4, 5, 6 confirm the above rules.  
- Unobserved cases (e.g., K1 on BOTH_RIGHT) remain untested.  

**Applicability:**  
- Use K1 to resolve SPLIT B cards, K2 for SPLIT R cards, and K3 for BOTH_LEFT G cards. Avoid untested scenarios unless forced.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q05

**Supported Rules:**

1. **K2 (R) - SPLIT Case:**  
   When the two red cards are split (one in positions 1–3, one in 4–6), pressing **K2** swaps them.  
   - **Evidence:** Step 3 of trajectory H20: R30 (pos 2) and R54 (pos 5) swapped after K2 press.  
   - **Unresolved:** Step 1 of H20 shows K2 with split R cards (pos 3 and 6) did **not** swap them, but this may reflect a different rule or an error in analysis (e.g., other card interactions).  

2. **K1 (B) - BOTH_RIGHT Case:**  
   When the two blue cards are in the second half (positions 4–6), pressing **K1** moves the first blue card in the second half to the front.  
   - **Evidence:** Step 5 of H20: B20 (pos 4) moved to pos 1 after K1 press.  
   - **Unresolved:** Step 2 of H20 shows K1 with split B cards (pos 1 and 4) resulted in B20 moving to pos 3, which may require further testing to confirm a distinct rule for SPLIT cases.  

3. **K3 (G) - SPLIT Case:**  
   When the two green cards are split, pressing **K3** swaps them and shifts other cards accordingly.  
   - **Evidence:** Step 4 of H20: G98 (pos 1) and G84 (pos 4) moved to pos 2 and 5 after K3 press.  
   - **Unresolved:** The exact mechanism (e.g., direct swap or interaction with other cards) is not fully clarified by this step alone.  

**Untested Possibilities:**  
- Whether K1 (B) with SPLIT cases (e.g., one B in 1–3, one in 4–6) consistently moves the second-half B card to the front.  
- Whether K3 (G) with BOTH_LEFT or BOTH_RIGHT cases has a distinct rule.  

**Conclusion:**  
Use **K2** to swap split red cards, **K1** to move the first blue card in the second half to the front, and **K3** to handle split green cards. Further testing is needed to resolve ambiguities in SPLIT cases for K1 and K3.  

**Trajectory Cited:** H20 (steps 3, 4, 5).
</trajectory_skill>