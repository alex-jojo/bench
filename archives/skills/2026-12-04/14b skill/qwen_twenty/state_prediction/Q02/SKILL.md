<trajectory_skill id="H01">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When both B cards are in positions 1–3 (BOTH_LEFT), swap cards at positions **2** and **5**.  
  *Evidence*: Trajectory H01, step 1: Pressing K1 with B cards in positions 1 and 3 caused G79 (pos 2) and G68 (pos 5) to swap.  
- **K2 (G)**: When G cards are split (one in positions 1–3, one in 4–6), swap cards at positions **3** and **6**.  
  *Evidence*: Trajectory H01, steps 2 and 5: Pressing K2 with G cards in positions 2 & 5 (step 2) and 2 & 6 (step 5) both caused positions 3 and 6 to swap.  
- **K3 (R)**: When R cards are split (one in positions 1–3, one in 4–6), swap cards at positions **4** and **5**.  
  *Evidence*: Trajectory H01, steps 3 and 4: Pressing K3 with R cards in positions 3 & 4 (step 3) and 3 & 6 (step 4) both caused positions 4 and 5 to swap.  

**Unresolved Cases:**  
- No observations for K1 when B cards are in positions 4–6 (BOTH_RIGHT) or split.  
- No observations for K3 when R cards are in positions 4–6 (BOTH_RIGHT) or split.  
- No observations for K2 when G cards are in positions 4–6 (BOTH_RIGHT).  

**Applicability:**  
Apply the above rules when the inspected color's cards are in the specified configuration (BOTH_LEFT/SPLIT). Unobserved configurations remain untested and may have different effects.  

**Trajectory Cited:** H01.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q02

**Key Rules Observed:**

