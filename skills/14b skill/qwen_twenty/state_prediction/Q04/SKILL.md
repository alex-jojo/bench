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

<trajectory_skill id="H02">


### Skill for Instance Q04

**Supported Rules:**
- **K2 (G) - BOTH_RIGHT:** When both G cards are in positions 4–6, the rightmost G card moves to position 1, and the rest of the queue shifts right by one (e.g., H02 step 1: G98 from pos6 → pos1; others shift right).
- **K3 (B) - SPLIT:** When B cards are split (one in 1–3, one in 4–6), the right B card swaps with the card in position 4 (e.g., H02 steps 2 and 4: B98/B23 from pos6 → pos4, and pos4 card moves to pos6).

**Unresolved Cases:**
- **K1 (R) - SPLIT:** Observed in H02 step 3, where R99 (pos6) moved to pos5, and B23 (pos3) moved to pos6. However, this specific pattern may not generalize without further evidence.
- **K1 (R) - BOTH_LEFT/RIGHT:** No observed cases; behavior unknown.
- **K2 (G) - SPLIT/BOTH_LEFT:** Not tested in the trajectory.
- **K3 (B) - BOTH_LEFT/RIGHT:** Not tested in the trajectory.

**Observations from H02:**
- K2’s action in step 1 confirms the **BOTH_RIGHT** rule.
- K3’s actions in steps 2 and 4 confirm the **SPLIT** rule.
- K1’s action in step 3 shows a possible **SPLIT** behavior but requires more data to validate.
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

<trajectory_skill id="H04">


### Skill for Instance Q04

