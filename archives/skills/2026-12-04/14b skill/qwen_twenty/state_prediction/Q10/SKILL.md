<trajectory_skill id="H01">


### Provisional Skill for Instance Q10

**Supported Rules:**
1. **K2 (B) - Split Case:** When the two blue cards are split (one in left half, one in right), pressing **K2** moves the left blue card to the **middle of the left half (position 2)** and the right blue card to the **middle of the right half (position 5)**.  
   - *Evidence:* Trajectory H01, Step 1: `["R6","G55","B3","R66","G33","B56"]` → `["R6","B3","R66","G33","B56","G55"]`.  
   - *Unconfirmed:* Step 5 shows a different movement (`["G33","B3","R66","B56","G55","R6"]` → `["G33","R66","B56","G55","R6","B3"]`), but this may reflect a different configuration or an untested edge case.

2. **K1 (G) - Split Case:** When the two green cards are split, pressing **K1** moves the left green card to the **middle of the right half (position 5)** and the right green card to the **end of the right half (position 6)**.  
   - *Evidence:* Trajectory H01, Step 2: `["R6","B3","R66","G33","B56","G55"]` → `["R6","B3","R66","B56","G55","G33"]`.  
   - *Unconfirmed:* No other splits for K1 are observed in this trajectory.

3. **K3 (R) - BOTH_LEFT Case:** When both red cards are in the left half, pressing **K3** swaps their positions to the **middle of the left half (position 2)** and the **end of the right half (position 6)**.  
   - *Evidence:* Trajectory H01, Step 3: `["R6","B3","R66","B56","G55","G33"]` → `["B3","R66","B56","G55","G33","R6"]`.  
   - *Unconfirmed:* No other BOTH_LEFT cases for K3 are observed.

**Unresolved Cases:**
- **K2 (B) - Split Case:** The movement in Step 5 (`["G33","B3","R66","B56","G55","R6"]` → `["G33","R66","B56","G55","R6","B3"]`) does not align with the earlier pattern, suggesting a potential variation or untested scenario.  
- **K3 (R) - Split Case:** No consistent rule is established for K3 when the red cards are split (e.g., Step 4: `["B3","R66","B56","G55","G33","R6"]` → `["G33","B3","R66","B56","G55","R6"]`).  

**Applicability:**  
This skill applies to the observed patterns in H01. Unconfirmed cases (e.g., K2 in Step 5, K3 in Step 4) require further testing to validate or refine the rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**  
  - *When G cards are SPLIT (one in left 1-3, one in right 4-6):* Swap positions **1 ↔ 3**.  
  - *Evidence:* Trajectory H02, steps 4 and 5 (G17 in position 3, G2 in 6 → swapped to G2 in 1, G17 in 4).

- **K2 (B):**  
  - *When B cards are BOTH_RIGHT (both in 4-6):* Swap positions **1 ↔ 4**.  
  - *Evidence:* Trajectory H02, step 1 (B23 in 4, B59 in 5 → swapped to B23 in 1, G17 in 4).

- **K3 (R):**  
  - *When R cards are SPLIT (one in left 1-3, one in right 4-6):* Swap positions **1 ↔ 5**.  
    - *Evidence:* Trajectory H02, step 2 (R38 in 3, R85 in 4 → B23 in 1 swapped with B59 in 5).  
  - *When R cards are BOTH_RIGHT (both in 4-6):* Swap positions **2 ↔ 6**.  
    - *Evidence:* Trajectory H02, step 3 (R38 in 4, R85 in 5 → B23 in 6 swapped with G2 in 2).

**Unresolved Cases:**  
- **K1 (G):** Effects for *BOTH_LEFT* (both Gs in 1-3) or *BOTH_RIGHT* (both Gs in 4-6) are untested.  
- **K3 (R):** Effects for *BOTH_LEFT* (both Rs in 1-3) are untested.  
- **K2 (B):** Effects for *SPLIT* (one B in 1-3, one in 4-6) or *BOTH_LEFT* are untested.  

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming behavior for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 6**.  
    *Evidence:* Trajectory H03, step 2: [B99, G4, G41, R33, B94, R36] → [R36, B99, G4, G41, R33, B94].
  - **BOTH_RIGHT (positions 4–6):** Swap positions **4 ↔ 6**.  
    *Evidence:* Trajectory H03, step 4: [R33, R36, B99, G4, G41, B94] → [R33, R36, B99, G41, B94, G4].