- **K1 (B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Swap the rightmost B with the first R in the right half.  
    *Example:* Trajectory H02 Step 2: B89 (pos 2) swapped with R26 (pos 5).  
  - **SPLIT** (one B in left, one in right): Move the left B to the front.  
    *Example:* Trajectory H02 Step 3: B24 (pos 3) moved to pos 1.  
  - **BOTH_RIGHT** (both B cards in positions 4–6): Swap the two B cards and move them to the left.  
    *Example:* Trajectory H02 Step 5: B24 (pos 4) and B89 (pos 5) swapped to pos 3 and 4.  

- **K2 (G):**  
  - **BOTH_LEFT** (both G cards in positions 1–3): Move the rightmost G to the end.  
    *Example:* Trajectory H02 Step 1: G50 (pos 2) moved to pos 6.  
  - **SPLIT** (one G in left, one in right): Move the right G to position 3.  
    *Example:* Trajectory H02 Step 4: G50 (pos 6) moved to pos 3.  
  - **BOTH_RIGHT** (untested).  

- **K3 (R):**  
  - **SPLIT** (one R in left, one in right): Move the right R to position 4 and the last card to the end.  
    *Example:* Trajectory H02 Step 6: R26 (pos 5) moved to pos 4; B89 (pos 6) moved to pos 6.  
  - **BOTH_LEFT/RIGHT** (untested).  

**Supported by:**  
- Trajectory H02 Steps 1–6.  
- Terminal reward of 1 confirms goal reached.  

**Unresolved Cases:**  
- **K2 (G):** Effects for **BOTH_RIGHT** are untested.  
- **K3 (R):** Effects for **BOTH_LEFT** and **BOTH_RIGHT** are untested.  
- **K1 (B):** SPLIT behavior may require further validation (e.g., whether moving the left B to front is consistent across cases).  

**Note:** A single trajectory cannot confirm universal rules, but these patterns align with the observed transitions.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q02

**Key Rules Observed:**

1. **K3 (R - Red):**  
   - **Condition:** Both red cards are in the left half (positions 1–3).  
   - **Action:** Rotate the first three elements **left by two positions** (e.g., `[A, B, C]` → `[C, A, B]`).  
   - **Evidence:** Steps 1–2 of trajectory H03.  
   - **Unresolved:** Effects when red cards are split or both in the right half are untested.

2. **K1 (B - Blue):**  
   - **Condition:** Both blue cards are in the right half (positions 4–6).  
   - **Action:** Move the blue cards to **positions 3 and 5** (e.g., `[..., B1, ..., B2]` → `[..., B1, ..., B2, ...]` → `[..., B1, ..., B2]` shifted to positions 3 and 5).  
   - **Evidence:** Step 3 of H03.  
   - **Unresolved:** Effects when blue cards are split (one left, one right) are partially observed (step 4 of H03 moves the left blue card to position 4, but the rule is not fully confirmed).

3. **K2 (G - Green):**  
   - **Condition:** Both green cards are in the left half (positions 1–3).  
   - **Action:** Move the second green card to the **end of the queue** (position 6).  
   - **Evidence:** Final step of H03.  
   - **Unresolved:** Effects when green cards are split or both in the right half are untested.

**Applicability:**  
- Apply the above rules based on the positions of the inspected color’s cards before each key press.  
- **Unresolved Cases:** No evidence for K1 when blue cards are both left, K2 when green cards are split, or K3 when red cards are split or both right.  

**Trajectory Evidence:**  
- H03 confirms rules for K3 (left red), K1 (right blue), and K2 (left green).  
- The terminal reward of 1 in H03 validates the effectiveness of these rules in this context.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K2 (Green)**: When both green cards are in the **right half** (positions 4–6), pressing K2 **moves the second green card (position 5)** to the **front** (position 1) and the first green card (position 4) to **position 5**.  
  *(Observed in H04 step 1: [G65, G44] → [G44, G65] after K2.)*

- **K3 (Red)**: When red cards are **split** (one in left half, one in right half), pressing K3 **moves the red card in the left half to the front** (position 1) and **swaps the green card in position 1 with the red card in the right half**.  
  *(Observed in H04 steps 2 and 5: [R20, R53] → [R53, R20] after K3, with G65/G44 swapped.)*

- **K1 (Blue)**: When blue cards are **split** (one in left half, one in right half), pressing K1 **moves the blue card in the left half to position 3** and **swaps the card in position 3 with the blue card in the right half**.  
  *(Observed in H04 steps 3 and 4: [B60, B58] → [B60, B58] after K1, with R20/B58 swapped.)*

**Applicability:**
- These rules apply when the inspected color’s cards are in **BOTH_RIGHT** or **SPLIT** states. **BOTH_LEFT** cases are untested in this trajectory.

**Unresolved Cases:**
- **K2 (Green)**: Effects when green cards are **SPLIT** or **BOTH_LEFT** are untested.  
- **K1 (Blue)**: Effects when blue cards are **BOTH_RIGHT** are untested.  
- **K3 (Red)**: Effects when red cards are **BOTH_LEFT** or **BOTH_RIGHT** are untested.  

**Evidence from H04:**  
- K2’s action on green cards in **BOTH_RIGHT** (H04 step 1).  
- K3’s action on split red cards (H04 steps 2, 5).  
- K1’s action on split blue cards (H04 steps 3, 4).  

**Note:** This skill is provisional and based on limited observations. Further testing is needed to confirm consistency across all states.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q02

**Key Actions and Observed Effects:**

- **K1 (B):**  
  - **SPLIT (cards in both halves):**  
    Move the **first card of the second half** to the **front of the first half**, then shift the first two cards of the first half to positions 2 and 3.  
    *Example (H05, Step 1):*  
    Before: `[R66, R29, B82 | G93, G35, B42]`  
    After: `[G93, R66, R29 | B82, G35, B42]`  

- **K2 (G):**  
  - **SPLIT (cards in both halves):**  
    Swap **positions 3 and 6**.  
    *Example (H05, Step 3):*  
    Before: `[R29, G93, R66 | B82, G35, B42]`  
    After: `[R29, G93, B42 | B82, G35, R66]`  

- **K3 (R):**  
  - **BOTH_LEFT (both cards in first half):**  
    Rotate the **first three cards left by two steps** (third → first, first → second, second → third).  
    *Example (H05, Step 2):*  
    Before: `[G93, R66, R29 | ...]`  
    After: `[R29, G93, R66 | ...]`  
  - **SPLIT (cards in both halves):**  
    Rotate the **second half (positions 4–6) left by one step**.  
    *Example (H05, Step 5):*  
    Before: `[... | B42, G35, R66]`  
    After: `[... | G35, R66, B42]`  

**Unresolved Cases:**  
- **BOTH_LEFT** and **BOTH_RIGHT** for K1 and K2 are untested.  
- No observations for K3's **BOTH_RIGHT** case.  

**Applicability:**  
These rules apply to the observed cases in trajectory H05. Other scenarios (e.g., different splits or both cards in one half) remain unverified.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q02

**Observed Rules:**
- **K1 (B):**
  - **SPLIT (B cards in positions 1-3 and 4-6):** Swaps the left half with the right half, but only partially. In trajectory H06, pressing K1 when B cards were split (positions 3 and 5) resulted in the first three elements `[G7, R83, B12]` becoming `[G37, G7, R83]` (original right half's first element `G37` moved to position 1, and left half's first two elements shifted).
  - **BOTH_RIGHT (B cards in positions 4-6):** Moves the B cards to the left half. In H06, pressing K1 when B cards were in positions 4 and 5 caused them to move to positions 3 and 4.
- **K2 (G):**
  - **BOTH_LEFT (G cards in positions 1-3):** Moves the G cards to the right half. In H06, pressing K2 when G cards were in positions 1 and 2 caused them to shift to positions 6 and 4, respectively.
- **K3 (R):**
  - **BOTH_RIGHT (R cards in positions 4-6):** Swaps the first element of the left half with the first element of the right half. In H06, pressing K3 when R cards were in positions 4 and 5 caused `R16` (position 4) to move to position 1.
  - **BOTH_LEFT (R cards in positions 1-3):** Swaps the first and third elements of the left half. In H06, pressing K3 when R cards were in positions 1 and 2 caused `R16` (position 1) to move to position 2 and `B21` (position 3) to move to position 1.

**Unresolved Cases:**
- The exact rearrangement rules for **K1 (B)** when both cards are in the **BOTH_LEFT** case are untested in this trajectory.
- The full effect of **K2 (G)** when cards are **SPLIT** is untested.
- **K3 (R)** when cards are **SPLIT** is untested.

**Applicability:**
- These rules apply to the observed cases in trajectory H06. Other scenarios (e.g., SPLIT for K2 or K3) require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q02

**Observed Rules for Key Actions:**

- **K1 (B):**
  - **SPLIT**: When both B cards are split (one in left half, one in right), move the right card to position 1 and the left card to position 2. *(Observed in step 1 of H07: B56 (pos 4) → 1, B72 (pos 1) → 2)*
  - **BOTH_LEFT**: When both B cards are in the left half, move the left card (position 2) to position 5. *(Observed in step 3 of H07: B56 (pos 2) → 5)*

- **K2 (G):**
  - **BOTH_RIGHT**: When both G cards are in the right half, swap them so the right card moves to position 1 and the left card moves to position 5. *(Observed in step 2 of H07: G71 (pos 5) → 1, G89 (pos 4) → 5)*
  - **BOTH_LEFT**: When both G cards are in the left half, move the right card (position 2) to position 6. *(Observed in step 4 of H07: G89 (pos 2) → 6)*
  - **SPLIT**: When both G cards are split (one in left, one in right), move the right card (position 6) to position 3. *(Observed in step 5 of H07: G89 (pos 6) → 3)*

**Applicability & Unresolved Cases:**
- These rules are derived from the single successful trajectory (H07). They may not generalize to all cases, as only one example is provided.
- **Untested possibilities** include:
  - K1 on **BOTH_RIGHT** or **SPLIT** (other than step 1).
  - K2 on **BOTH_LEFT** (other than step 4).
  - K3 (R) is not tested in this trajectory.
- **Confirmed cases** are those explicitly observed in H07. No contradictions are noted in this instance.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q02

**Observed Rules:**
1. **K1 (B)**:
   - **Split Case (B cards in different halves)**: Swaps **positions 1 ↔ 4** and **positions 2 ↔ 3**.
     - *Example*: Trajectory H08, step 3: B cards at positions 3 and 4 → after K1, positions 1 and 4 swapped, positions 2 and 3 swapped.
     - *Example*: Trajectory H08, step 4: B cards at positions 1 and 4 → same swaps applied.

2. **K2 (G)**:
   - **Split Case (G cards in different halves)**: Swaps **positions 3 ↔ 6**.
     - *Example*: Trajectory H08, step 1: G cards at positions 2 and 4 → after K2, positions 3 and 6 swapped (R40 ↔ B51).

3. **K3 (R)**:
   - **BOTH_RIGHT Case (R cards in positions 4–6)**: Swaps **positions 1 ↔ 4**.
     - *Example*: Trajectory H08, step 2: R cards at positions 5 and 6 → after K3, positions 1 and 4 swapped (B70 ↔ G11).

**Unresolved Cases:**
- **K1 (B)**: No data for **BOTH_LEFT** (both B cards in positions 1–3) or **BOTH_RIGHT** (both B cards in positions 4–6).
- **K2 (G)**: No data for **BOTH_LEFT** or **BOTH_RIGHT**.
- **K3 (R)**: No data for **Split** or **BOTH_LEFT**.

**Actionability:**
- Use the confirmed rules for their specific cases. Avoid assuming behavior for untested scenarios (e.g., K1 with B cards in the same half).
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q02

**Supported Rules:**

1. **K2 (G) - SPLIT:**  
   When both G cards are in different halves (one in positions 1–3, one in 4–6), the left G card is moved to the **end** (position 6).  
   - *Evidence:* Trajectory H09 Step 1: G65 (pos3) → pos6 after K2 press. G44 (pos5) remains in pos5.

2. **K1 (B) - SPLIT:**  
   When both B cards are in different halves, the right B card is moved to the **front** (position 1), and the left B card is moved to **position 3**.  
   - *Evidence:* Trajectory H09 Step 2: B58 (pos4) → pos1, B60 (pos2) → pos3 after K1 press.

3. **K3 (R) - SPLIT:**  
   When both R cards are in different halves, the right R card is moved to the **end** (position 6).  
   - *Evidence:* Trajectory H09 Step 3: R53 (pos4) → pos6 after K3 press.

**Unresolved Cases:**

- **K1 (B) - BOTH_LEFT:**  
  When both B cards are in positions 1–3, the observed effect (H09 Step 4) involved moving a G card (G65) from pos5 to pos2. This does not align with the B-inspection rule and may reflect an unrelated action or insufficient data.  
  - *Observation:* Trajectory H09 Step 4: Pressing K1 with B cards in pos1 and pos3 caused G65 (pos5) to move to pos2.  
  - *Status:* Untested possibility; no rule can be confirmed or ruled out based on this single step.

**Conclusion:**  
Apply the established rules for K2/SPLIT, K1/SPLIT, and K3/SPLIT. Avoid assuming a rule for K1/BOTH_LEFT without further evidence. The trajectory does not confirm or refute other possibilities for K1/BOTH_LEFT.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q02

**Supported Rules:**

1. **K3 (R) - BOTH_RIGHT:**  
   When both R cards are in positions 4–6 (right half), pressing **K3** swaps the first R (position 4) with the first card in the left half (position 1).  
   - **Evidence:** Trajectory H10, step 1: R cards at positions 4 and 6 → swapped R98 (position 4) with B13 (position 1).

2. **K1 (B) - SPLIT:**  
   When B cards are split (one in left half, one in right half), pressing **K1** swaps the first card in the left half (position 1) with the first card in the right half (position 4).  
   - **Evidence:** Trajectory H10, step 2: B cards at positions 3 and 4 (split) → swapped R98 (position 1) with B13 (position 4).  
   - **Unresolved Case:** Step 3 shows inconsistent results (B cards at positions 1 and 4, but swapping positions 1 and 4 did not fully align with observed outcomes).

**Unresolved Cases:**  
- The exact rule for **K1 (B)** when B cards are in positions 1 and 4 (split) remains ambiguous. Step 3’s outcome suggests a more complex rearrangement than a simple swap between positions 1 and 4.  
- No evidence for **K2 (G)** behavior in this trajectory.

**Applicability:**  
- Use the above rules for **K1** and **K3** when their respective color pairs are in the specified configurations.  
- Avoid assuming **K2** has any effect without further evidence.  

**Cited Trajectory:** H10 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q02

**Observed Rules:**
- **K1 (Blue):** When both Blue cards are in the right half (positions 4–6), pressing K1 swaps the Blue cards with the cards in positions 3 and 5.  
  - *Evidence:* In trajectory H11, initial step: Blue cards at positions 4 (B38) and 6 (B10) → after K1, Blue cards at positions 3 (B38) and 5 (B10).  

- **K3 (Red):** When both Red cards are in the left half (positions 1–3), pressing K3 rotates the first three positions left by one.  
  - *Evidence:* In trajectory H11, step 2: Red cards at positions 1 (R17) and 2 (R88) → after K3, positions 2 (R17) and 3 (R88), with B38 moved to position 1. Step 3: Red cards at positions 2 (R17) and 3 (R88) → after K3, positions 1 (R88), 2 (B38), and 3 (R17).  

- **K2 (Green):** When both Green cards are in the right half (positions 4–6), pressing K2 swaps the cards in positions 1 and 5.  
  - *Evidence:* In trajectory H11, step 4: Green cards at positions 4 (G76) and 6 (G26) → after K2, position 1 (B10) swaps with position 5 (B10), and position 5 becomes G76.  

**Applicability:**  
- These rules apply to the observed cases where the color cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- The trajectory does not test cases where the color cards are split (SPLIT), so their effects remain unresolved.  

**Unresolved Cases:**  
- Effects of K1, K2, or K3 when the inspected color cards are in split positions (one in left half, one in right half).  
- Whether the rules generalize beyond the specific configurations in H11.  

**Cited Trajectory:**  
- H11: Observed transitions confirm the above rules for K1, K2, and K3 in the tested scenarios.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q02

**Key Behavior Rules:**
1. **K1 (B - Blue):**
   - **BOTH_LEFT**: When both blue cards are in positions 1-3, pressing K1 swaps the card at position 2 (left half) with the card at position 5 (right half).  
     *Observed in step 5 (trajectory H12): B63 and B17 in positions 1-3 → G56 (pos 2) swapped with R15 (pos 5).*
   - **SPLIT**: When blue cards are split (one in positions 1-3, one in 4-6), pressing K1 swaps the card at position 1 (left half) with the card at position 4 (right half).  
     *Observed in step 2 (trajectory H12): B17 in pos 3 (left) and B63 in pos 5 (right) → G56 (pos 1) and G97 (pos 4) swapped.*

2. **K2 (G - Green):**
   - **SPLIT**: When green cards are split (e.g., positions 1 and 4), pressing K2 swaps the card at position 3 (left half) with the card at position 6 (right half).  
     *Observed in step 1 (trajectory H12): G56 (pos 1) and G97 (pos 4) → R15 (pos 3) and B17 (pos 6) swapped.*
   - **BOTH_RIGHT**: When both green cards are in positions 4-6, pressing K2 swaps the card at position 1 (left half) with the card at position 4 (right half).  
     *Observed in step 6 (trajectory H12): G97 (pos 4) and G56 (pos 5) → B63 (pos 1) and G97 (pos 4) swapped.*

3. **K3 (R - Red):**
   - **SPLIT**: When red cards are split (e.g., positions 3 and 6), pressing K3 swaps the card at position 4 (right half) with the card at position 5 (right half).  
     *Observed in step 7 (trajectory H12): R15 (pos 3) and R37 (pos 6) → B17 (pos 4) and R37 (pos 5) swapped.*

**Unresolved Cases:**
- **K1 (B - Blue)**: No observations for **BOTH_RIGHT** (both blue cards in positions 4-6).
- **K2 (G - Green)**: No observations for **BOTH_LEFT** (both green cards in positions 1-3).
- **K3 (R - Red)**: No observations for **BOTH_LEFT** or **BOTH_RIGHT** (both red cards in positions 1-3 or 4-6).

**Applicability:**
- Use the above rules for the observed cases. For untested scenarios (e.g., K1 with BOTH_RIGHT), avoid assumptions and test empirically.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q02

**Observed Rules:**

- **K2 (G):**  
  - **BOTH_LEFT (G cards in positions 1–3):** Rotates positions 2–6 left by one.  
    *Example:* Trajectory H13, step 3: `[R84, G64, G98, B96, R30, B65]` → `[R84, G98, B96, R30, B65, G64]`.  
  - **SPLIT (G cards in left and right halves):** Swaps positions 3 and 6.  
    *Example:* Trajectory H13, step 2: `[R84, G64, B65, G98, B96, R30]` → `[R84, G64, B65, B96, R30, G98]`.  

- **K3 (R):**  
  - **SPLIT (R cards in left and right halves):** Rotates the right half (positions 4–6) left by one.  
    *Examples:* Trajectory H13, steps 1–2: `[R84, G64, B65, R30, G98, B96]` → `[R84, G64, B65, G98, B96, R30]` → `[R84, G64, B65, B96, R30, G98]`.  
  - **Unconfirmed Case:** In step 6, pressing K3 with R cards split ([R84, G98, G64, B65, B96, R30]) leaves the queue unchanged, contradicting the rotation rule. This may reflect an untested edge case or a transient state.  

**Unresolved Cases:**  
- **K1 (B):** No observed actions in this trajectory.  
- **K3 (R):** The final step (step 6) violates the rotation rule, suggesting potential exceptions or missing conditions.  

**Application Guidelines:**  
Use K2 to manipulate G cards based on their split/BOTH_LEFT status. Use K3 to rotate the right half when R cards are split, but verify in new scenarios due to step 6’s inconsistency.  

**Cited Trajectory:** H13 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K3 (R):** When both red cards are in the left half (positions 1–3), pressing K3 swaps their positions.  
  *Evidence:* Step 5 of H14: Initial positions R79 (1) and R63 (3) → swapped to R63 (1) and R79 (2) after K3 press.

**Untested Possibilities:**
- **K1 (B):** When both blue cards are in the right half (positions 4–6), pressing K1 may move one to the left half and reposition the other.  
  *Observation:* Step 3 of H14: B52 (position 4) and B99 (position 5) → B52 moved to position 3 (left half), B99 to position 4.  
  *Unresolved:* No prior confirmation of this behavior; could be a one-time effect or part of a broader rule.

- **K2 (G):** When both green cards are in the right half (positions 4–6), pressing K2 may move one to the front (position 1) while shifting other cards.  
  *Observation:* Step 1 of H14: G58 (position 5) and G43 (position 6) → G58 moved to position 1.  
  *Unresolved:* No evidence for split or left-half cases; behavior might vary.

**Unruled Cases:**
- **K1 (B):** Effects when both blue cards are in the left half (BOTH_LEFT) or split (one in left, one in right).  
- **K2 (G):** Effects when both green cards are in the left half (BOTH_LEFT) or split.  
- **K3 (R):** Effects when both red cards are split or in the right half (BOTH_RIGHT).

**Caveat:** The trajectory does not confirm universal rules (e.g., "always swap" or "never move"). These observations are provisional and require further testing.  

**Trajectory Reference:** H14 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When both **B** cards are in the **left half** (positions 1–3), pressing **K1** swaps **positions 2 and 5**.  
  - Observed in steps 3 and 6 of trajectory H15.  
- **K2 (G)**: When both **G** cards are **split** (one in left half, one in right half), pressing **K2** swaps **positions 3 and 6**.  
  - Observed in step 2 of trajectory H15.  
- **K3 (R)**: When both **R** cards are **split**, pressing **K3** swaps **positions 4 and 5**.  
  - Observed in steps 1, 4, and 5 of trajectory H15.  

**Applicability:**  
These rules apply to the specific configurations observed in trajectory H15. The effects are consistent with the described conditions for each key.  

**Unresolved Cases:**  
- **K1 (B)**: Effects for **BOTH_RIGHT** or **SPLIT** configurations for **B** cards are untested.  
- **K2 (G)**: Effects for **BOTH_LEFT** or **BOTH_RIGHT** configurations for **G** cards are untested.  
- **K3 (R)**: Effects for **BOTH_LEFT** or **BOTH_RIGHT** configurations for **R** cards are untested.  

**Evidence:**  
- Trajectory H15 confirms the rules for the tested scenarios.  
- No contradictions found in the observed transitions.  

**Note:** This skill is derived from a single trajectory and does not claim universality for untested cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B inspection):** When both B cards are in **SPLIT** positions (one in positions 1–3, one in 4–6), pressing K1 **swaps the left B to the front** and the right B to the second position.  
  *Evidence:* Step 3 (trajectory H16) moves B51 (position 4) to front and B70 (position 1) to position 2.