**Supported Rules:**  
- **K1 (R) - SPLIT**: When both R cards are split (one in positions 1-3, one in 4-6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
- **K2 (G) - SPLIT**: When both G cards are split, the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
- **K3 (B) - SPLIT**: When both B cards are split, the rearrangement rule is `[1, 2, 3, 6, 5, 4]`.  

**Applicability:**  
These rules apply when the inspected color’s two cards are in opposite halves of the queue (SPLIT). The observed trajectories (H04) confirm these rules for all three keys.  

**Unresolved Cases:**  
- **BOTH_LEFT** and **BOTH_RIGHT** branches for any key are untested in this instance. No evidence rules them out, but they remain unconfirmed.  

**Evidence:**  
- Trajectory H04 steps 1–6 confirm the SPLIT rules for K1, K2, and K3.  
- The terminal reward of 1 indicates the goal was reached via these rules.  

**Note:** A single example does not establish universal rules for other branches. Future tasks should test additional branches (BOTH_LEFT, BOTH_RIGHT) for completeness.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q04

**Supported Rules:**

- **K1 (R):**  
  - *When both red cards are in the right half (positions 4–6, branch `BOTH_RIGHT`)*, the first and last cards of the queue are swapped.  
  - **Evidence:** Trajectory H05, steps 1 and 4.  
    - Step 1: `[B14, B12, G58, R88, R91, G48]` → `[G48, B12, G58, R88, R91, B14]` (swapped positions 1 and 6).  
    - Step 4: `[G48, G58, B12, R91, B14, R88]` → `[R88, G58, B12, R91, B14, G48]` (swapped positions 1 and 6).  

- **K2 (G):**  
  - *When both green cards are in the left half (positions 1–3, branch `BOTH_LEFT`)*, positions 2 and 4 are swapped.  
  - **Evidence:** Trajectory H05, step 2.  
    - Before: `[G48, B12, G58, R88, R91, B14]` → After: `[G48, R88, G58, B12, R91, B14]` (swapped positions 2 and 4).  

- **K3 (B):**  
  - *When both blue cards are in the right half (positions 4–6, branch `BOTH_RIGHT`)*, the effect is **unresolved**.  
  - **Observation:** Trajectory H05, step 3.  
    - Before: `[G48, R88, G58, B12, R91, B14]` → After: `[G48, G58, B12, R91, B14, R88]`.  
    - Blue cards (B12, B14) move from positions 4 and 6 to 3 and 5. However, the exact rule (e.g., swapping positions 3 and 5, or other transformations) is **unconfirmed** due to lack of additional data.  

**Unresolved Cases:**  
- No evidence for K1 or K2 when their target colors are split (`SPLIT`) or in the opposite half.  
- K3’s behavior in other branches (e.g., `BOTH_LEFT`, `SPLIT`) is untested.  

**Actionable Insight:**  
Use K1 to swap first/last cards when red cards are in the right half. Use K2 to swap positions 2 and 4 when green cards are in the left half. Avoid relying on K3’s behavior until further observations clarify its rules.  

**Citations:**  
- Trajectory H05: Steps 1–4 (K1, K2, K3 actions).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q04

**Supported Rules:**

1. **K1 (Red) - BOTH_LEFT:**  
   When both red cards are in the front half (positions 1–3), pressing **K1** rotates the back half (positions 4–6) **left by one**.  
   - *Evidence:*  
     - **H06-step1:** Initial back half `[G44, B65, B34]` → `[B65, B34, G44]` (left rotation).  
     - **H06-step2:** Back half `[B65, B34, G44]` → `[B34, G44, B65]` (another left rotation).  

2. **K3 (Blue) - SPLIT:**  
   When blue cards are split (one in front, one in back), pressing **K3** swaps the green cards in positions 4 and 6.  
   - *Evidence:*  
     - **H06-step4:** Green cards `[G5, G44]` in positions 4 and 6 → swapped to `[G44, G5]`.  

**Unresolved Cases:**

- **K2 (Green) - BOTH_RIGHT:**  
  Pressing **K2** when both green cards are in the back half (positions 4–6) shows inconsistent behavior:  
  - **H06-step3:** No change (same queue before/after).  
  - **H06-step5:** Front half rotated left (e.g., `[R82, R18, B34]` → `[G44, R82, R18]`), and back half adjusted (e.g., `B34` moved from position 3 to 4).  
  - *Possibility:* The rule depends on additional factors (e.g., positions of other colors) or may require more data to confirm.  

**Applicability:**  
- Use **K1** to rotate the back half left when red is in the front.  
- Use **K3** to swap green cards when blue is split.  
- Avoid assuming **K2** behavior for BOTH_RIGHT until further evidence is available.  

**Unresolved:**  
- **K2**'s effect when green is in the back remains ambiguous.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance Q04**  
- **K1 (R):**  
  - *BOTH_RIGHT* (both red cards in positions 4–6): Swap positions **1 ↔ 6** (observed in steps 1 and 3).  
- **K3 (B):**  
  - *BOTH_LEFT* (both blue cards in positions 1–3): Swap positions **2 ↔ 3** (step 2).  
  - *SPLIT* (one blue in 1–3, one in 4–6): Swap positions **4 ↔ 6** (steps 5 and 7).  
- **K2 (G):**  
  - *BOTH_LEFT* (both green cards in positions 1–3): Swap positions **2 ↔ 4** (step 4).  
  - *SPLIT* (green cards split): **Unresolved** (no observed pattern in the trajectory; further testing required).  

**Evidence:**  
- Confirmed rules from trajectory H07 (steps 1–7).  
- Terminal reward indicates success via these actions.  
- K2's *SPLIT* case remains untested in this instance.  

**Note:** Apply confirmed rules for K1, K3, and K2's *BOTH_LEFT* branch. Avoid assuming K2's *SPLIT* behavior without additional data.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q04

**Supported Rules:**
- **K1 (R):**
  - **BOTH_LEFT:** When both red cards are in positions 1–3, swap the green cards in positions 4 and 5.  
    *Evidence:* Step 4 (trajectory H08), where pressing K1 on `[R59, B54, R53, B18, G23, G93]` resulted in `[R59, B54, R53, G23, G93, B18]` (G23 and G93 swapped).
  - **SPLIT:** When red cards are split (one in 1–3, one in 4–6), move the right red card to position 4 and the left green card (position 3) to position 6.  
    *Evidence:* Step 2 (trajectory H08), where pressing K1 on `[R59, B54, G23, G93, R53, B18]` resulted in `[R59, B54, G93, R53, B18, G23]`.

- **K2 (G):**
  - **SPLIT:** When green cards are split (e.g., positions 3 and 6), swap them.  
    *Evidence:* Step 3 (trajectory H08), where pressing K2 on `[R59, B54, G93, R53, B18, G23]` resulted in `[R59, B54, R53, B18, G23, G93]` (G93 and G23 swapped).

- **K3 (B):**
  - **SPLIT:** When blue cards are split (e.g., positions 2 and 4 or 2 and 6), move the right blue card to the end (position 6) and swap with the card in the rightmost position of the same half.  
    *Evidence:* Step 1 (trajectory H08) moved B18 (position 4) to 6, swapping with G93 (position 6). Step 5 moved B18 (position 6) to 5, swapping with G23 (position 5).

**Unresolved Cases:**
- **K3 (B):** The exact rule for SPLIT when blue cards are in different halves (e.g., positions 2 and 6 vs. 2 and 4) is not fully consistent, but the trajectory shows swaps with the rightmost card in the same half. Further testing is needed to confirm generalization.

**Applicability:**
- Apply the above rules based on the positions of the inspected color’s cards before each press. If the rule is untested (e.g., K3 with both blue cards in positions 4–6), avoid assumptions.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q04

**Supported Rules:**
- **K1 (Red)**: When the two red cards are **SPLIT** (one in positions 1–3, one in 4–6), the queue rearranges by rotating positions 3–6 to [4, 5, 6, 3].  
  *Evidence*: Trajectory H09, steps 1 and 4.  
- **K2 (Green)**: When the two green cards are **SPLIT**, the queue rearranges by rotating positions 3–6 to [4, 5, 6, 3].  
  *Evidence*: Trajectory H09, step 3.  
- **K3 (Blue)**: When the two blue cards are **BOTH_LEFT** (both in positions 1–3), the first three positions rotate to [3, 1, 2].  
  *Evidence*: Trajectory H09, step 2.  

**Applicability:**  
- These rules apply **only** to the observed branches (SPLIT for K1/K2, BOTH_LEFT for K3).  
- Other branches (e.g., K1/BOTH_LEFT, K3/SPLIT) are **untested** and not ruled out.  

**Unresolved Cases:**  
- No evidence exists for K1/K2 when their target colors are BOTH_LEFT or BOTH_RIGHT.  
- No evidence exists for K3 when its target color is SPLIT or BOTH_RIGHT.  

**Conclusion:** Use the above rules for the tested branches; avoid assuming behavior for untested cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q04

**Supported Rules:**
- **K2 (Green):**
  - **BOTH_LEFT:** When both green cards are in positions 1–3, the rule swaps them with positions 2 and 4 (e.g., step 1: G10 and G20 move to positions 4 and 3).
  - **BOTH_RIGHT:** When both green cards are in positions 4–6, the rule moves the first green to position 1 and the second to position 6 (e.g., step 6: G10 and G20 move to positions 6 and 1, respectively).

- **K3 (Blue):**
  - **SPLIT:** When blue cards are split (e.g., positions 1 and 5), the rule swaps positions 4 and 6 (e.g., step 2: G10 and R95 swap).
  - **BOTH_LEFT:** When both blue cards are in positions 1–3, the rule swaps positions 1 and 2, and positions 2 and 3 (e.g., step 7: B76 and B67 move to positions 3 and 1).

- **K1 (Red):**
  - **SPLIT:** When red cards are split (e.g., positions 2 and 4), the rule moves the right red card to position 3 (e.g., step 3: R95 moves to position 3).
  - **BOTH_LEFT:** When both red cards are in positions 1–3, the rule swaps positions 4 and 6 (e.g., step 4: B76 and G10 swap).

**Applicability:**  
These rules apply based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards. The same key and branch always use the same rearrangement rule.

**Unresolved Cases:**  
- K2's **BOTH_RIGHT** rule is observed in step 6 but lacks a second example to confirm consistency.  
- K3's **BOTH_LEFT** rule is inferred from step 7 but requires further validation.  
- K1's **BOTH_LEFT** rule is observed in step 4 but lacks additional evidence for generalization.

**Trajectory Evidence:**  
- **H10** confirms the above rules for K2 (steps 1, 5, 6), K3 (steps 2, 7), and K1 (steps 3, 4).  
- The terminal reward of 0 indicates the goal was not reached within the budget, but intermediate steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q04

**Supported Rules:**

- **K1 (R):**  
  - **SPLIT** (one red card in positions 1–3, one in 4–6): Swap the first card (position 1) with the right red card (position 6). The left red card remains in its position.  
  - *Observed in H11, step 1: R82 (position 6) moved to 1, B65 (position 1) to 6.*

- **K2 (G):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Swap positions 2 and 4.  
    - *Observed in H11, step 2: G44 (position 2) moved to 4, R18 (position 4) to 2.*  
  - **SPLIT** (one green in 1–3, one in 4–6): Swap positions 3 and 6, and swap positions 4 and 5.  
    - *Observed in H11, steps 3 and 5: G5 (position 3) ↔ 6, B34 (position 4) ↔ 5.*

- **K3 (B):**  
  - **BOTH_RIGHT** (both blue cards in positions 4–6): Swap positions 2 and 3, and swap positions 4 and 5.  
    - *Observed in H11, step 4: G44 (position 2) ↔ 3, B34 (position 4) ↔ 5.*

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT or K1/BOTH_RIGHT.  
- No evidence for K3/SPLIT or K3/BOTH_LEFT.  
- Rules are inferred from H11’s trajectory; further data may refine or contradict these patterns.  

**Cited Trajectory:** H11 (steps 1–5).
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

<trajectory_skill id="H13">


### Skill for Instance Q04

**Supported Rules:**

1. **K1 (R):**
   - **BOTH_LEFT**: When both R cards are in positions 1–3, the right half (positions 4–6) rotates left by one.  
     *Example: In step 7, [B48, B19, G59] → [B19, G59, B48].*
   - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), the rightmost R moves to front, and the left R shifts to position 4.  
     *Example: In step 4, R85 (position 6) → front; R19 (position 3) → position 4.*