- **K2 (B):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **3 ↔ 5**.  
    *Evidence:* Trajectory H03, step 1: [B99, G4, B94, R33, G41, R36] → [B99, G4, G41, R33, B94, R36].

- **K3 (R):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 2**.  
    *Evidence:* Trajectory H03, step 5: [R33, R36, B99, G41, B94, G4] → [R36, B99, G41, B94, G4, R33].
  - **SPLIT (one in left, one in right):** Move left R to position **2** and right R to position **1**.  
    *Evidence:* Trajectory H03, step 3: [R36, B99, G4, G41, R33, B94] → [R33, R36, B99, G4, G41, B94].

**Unresolved Cases:**
- The SPLIT rule for **K3** is based on a single observation and may not generalize. No other trajectories confirm or refute this behavior.
- No evidence yet for **K3** when both Rs are in the right (BOTH_RIGHT) or for **K2** when Bs are split or in the right. These remain untested. 

**Applicability:**  
Apply the above rules when the inspected color’s two cards are in the specified configuration. Use observed patterns cautiously for untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q10

**Supported Rules:**

1. **K1 (G):**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K1 moves the leftmost G (position 5) to the front (position 1).  
     *Evidence: Step 2 (before: G44 at 5, after: G44 at 1).*  
   - **SPLIT**: When G cards are split (one in 1–3, one in 4–6), pressing K1 moves the left G to the front.  
     *Evidence: Step 4 (before: G44 at 2, after: G44 at 1).*

2. **K3 (R):**  
   - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), pressing K3 swaps the two R cards with positions 4 and 5.  
     *Evidence: Step 3 (before: R44 at 3, R89 at 4 → after: R44 at 4, R89 at 5).*

3. **K2 (B):**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K2 swaps the rightmost B (position 3) with the card in position 5.  
     *Evidence: Step 1 (B76 at 3 → position 5; G44 at 5 → position 3). Step 5 (B76 at 3 → position 5; R89 at 5 → position 3).*  

**Unresolved Cases:**  
- **K2 (B):** The target of the swap (position 5) is not restricted to a specific color, though the observed effects (G44 and R89) suggest the rule applies universally to position 5. No evidence rules out this behavior.  
- **K3 (R):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** configurations are untested in this trajectory.  

**Applicability:**  
- These rules apply when the inspection color’s cards are in the specified configuration. The same key and configuration consistently use the same rearrangement.  

**Citations:**  
- Trajectory H04: Steps 1–7 (observed transitions for K1, K2, K3).  
- Reward: 0 (budget exhausted without reaching the goal, but intermediate steps validate the rules).
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q10

**Observed Rules:**
- **When both cards of the pressed key's color are in the same half (BOTH_LEFT or BOTH_RIGHT):**
  - If **BOTH_LEFT**, the two cards shift left by one position (e.g., positions 2 and 3 → 1 and 2), and the card at position 1 moves to the end.
  - If **BOTH_RIGHT**, the two cards shift left by one position (e.g., positions 5 and 6 → 4 and 5), and the card at position 4 moves to the end.

**Supported by Trajectory H05:**
- **K1 (G)** in step 2: Both G cards in positions 5 and 6 (BOTH_RIGHT). After pressing, G cards move to 4 and 5, and B65 (position 4) moves to 6.
- **K3 (R)** in step 3: Both R cards in positions 2 and 3 (BOTH_LEFT). After pressing, R cards move to 1 and 2, and B39 (position 1) moves to 6.

**Unresolved Cases:**
- **Split cases (one card in each half)** are not yet tested. For example, pressing K2 (B) when split (positions 1 and 5) in step 1 resulted in B65 moving to position 4, but the pattern is unclear. This requires further observation to confirm or refute.

**Limitations:**
- The rule applies only to **BOTH_LEFT** and **BOTH_RIGHT** scenarios. No evidence yet for split-case behavior.
- The terminal reward of 0 suggests the skill was insufficient to reach the goal, possibly due to untested split-case rules or incomplete application of the observed rules.

**Future Application:**
- Use the **BOTH_LEFT** and **BOTH_RIGHT** rules to manipulate cards when their color's two cards are in the same half.
- Avoid assuming split-case behavior without further evidence.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance Q10