- **K3 (R inspection):** When both R cards are in **SPLIT** positions, pressing K3 **moves the right R to the end** (position 6).  
  *Evidence:* Step 2 (trajectory H16) moves R38 (position 4) to position 6.

- **K2 (G inspection):** When both G cards are in **BOTH_LEFT** positions (positions 1–3), pressing K2 **moves the right G to the end** (position 6).  
  *Evidence:* Step 1 (trajectory H16) moves G20 (position 3) to position 6.

**Applicability:**  
These rules apply to the observed configurations in trajectory H16. They are **not generalized** to untested cases (e.g., K1 with BOTH_LEFT or BOTH_RIGHT, K3 with BOTH_LEFT/BOTH_RIGHT, K2 with SPLIT).

**Unresolved Cases:**  
- Effects of K1 when B cards are BOTH_LEFT or BOTH_RIGHT.  
- Effects of K3 when R cards are BOTH_LEFT or BOTH_RIGHT.  
- Effects of K2 when G cards are SPLIT.  

**Caveat:** A single example does not confirm these rules as universal; further testing is required.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q02

**Key Rules Observed:**
- **K1 (B):** When both blue cards are *SPLIT* (one in positions 1–3, one in 4–6), pressing K1 swaps the right blue card to position 1 and the previous first card to position 2.  
  - Example: Trajectory H17 steps 1 and 3.  