2. **K2 (G):**
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, the rightmost G moves to front, and the other G shifts to position 5.  
     *Example: In step 2, G59 (position 6) → front; G13 (position 4) → position 5.*

3. **K3 (B):**
   - **BOTH_LEFT**: When both B cards are in positions 1–3, they swap positions, and the first card moves to position 2.  
     *Example: In step 1, B48 and B19 swap; R19 (position 1) → position 3.*
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, they shift left by one, and the card in position 2 moves to the end.  
     *Example: In step 6, B48 and B19 shift left; G59 (position 2) → position 6.*

**Unresolved Cases:**  
- No evidence for K1 in **BOTH_RIGHT** or K2 in **SPLIT**.  
- No evidence for K3 in **SPLIT**.  

**Citations:**  
- Trajectory H13 steps 1–7 (observed transitions).  
- Terminal reward confirms the goal was reached.  

**Note:** These rules apply to the observed conditions in H13. Other scenarios may require further testing.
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

<trajectory_skill id="H16">


### Skill for Instance Q04

**Supported Rules:**
- **K1 (Red):**  
  - **BOTH_LEFT** (both Red cards in positions 1–3): Swap positions **4 ↔ 5**.  
  - *Evidence:* Step 2 and Step 4 in H16, where K1 caused positions 4 and 5 to swap.  