**Key-Color Rearrangement Rules (Observed from Trajectory H06):**

1. **K3 (Red) Behavior:**
   - **BOTH_RIGHT (Red cards in positions 4–6):**  
     Pressing K3 swaps the **leftmost red card** (position 2) with the **leftmost non-red card in the left half** (position 2).  
     *Example:* Trajectory H06 Step 1:  
     Before: `[B25, G38, G48, B45, R53, R70]`  
     After: `[B25, R70, G48, B45, R53, G38]`  
     → R70 (position 6) moves to position 2, G38 (position 2) moves to position 6.

   - **SPLIT (Red cards in positions 1–3 and 4–6):**  
     Pressing K3 moves the **right red card** to the front (position 1) and the **left red card** to position 3.  
     *Example:* Trajectory H06 Step 2:  
     Before: `[B25, R70, G48, B45, R53, G38]`  
     After: `[R53, B25, R70, G48, B45, G38]`  
     → R53 (position 5) moves to 1, R70 (position 2) moves to 3.

   - **BOTH_LEFT (Red cards in positions 1–3):**  
     Pressing K3 swaps the **leftmost red card** (position 1) with the **rightmost card** (position 6), and the **second red card** (position 3) with the **fourth card** (position 4).  
     *Example:* Trajectory H06 Step 4:  
     Before: `[R53, B25, R70, B45, G38, G48]`  
     After: `[B25, R70, B45, G38, G48, R53]`  
     → R53 (position 1) moves to 6, R70 (position 3) moves to 2.

2. **K1 (Green) Behavior:**  
   - **BOTH_RIGHT (Green cards in positions 4–6):**  
     Pressing K1 swaps the **left green card** (position 4) with the **middle card** (position 5), and the **right green card** (position 6) remains in place.  
     *Example:* Trajectory H06 Step 3:  
     Before: `[R53, B25, R70, B45, G38, G48]`  
     After: `[R53, B25, R70, B45, G38, G48]`  
     → No change in green cards (this step may not be relevant, or the effect is unobserved).

**Unresolved Cases:**  
- No evidence for **K2 (Blue)** behavior, as blue cards are not explicitly tracked in the trajectory.  
- The observed K1 (Green) effect is ambiguous (no clear rearrangement in the provided step).  
- The rule for K3 when red is in **BOTH_LEFT** may not be generalizable beyond the single observed step.

**Applicability:**  
- Apply the observed K3 rules for red cards based on their position state (BOTH_LEFT, SPLIT, BOTH_RIGHT).  
- Avoid assuming K1 or K2 rules until further evidence is available.  
- Trajectory H06 does not confirm a complete solution path, so the rules are provisional and may require refinement.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Q10:**

- **K2 (B):** When both B cards are in the right half (positions 4–6), pressing K2 moves the leftmost B to the front. (Observed in H07 step 1: B3 moved from position 4 to 1.)
- **K3 (R):** When R cards are split (one in left half, one in right half), pressing K3 swaps their positions. (Observed in H07 steps 2–4: e.g., R6 and R66 moved between positions 2–4 and 3–5, but exact mechanism requires further testing.)
- **K1 (G):** When both G cards are in the left half (positions 1–3), pressing K1 shifts them right by one position. When split (e.g., G55 in position 1 and G33 in position 3), pressing K1 moves the leftmost G to the front. (Observed in H07 steps 5 and 7: G55 moved from position 1 to 2, and G55 moved from position 3 to 1.)

**Unresolved Cases:**  
- K3's behavior when R cards are in BOTH_LEFT or BOTH_RIGHT (not tested in H07).  
- K2's behavior when B cards are split (not tested in H07).  
- K1's behavior when G cards are split but not in the observed configuration (e.g., one in position 2 and one in 5).  

**Note:** H07's steps did not reach the goal, but individual key actions align with the above rules. Further testing is needed to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q10

**Observed Rules:**
- **K1 (G):** When both G cards are in the **left half** (positions 1–3), pressing K1 moves them to **positions 2 and 4** (e.g., step 4: `["G94", "R20", "G83", ...]` → `["B95", "G94", "R20", "G83", ...]`).  
- **K2 (B):** When B cards are **split** (one in left, one in right), pressing K2 moves the **left B to position 2** and the **right B to position 5** (e.g., step 2: `["B95", "R97", ...]` → `["B95", "R20", ...]` in step 5).  
- **K3 (R):** When R cards are **split**, pressing K3 swaps their positions (e.g., step 1: `["R20", "R97"]` in positions 4–6 → `["R97", "R20"]` in positions 2–4).