- **K3 (R):** When both red cards are *SPLIT* (one in positions 1–3, one in 4–6), pressing K3 swaps the left red card to position 1 and the previous first card to position 4.  
  - Example: Trajectory H17 steps 2 and 4.  

- **K2 (G):**  
  - If both green cards are *SPLIT* (e.g., positions 4 and 6), pressing K2 swaps the left green card to position 1 and the card in position 5 to position 2.  
  - If both green cards are *BOTH_RIGHT* (positions 5 and 6), pressing K2 swaps the left green card (position 5) to position 1, leaving the right green card (position 6) unchanged.  
  - Example: Trajectory H17 steps 5 and 7.  

**Unresolved Cases:**  
- No observations test K1 or K3 when their target colors are *BOTH_LEFT* or *BOTH_RIGHT*.  
- No observations test K2 when green cards are *BOTH_LEFT*.  

**Applicability:**  
These rules apply to the observed cases in trajectory H17. Other scenarios (e.g., K2 with *BOTH_LEFT* green cards) remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B):** When both blue cards are in the **right half** (positions 4-6), pressing K1 moves them to the **left half** (positions 1-3).  
  - *Evidence:* In trajectory H18, step 1: blues at positions 4 and 6 → after K1, blues at positions 3 and 5 (split), which is a partial move toward the left. Subsequent steps (e.g., step 7) eventually moved blues to the front.  