- **K3 (Blue):**  
  - **SPLIT** (one Blue card in positions 1–3, one in 4–6): Swap positions **4 ↔ 6**.  
  - *Evidence:* Step 3 and Step 6 in H16, where K3 caused positions 4 and 6 to swap regardless of Blue card positions.  

- **K2 (Green):**  
  - **SPLIT** (one Green card in positions 1–3, one in 4–6): Move left Green card to position **6**, right Green card to position **5**.  
  - *Evidence:* Step 1 in H16, where Green cards at positions 3 and 6 were rearranged to 5 and 6.  

**Unresolved Cases:**  
- Rules for **K1 in BOTH_RIGHT**, **K2 in BOTH_LEFT**, and **K3 in BOTH_LEFT/BOTH_RIGHT** are untested in this trajectory.  
- No evidence for K2 in **BOTH_LEFT** or **BOTH_RIGHT**.  

**Applicability:**  
Use the above rules for the observed branches. Other cases remain unverified.  

**Trajectory ID:** H16 (steps 1–6).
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

<trajectory_skill id="H18">


### Skill for Instance Q04

**Supported Rules:**

- **K1 (Red):**
  - **SPLIT**: When red cards are in positions 2 and 4, pressing K1 swaps the red card in position 4 with position 3, and the card in position 3 moves to position 5. (Observed in step 3 of trajectory H18.)
  - **BOTH_LEFT**: When both red cards are in positions 2 and 3, pressing K1 rearranges positions 4–6 (e.g., [B24, G39, G7] → [G39, G7, B24]). (Observed in step 4 of trajectory H18.)