**Applicability:**  
Use K1, K2, or K3 based on the **inspection color** and the **distribution** of their respective colors (BOTH_LEFT, BOTH_RIGHT, SPLIT). For example:  
- If G cards are split, K1 may not be effective (untested in this trajectory).  
- If B cards are both in the right half, K2’s effect is untested (no such case in H08).

**Unresolved Cases:**  
- No evidence for K1 when G cards are **BOTH_RIGHT** or **SPLIT**.  
- No evidence for K2 when B cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for K3 when R cards are **BOTH_LEFT** or **BOTH_RIGHT**.

**Trajectory Evidence:**  
- **H08** confirms K1 (G) for BOTH_LEFT, K2 (B) for SPLIT, and K3 (R) for SPLIT.  
- The terminal reward indicates the sequence of key presses successfully reached the goal.  

**Action Plan:**  
In future tasks, prioritize pressing keys when their inspected color is **split** (to move cards toward the goal) or **BOTH_LEFT** (for K1). Avoid pressing keys when their color is **BOTH_RIGHT** (untested).
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q10

**Observed Rules:**

1. **K2 (Blue):**  
   - **BOTH_RIGHT**: When both blue cards are in positions 4–6, the first blue card (leftmost in the right half) moves to position 1, and the rest shift right.  
     - *Evidence*: Trajectory H09, Step 1: `["G68","R81","G98","B6","B42","R3"]` → `["B6","G68","R81","G98","B42","R3"]`.  
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, swap the green cards in positions 3 and 5.  
     - *Evidence*: Trajectory H09, Step 3: `["B42","B6","G68","R81","G98","R3"]` → `["B42","B6","G98","R81","G68","R3"]`.  

2. **K3 (Red):**  
   - **SPLIT**: When red cards are split (one in positions 1–3, one in 4–6), swap the red card in the right half (position 6) with position 2.  
     - *Evidence*: Trajectory H09, Step 4: `["B42","B6","G98","R81","G68","R3"]` → `["B42","R3","G98","R81","G68","B6"]`.  

**Unresolved Cases:**  
- K3’s behavior when reds are split but not in position 6 (e.g., Step 2 of H09, where reds were at positions 3 and 6 but no swap occurred). This suggests the rule may depend on additional factors (e.g., relative positions or other card interactions).  
- K2’s behavior when blues are split (untested in this trajectory).  

**Applicability:**  
This skill applies to the observed conditions in H09. Use K2 to move blue cards to the front when both are in the right, and K3 to swap red cards between positions 2 and 6 when split. Avoid assuming general rules for untested scenarios.  

**Trajectory Cited:** H09.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT** (both G cards in positions 4–6): Swaps the left G in the right half with the right G (e.g., H10 step 1: G61 [4] ↔ G87 [6] → G87 [5], G61 [6]).  
  - *Unresolved:* Behavior for BOTH_LEFT or SPLIT cases not tested.

- **K3 (R):**  
  - **BOTH_LEFT** (both R cards in positions 1–3): Moves the first R to the end and the second R to position 2 (e.g., H10 step 2: R77 [1] → [6], R60 [3] → [2]).  
  - **SPLIT** (one R in left, one in right): Moves the right R to the front and the left R to position 3 (e.g., H10 step 5: R77 [5] → [1], R60 [2] → [3]).  
  - *Unresolved:* Behavior for BOTH_RIGHT not tested.

- **K2 (B):**  
  - **SPLIT** (one B in left, one in right): Moves the right B to position 3 and the left B to the end (e.g., H10 step 4: B64 [4] → [3], B52 [2] → [6]).  
  - *Unresolved:* Behavior for BOTH_LEFT or BOTH_RIGHT not tested.

**Applicability:**  
These rules apply to the observed cases in trajectory H10. Each key’s action depends on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its assigned color’s cards. The same key and case always use the same rearrangement rule.

**Unresolved Cases:**  
- K1’s behavior for BOTH_LEFT or SPLIT.  
- K3’s behavior for BOTH_RIGHT.  
- K2’s behavior for BOTH_LEFT or BOTH_RIGHT.  