- **K3 (R):** When both red cards are in the **left half** (positions 1-3), pressing K3 moves them to the **right half** (positions 4-6).  
  - *Evidence:* In trajectory H18, steps 2-3: reds at positions 1-2 → after K3, they shifted to positions 2-3 (step 2), then to positions 1-3 (step 3). Final step (step 7) moved reds to the right half (positions 5-6) after K3.  
- **K2 (G):** When both green cards are in the **right half** (positions 4-6), pressing K2 moves them to the **left half** (positions 1-3).  
  - *Evidence:* In trajectory H18, steps 4-6: greens at positions 4-6 → after K2, greens moved to positions 1-3 (step 6).  

**Applicability:**  
- These rules apply when the two cards of the key’s color are in the **same half** (BOTH_LEFT or BOTH_RIGHT). The exact positions within the half may vary, but the goal is to move them to the opposite half.  

**Unresolved Cases:**  
- **Split positions (one card in each half):** The effect of pressing the key is **untested** in this trajectory. No evidence rules out that pressing the key could have no effect, swap positions, or move cards within the same half.  

**Trajectory ID:** H18  
**Observations:**  
- K1 (B) and K3 (R) actions progressively moved their respective colors to the goal positions.  
- K2 (G) actions shifted greens from the right to the left half.  