- **K2 (Green):**
  - **BOTH_LEFT**: When green cards are in positions 2 and 3, pressing K2 moves them to positions 3 and 4, swapping with the card in position 4 (e.g., [G39, G7, R55] → [G7, R55, G39]). (Observed in step 1 of trajectory H18.)

- **K3 (Blue):**
  - **SPLIT**: When blue cards are in positions 1 and 5, pressing K3 swaps the cards in positions 4 and 6 (e.g., [G39, R57] → [R57, G39]). (Observed in step 2 of trajectory H18.)

**Unresolved Cases:**
- No evidence yet for K1 when both red are in the right (BOTH_RIGHT) or K2/K3 when their colors are in BOTH_RIGHT.  
- The exact mechanics of K1’s rearrangement for positions 4–6 when red are in the left remain partially ambiguous (e.g., whether it’s a rotation or swap).  

**Applicability:**
- Use the above rules for the observed branches. Avoid assumptions for untested cases.  

**Trajectory Evidence:**
- Trajectory H18 confirms the rules for K1 (SPLIT/BOTH_LEFT), K2 (BOTH_LEFT), and K3 (SPLIT).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Q04 Card Rearrangement Rules

**Observed Rules for Key Presses:**

- **K3 (B):**
  - **SPLIT (B in positions 1/4):** Swap the B in the second half (position 4) with the G in the second half (position 6).  
    *Example: H19 Step 1: B27 (pos 4) ↔ G29 (pos 6).*
  - **BOTH_RIGHT (B in positions 4/5):** Swap the B cards with G cards in positions 3 and 6.  
    *Example: H19 Step 6: B27 (pos 4) ↔ G29 (pos 3), B88 (pos 5) ↔ G46 (pos 6).*

- **K2 (G):**
  - **SPLIT (G in positions 2/4):** Swap the G in the second half (position 4) with the R in the second half (position 5).  
    *Example: H19 Step 2: G29 (pos 4) ↔ R58 (pos 5).*
  - **BOTH_LEFT (G in positions 2/3):** Swap the second G (position 3) with the R in the second half (position 4).  
    *Example: H19 Step 4: G29 (pos 3) ↔ R58 (pos 4).*

- **K1 (R):**
  - **SPLIT (R in positions 3/5):** Move the R in the first half (position 3) to the front and the R in the second half (position 5) to position 4.  
    *Example: H19 Step 3: R44 (pos 3) → pos 1, R58 (pos 5) → pos 4.*
  - **BOTH_LEFT (R in positions 1/2):** Swap the G in position 4 with the B in position 5.  
    *Example: H19 Step 5: G46 (pos 4) ↔ B88 (pos 5).*

**Unresolved Cases:**
- **K1 (R):** No evidence for **BOTH_RIGHT** (both R cards in the second half).  
- **K2 (G):** No evidence for **BOTH_RIGHT** (both G cards in the second half).  
- **K3 (B):** No evidence for **BOTH_LEFT** (both B cards in the first half).

**Application:**  
Use the above rules for the observed branches. For untested branches (e.g., K1/BOTH_RIGHT), avoid assumptions and treat as unresolved.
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