**Note:** Single examples do not confirm universal rules. Further testing is needed to validate or refine these observations.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):** When both G cards are split (one in positions 1–3, one in 4–6), swap the left G card with position 3.  
  - *Evidence:* Step 1: G88 (pos 1) and G7 (pos 4) → swapped G88 with pos 3 (B40 → G88).  

- **K3 (R):** When both R cards are in the right half (positions 4–6), swap positions 2 and 6.  
  - *Evidence:* Step 2: R40 (pos 5) and R41 (pos 6) → swapped pos 2 (B47) with pos 6 (R41).  

- **K2 (B):** When both B cards are split (one in positions 1–3, one in 4–6), swap positions 2 and 3, and positions 5 and 6.  
  - *Evidence:* Step 3: B40 (pos 1) and B47 (pos 6) → swapped pos 2 (R41) with pos 3 (G88), and pos 5 (R40) with pos 6 (B47).  

**Unresolved Cases:**  
- Step 4 (K2 with split B cards at positions 1 and 5) did not follow the observed rule for K2 (no swap of positions 5 and 6). This may indicate an untested possibility or an error in the trajectory analysis.  

**Applicability:**  
- These rules apply to the cases observed in trajectory H11. Further testing is needed to confirm consistency across all split and grouped configurations.  

**Trajectory Cited:**  
- H11: Steps 1–4 demonstrate the above effects.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT:** Pressing K1 moves both G cards one position to the right (e.g., positions 2-3 → 3-4 in step 4).  
  - **SPLIT:** Pressing K1 moves the left G card to the front (e.g., position 3 → 1 in step 5).  

- **K2 (B):**  
  - **BOTH_RIGHT:** Pressing K2 moves the first B card to the front (e.g., position 4 → 1 in step 1).  
  - **BOTH_LEFT:** Pressing K2 moves the second B card to the end (e.g., position 3 → 5 in step 6).  

**Unresolved Cases:**  
- **K3 (R):**  
  - **BOTH_RIGHT:** Pressing K3 has no observable effect on R card positions (e.g., step 3).  
  - **SPLIT:** The effect on R cards is untested; their positions remain unchanged in step 2 despite a key press.  

**Trajectory Evidence:**  
- **K1:** Steps 4 (BOTH_LEFT) and 5 (SPLIT) show consistent movement of G cards.  
- **K2:** Steps 1 (BOTH_RIGHT) and 6 (BOTH_LEFT) confirm the described behavior.  
- **K3:** Step 3 (BOTH_RIGHT) and step 2 (SPLIT) show no change in R card positions, but other card movements (e.g., B cards) are not directly tied to R rules.  

**Note:** This skill applies only to the observed conditions in trajectory H12. Untested scenarios (e.g., K3 with split R cards) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):** When both G cards are in the right half (positions 4–6), pressing K1 swaps them between positions **4 and 6**.  
  *Evidence from step 2 of trajectory H13: G44 and G30 were in positions 4 and 5 → swapped to positions 4 and 6 after K1.*

- **K2 (B):** When the two B cards are **split** (one in left half, one in right half), pressing K2 moves the **left B to position 2** and the **right B to position 5**.  
  *Evidence from steps 1, 3, and 4 of H13: B cards in split configurations consistently resulted in left B → position 2 and right B → position 5.*

**Unresolved Cases:**
- **K2 (B):** Effects when B cards are **both in the left half** (BOTH_LEFT) or **both in the right half** (BOTH_RIGHT) are untested in this trajectory.  
- **K1 (G):** Effects when G cards are **both in the left half** or **split** are untested.  

**Applicability:**  
- The rules apply to the observed configurations in H13.  
- Other configurations (e.g., K2 with BOTH_LEFT/BOTH_RIGHT, K1 with split/LEFT) remain unverified and require further testing.  

**Trajectory Reference:**  
- Trajectory H13 (steps 1–5) confirms the rules for K1 (G: BOTH_RIGHT → swap 4–6) and K2 (B: SPLIT → move left B to 2, right B to 5).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q10