**Note:** This skill is derived from the successful trajectory and assumes that the rules for same-half cases are consistent. Split cases remain unverified.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q02

**Observed Rules:**  
- **K1 (B) - BOTH_LEFT:** Swaps positions 2 ↔ 5 (tested in H19 step 3).  
- **K2 (G) - SPLIT:** Swaps positions 3 ↔ 6 (tested in H19 step 2).  
- **K3 (R) - BOTH_RIGHT:** Swaps positions 1 ↔ 4 (tested in H19 step 1).  
- **K3 (R) - BOTH_LEFT:** Rotates positions 1→2→3→1 (tested in H19 step 4).  

**Unresolved Cases:**  
- **K1 (B) - SPLIT** and **K2 (G) - BOTH_LEFT/RIGH**T: No evidence from this trajectory.  
- **K3 (R) - SPLIT:** Not observed (cards of R are never split in this trajectory).  

**Applicability:**  
The rules apply strictly to the observed cases. Other configurations (e.g., K3 with split R cards) remain untested and cannot be ruled out.  

**Trajectory Evidence:**  
- H19 step 1: K3 (BOTH_RIGHT) swaps 1↔4.  
- H19 step 2: K2 (SPLIT) swaps 3↔6.  
- H19 step 3: K1 (BOTH_LEFT) swaps 2↔5.  
- H19 step 4: K3 (BOTH_LEFT) rotates 1→2→3→1.  