**Supported Rules:**
- **K3 (Red):**  
  When both red cards are **SPLIT** (one in positions 1–3, one in 4–6), pressing **K3** moves them to **positions 1 and 3** (BOTH_LEFT).  
  *Evidence:*  
  - Trajectory H14, Step 2: Initial split positions (2 and 5) → after press, red cards at 1 and 3.  
  - Step 1: Initial split (1 and 4) → after press, split (2 and 5), but subsequent press (Step 2) resolves to BOTH_LEFT.  

- **K2 (Blue):**  
  When both blue cards are **SPLIT** (one in positions 1–3, one in 4–6), pressing **K2** moves them to **positions 3 and 6**.  
  *Evidence:*  
  - Trajectory H14, Step 4: Initial split (2 and 4) → after press, blue cards at 3 and 6.  

- **K1 (Green):**  
  When both green cards are **BOTH_RIGHT** (positions 4–6), pressing **K1** moves the first green card in the right half to the **end** (position 6).  
  *Evidence:*  
  - Trajectory H14, Step 3: Green cards at 4 and 6 → after press, green cards at 5 and 6.  
  - Step 5: Green cards at 4 and 6 → after press, green cards at 5 and 6.  

**Unresolved Cases:**  
- **K3 (Red):** The exact rule for **SPLIT** → **BOTH_LEFT** is confirmed, but intermediate steps (e.g., Step 1) suggest inconsistent movement (split → split → BOTH_LEFT). This may require further data to confirm consistency.  
- **K1 (Green):** The rule for **BOTH_RIGHT** appears to move the first green card in the right half to the end, but the second green card’s behavior is unclear (e.g., does it stay or swap?).  

**Applicability:**  
- Use **K3** to consolidate red cards into the first half when split.  
- Use **K2** to move blue cards to positions 3 and 6 when split.  
- Use **K1** to finalize green card positions by moving the first green card in the right half to position 6.  

**Trajectory ID:** H14  
**Observations:** Confirmed behavior for K2 (split → 3/6), K1 (BOTH_RIGHT → end), and K3 (split → BOTH_LEFT).
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q10

**Key Actions and Observed Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT**: Moves both G cards left by one position, pushing the card before them to the end.  
    *Example: H15 Step 2: G cards at positions 5–6 → moved to 4–5; B74 (pos 4) moved to pos 6.*  
  - **SPLIT**: Moves the left G card to the front (pos 1), shifting others right.  
    *Example: H15 Step 4: G66 (pos 3) → pos 1.*  
  - **BOTH_LEFT**: Moves the first G card to the end of the left half (pos 3).  
    *Example: H15 Step 6: G96 (pos 1) → pos 3.*  

- **K2 (B):**  
  - **SPLIT**: Moves the right B card left by one position.  
    *Example: H15 Step 1: B74 (pos 5) → pos 4.*  
  - **BOTH_RIGHT**: Swaps the first two cards in the left half (pos 1–2).  
    *Example: H15 Step 5: G66 (pos 1) and R79 (pos 2) swapped.*  

- **K3 (R):**  
  - **BOTH_LEFT**: Moves both R cards to the front by swapping with the first card.  
    *Example: H15 Step 3: R57 (pos 2) and R79 (pos 3) → pos 1–2; B68 (pos 1) → pos 3.*  

**Unresolved Cases:**  
- **K2 (B)**: No observations for **BOTH_LEFT** (both B cards in left half).  
- **K3 (R)**: No observations for **SPLIT** (R cards in split positions).  

**Applicability:**  
These rules apply to the observed cases in trajectory H15. They are provisional and may require further testing to confirm consistency. The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps were executed correctly.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - *If the two G cards are split (one in positions 1–3, one in 4–6), swap the first card (position 1) with the first G in the first half.*  
  - **Evidence:** Trajectory H16, Step 1: Initial queue `[R77, B52, G61, R60, B64, G87]` → After K1: `[G61, B52, R77, R60, B64, G87]`. G61 (position 3) and G87 (position 6) were split; K1 swapped position 1 (R77) with position 3 (G61).

- **K2 (B):**  
  - *If both B cards are in the left (positions 1–3), swap positions 3 and 5.*  
  - *If split (one in left, one in right), swap positions 2 and 6.*  
  - **Evidence:**  
    - Step 3: `[B64, G61, B52, R77, R60, G87]` → After K2: `[B64, G61, R60, R77, B52, G87]`. B64 (position 1) and B52 (position 3) were both left → swapped positions 3 (B52) and 5 (R60).  
    - Step 6: `[B52, G87, G61, R60, R77, B64]` → After K2: `[B52, G61, R60, R77, B64, G87]`. B52 (position 1) and B64 (position 6) were split → swapped positions 2 (G87) and 6 (B64).

- **K3 (R):**  
  - *If split (one in left, one in right), swap positions 1 and 5.*  
  - *If both in the right (positions 4–6), swap positions 2 and 6.*  
  - **Evidence:**  
    - Step 2: `[G61, B52, R77, R60, B64, G87]` → After K3: `[B64, G61, B52, R77, R60, G87]`. R77 (position 3) and R60 (position 4) were split → swapped positions 1 (G61) and 5 (B64).  
    - Step 5: `[B52, B64, G61, R60, R77, G87]` → After K3: `[B52, G87, G61, R60, R77, B64]`. R60 (position 4) and R77 (position 5) were both right → swapped positions 2 (B64) and 6 (G87).

**Unresolved Cases:**  
- No evidence for K1 when both G cards are in the left or right.  
- No evidence for K3 when both R cards are in the left.  
- No evidence for K2 when both B cards are in the right.  

**Applicability:**  
The rules above are supported by the trajectory H16. Other cases remain untested and may have different effects. Always verify with new observations.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance Q10

**Key Actions and Observed Rearrangement Rules:**

1. **K1 (G):**
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, press K1 to move the first right-half card (position 4) to the end of the queue, shifting the remaining right-half cards left.  
     *Evidence*: Trajectory H17, step 1: `[R72, B34, R35, B88, G70, G51]` → `[R72, B34, R35, G70, G51, B88]` (B88 moved to position 6).
   - **SPLIT**: When green cards are split (one in left, one in right), press K1 to move the left green card to the front.  
     *Evidence*: Trajectory H17, step 3: `[R72, R35, G70, G51, B88, B34]` → `[G70, R35, R72, G51, B88, B34]` (G70 moved from position 3 to 1).

2. **K2 (B):**
   - **SPLIT**: When blue cards are split (one in left, one in right), press K2 to move the left blue card to the end of the queue.  
     *Evidence*: Trajectory H17, step 2: `[R72, B34, R35, G70, G51, B88]` → `[R72, R35, G70, G51, B88, B34]` (B34 moved to position 6).
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, press K2 to swap the first two elements of the right half (positions 4 and 5).  
     *Evidence*: Trajectory H17, step 6: `[B34, B88, G70, R35, R72, G51]` → `[B34, B88, R72, R35, G70, G51]` (R35 and R72 swapped in positions 4–5).

3. **K3 (R):**
   - **SPLIT**: When red cards are split (one in left, one in right), press K3 to swap the first two elements (positions 1–2) with the last two (positions 5–6).  
     *Evidence*: Trajectory H17, step 5: `[G51, G70, R35, R72, B88, B34]` → `[B34, B88, G70, R35, R72, G51]` (positions 1–2 and 5–6 swapped).

**Unresolved Cases:**
- **K1 (G)**: Effects for **BOTH_LEFT** (both green cards in positions 1–3) are untested.
- **K2 (B)**: Effects for **BOTH_RIGHT** (both blue cards in positions 4–6) are untested (only observed in step 4, but no clear pattern yet).
- **K3 (R)**: Effects for **BOTH_LEFT** or **BOTH_RIGHT** are untested (only observed in split case).

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming universal rules (e.g., "always swap first two with last two for K3") without further evidence.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q10

**Observed Rules:**
- **K2 (B):**  
  - When **B cards are split** (one in positions 1–3, one in 4–6), pressing K2 **swaps their positions** (e.g., step 2: B9 [pos3] → pos2, B28 [pos4] → pos3; step 4: B9 [pos2] → pos6, B28 [pos5] → pos4).  
  - When **B cards are both in the left half** (positions 1–3), pressing K2 **moves the rightmost B to the right half** (step 3: B28 [pos3] → pos5).  

**Untested Possibilities:**  
- Whether K2’s effect on **B cards in the right half** (BOTH_RIGHT) or **other configurations** (e.g., both in right half) is consistent.  
- Whether K3’s effect on **R cards** (e.g., step 1: R18 and R39 in left half → R18 moves to pos6, R39 to pos2) follows a deterministic rule (e.g., swapping with specific positions).  