**Note:** A single example does not establish universal rules; alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q02

**Key Rules Observed:**

1. **K2 (G) - Both Left (Positions 1–3):**  
   - *Effect:* Moves both green cards to the front in their original order.  
   - *Example:* Trajectory H20, Step 1: `[G81, B33, G72, ...]` → `[G81, G72, ...]` after pressing K2.  
   - *Unresolved:* No effect when green cards are split (e.g., Step 6: `[G72, ..., G81]` → unchanged after K2 press).

2. **K1 (B) - Both Right (Positions 4–6):**  
   - *Effect:* Moves both blue cards left by one position, with the card previously in position 3 (or 6) shifting to the end.  
   - *Examples:*  
     - Step 2: `[..., R74, R32, B80, B33]` → `[..., R32, B80, B33, R74]` after K1.  
     - Step 3: `[..., B80, B33, R74]` → `[..., B80, B33, R74]` (but R32 moved to end).  
   - *Unresolved:* Behavior when blue cards are split (e.g., Step 5: `[B33, ..., B80]` → ambiguous outcome).

3. **K3 (R) - Both Right (Positions 4–6):**  
   - *Unresolved:* No consistent pattern observed. Step 4 shows a dramatic rearrangement, but causality is unclear (e.g., `[..., R74, R32]` → `[B33, G72, ..., R74, R32]` after K3 press).  

**Applicability:**  
- Use K2 to prioritize green cards when both are in the left half.  
- Use K1 to shift blue cards left when both are in the right half.  
- Avoid K3 for now due to insufficient evidence.  

**Unresolved Cases:**  
- Split configurations for all keys (e.g., K1 with split blue cards in Step 5).  
- K3’s behavior when both red cards are in the right half.  

**Trajectory Evidence:**  
- H20 Steps 1–3 (K2, K1) confirm the observed rules.  
- H20 Step 6 (K2) and Step 4 (K3) highlight untested scenarios.
</trajectory_skill>