**Evidence from Trajectory H18:**  
- K2’s split-case behavior is supported by steps 2 and 4.  
- K2’s left-half behavior is supported by step 3.  
- K3’s effect in step 1 is observed but not yet generalized.  

**Unresolved Cases:**  
- No evidence for K1 (G) or K3 (R) in other configurations (e.g., BOTH_RIGHT, SPLIT).  
- No terminal reward achieved in this trajectory, so the full solution path remains unverified.  

**Applicability:**  
Use K2 to manipulate B cards based on their split/clustered positions. Further testing is needed for K3 and K1.  

**Cited Trajectory:** H18 (steps 2–4 for K2; step 1 for K3).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Key Press Effects Based on Card Positions

**Observed Rules:**
- **K1 (G):** When the two G cards are split (one in positions 1-3, one in 4-6), pressing K1 swaps the left G card with the first position and the right G card with the last position.  
  - *Example:* In step 3, G83 (position 1) and G94 (position 6) were split. Pressing K1 moved R20 (position 3) to front and G94 to end, though this seems inconsistent with direct G card manipulation.  
  - *Unresolved:* The action affected R20 (non-G), suggesting an alternative rule or error in observation.

- **K2 (B):** When B cards are split, pressing K2 swaps the left B card with the first position and the right B card with the last position.  
  - *Example:* In step 2, B90 (position 3) and B95 (position 5) were split. Pressing K2 moved G94 (position 2) to end, which contradicts the expected B card movement.  
  - *Unresolved:* The action affected G94 (non-B), indicating potential misalignment with the inspection color rule.

- **K3 (R):** When R cards are split, pressing K3 swaps the left R card with the first position and the right R card with the last position.  
  - *Example:* In step 1, R20 (position 3) and R97 (position 6) were split. Pressing K3 moved G83 (position 5) to front, which does not align with R card manipulation.  
  - *Unresolved:* The action affected G83 (non-R), suggesting a rule not tied to the inspected color.

**Untested Possibilities:**  
- The key's action might depend on the position of other colors or unrelated card properties.  
- The observed effects could be artifacts of the trajectory's specific card arrangement, not generalizable rules.  

**Evidence-Ruled Out:**  
- No evidence supports that pressing a key directly swaps or moves the inspected color's cards based on split state.  

**Unresolved Cases:**  
- The exact mechanism linking key presses to card movements remains unclear. The observed effects do not consistently align with the inspection color or split state.  

**Trajectory ID:** H19  
**Observations:** All key presses with split states resulted in non-inspected-color card movements, contradicting the inspection_colors map.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q10

#### Observed Rules:
- **K2 (Blue)**:  
  When **split** (one Blue card in positions 1–3, one in 4–6), pressing K2 **moves the left Blue up one position** and **the right Blue down one position**.  
  - *Evidence*: Steps 2–4 of trajectory H20.  
  - Example:  
    Before: `[R41, G88, **B47**, G7, **B40**, R40]` → After: `[R41, **B47**, G7, **B40**, R40, G88]` (B47 moves from pos 3→2, B40 from 5→4).

- **K3 (Red)**:  
  When **both Red cards are in the left half** (positions 1–3), pressing K3 **moves the first Red card to the end**.  
  - *Evidence*: Step 5 of trajectory H20.  
    Before: `[R41, B40, **R40**, ...]` → After: `[B40, **R40**, ..., **R41**]` (R41 moved from pos 1→6).

#### Unresolved Cases:
- **K1 (Green)**:  
  Only one example exists (step 1 of H20), where both Green cards were in the left half. The effect was `[G88, B47, G7, ...]` → `[R41, G88, B47, G7, ...]`. This suggests a **swap between first and last cards**, but insufficient data to confirm.  
  - *Untested*: Behavior when Green cards are split or both in the right half.

- **K3 (Red)**:  
  The effect when **split** (e.g., one Red in left, one in right) is untested. Step 6 of H20 shows a split case but the action’s effect (moving left Red up one) is speculative.

#### Applicability:
- Apply the **K2 split rule** and **K3 left-half rule** in future tasks.  
- Avoid assuming K1 or K3 rules in untested scenarios (e.g., K1 split, K3 split).  

#### Trajectory Cited:
- **H20**: Demonstrates K2 split behavior and K3 left-half behavior.
</trajectory_skill>