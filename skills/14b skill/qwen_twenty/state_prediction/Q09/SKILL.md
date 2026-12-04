<trajectory_skill id="H01">


### Provisional Skill for Instance Q09

**Supported Rules:**
- **K1 (R):** When the two red cards are **split** (one in positions 1–3, one in 4–6), **swap the right red to position 1**, **left red to position 3**, and **shift the original front card to position 2**.  
  *(Observed in H01 step 1: R61 (pos 4) → pos 1, R27 (pos 2) → pos 3, G99 (pos 1) → pos 2.)*

- **K2 (B):** When the two blue cards are **split**, **swap positions 1 and 3**.  
  *(Observed in H01 step 2: R61 (pos 1) ↔ R27 (pos 3).)*

- **K3 (G):**  
  - **Split:** Move the two green cards to **positions 4 and 6** (left green → pos 4, right green → pos 6).  
    *(Observed in H01 step 3: G99 (pos 3) → pos 6, G39 (pos 5) → pos 4.)*  
  - **Both right:** Swap **positions 2 and 4**.  
    *(Observed in H01 step 4: G39 (pos 4) ↔ R61 (pos 2).)*

**Applicability:**  
These rules apply to the observed cases in trajectory H01. Untested possibilities (e.g., K1 with both reds in the left/right half, K3 with both greens in the left half) remain unresolved. The evidence does not rule out alternative explanations for unobserved cases.

**Unresolved Cases:**  
- K1 with both reds in the same half.  
- K2 with both blues in the same half.  
- K3 with both greens in the left half.  

**Trajectory Reference:**  
- H01 steps 1–4 confirm the rules for K1 (split), K2 (split), and K3 (split → both right → swap 2/4).
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance Q09

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_LEFT:** When both red cards are in positions 1–3, pressing K1 swaps the **rightmost red card** with the **green card in position 6**.  
    *(Observed in step 2: R43 [pos 3] ↔ G30 [pos 6].)*  
  - **SPLIT:** When red cards are split (one in 1–3, one in 4–6), pressing K1 swaps the **left red card** with the **first card** (pos 1) and the **right red card** with the **fourth card** (pos 4).  
    *(Observed in step 3: R16 [pos 2] ↔ B32 [pos 4], R43 [pos 6] ↔ G57 [pos 1].)*  

- **K2 (B):**  
  - **SPLIT:** When blue cards are split (e.g., B23 in pos 1, B32 in pos 4), pressing K2 moves the **left blue card** to the **right half** (pos 5) and leaves the **right blue card** in its position.  
    *(Observed in step 1: B23 [pos 1] → pos 5, B32 [pos 4] remains.)*  

- **K3 (G):**  
  - **SPLIT:** When green cards are split (e.g., G57 in pos 2, G30 in pos 5), pressing K3 swaps the **left green card** with the **third card** (pos 3) and the **right green card** with the **fifth card** (pos 5).  
    *(Observed in step 6: G57 [pos 2] ↔ R43 [pos 3], G30 [pos 5] ↔ R16 [pos 5].)*  

**Unresolved Cases:**  
- **K3 (G):** No evidence for **BOTH_LEFT** or **BOTH_RIGHT** cases (e.g., both greens in 1–3 or 4–6).  
- **K1 (R):** **BOTH_RIGHT** case (both reds in 4–6) is untested.  

**Applicability:**  
- Use the above rules for the observed cases. For untested scenarios (e.g., K3 with both greens in the same half), avoid assumptions.  

**Trajectory Evidence:**  
- **H02:** Steps 1–2 (K2, K1), 6–7 (K3) confirm the rules for split and BOTH_LEFT cases.  

**Unresolved Possibilities:**  
- K3’s behavior for **BOTH_LEFT** or **BOTH_RIGHT** may differ; further testing required.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q09

**Supported Rules:**
- **K1 (R):** When both red cards are in the **right half (BOTH_RIGHT)**, move the **first card to the end**.
  - Observed in H03: Initial queue `[B70, G69, G87, R42, B21, R99]` → After K1: `[G69, G87, R42, B21, R99, B70]`.
- **K3 (G):** When both green cards are in the **left half (BOTH_LEFT)**, **swap positions 1 and 5**.
  - Observed in H03: `[G69, G87, R42, B21, R99, B70]` → After K3: `[R99, G69, G87, R42, B21, B70]`.
- **K2 (B):** When both blue cards are in the **right half (BOTH_RIGHT)**, **rotate the first three positions left once**.
  - Observed in H03: `[R99, G69, G87, R42, B21, B70]` → After K2: `[G87, R99, G69, R42, B21, B70]`.

**Applicability:**  
These rules apply **only** when the inspected color's two cards are in the specified half (BOTH_LEFT/BOTH_RIGHT). Other cases (e.g., split positions) are **untested** in this trajectory.

**Unresolved Cases:**  
- No evidence for K1/K2/K3 when the inspected color's cards are **split** (one in left, one in right).  
- No evidence for K1/K3 when the inspected color's cards are in the **opposite** half (e.g., K1 with red cards in the left half).

**Cited Trajectory:**  
- H03: Confirms the above rules for the specific conditions observed.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance Q09

**Key Actions and Observed Effects:**

- **K2 (B):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 moves the second blue card to position 6 (e.g., step 2: `B42` moved from position 2 to 6).
  - **SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K2 moves the left blue card to the right half (e.g., step 4: `B90` moved from position 1 to 5).
  - **BOTH_RIGHT**: Unobserved; effect unknown (step 5 shows unclear behavior involving non-blue cards).

- **K3 (G):**
  - **SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K3 moves both to the right half (e.g., step 1: `G64` and `G86` moved to positions 5–6).
  - **BOTH_RIGHT**: When both green cards are in 4–6, pressing K3 splits them (e.g., step 3: `G86` moved to position 2, `G64` to 5).
  - **BOTH_LEFT**: When both green cards are in 1–3, pressing K3 splits them (e.g., step 6: `G64` and `G86` moved to positions 3 and 4).

**Unresolved Cases:**
- K2’s effect when both blue cards are in the right half (positions 4–6) remains untested.
- No evidence supports or rules out always/never conditions; alternative explanations exist for unobserved states. 

**Trajectory Evidence:**
- Trajectory H04 confirms the above rules for K2 (BOTH_LEFT/SPLIT) and K3 (SPLIT/BOTH_RIGHT/BOTH_LEFT).  
- Failed terminal reward (0) indicates the budget was exhausted without reaching the goal.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance Q09

**Observed Rules:**
1. **K3 (G) - BOTH_LEFT**: When both green cards are in positions 1-3, the first card is replaced with the red card from position 5 (e.g., step 1: `["G94", "B72", "G5", ...]` → `["R22", "G94", ...]`). This suggests a specific swap or move involving non-green cards, though the exact rule is unclear due to limited data.

2. **K2 (B) - SPLIT**: When blue cards are split (one in left, one in right), the first card is swapped with the blue card in the left half (e.g., step 2: `["R22", "G94", "B72", ...]` → `["R63", "G94", "B72", ...]`). However, this contradicts the case determination in step 4, where both blue cards were in the right half but labeled as SPLIT, indicating potential data inconsistency.

3. **K1 (R) - SPLIT**: When red cards are split, the first card is swapped with a green card in the left half (e.g., step 3: `["R63", "G94", ...]` → `["G5", "R63", ...]`). This may involve moving the first card to the position of a non-red card in the left half.

**Unresolved Cases:**
- The case determination in step 4 (K2, blue cards in positions 4 and 6) is labeled as SPLIT, but both cards are in the right half (BOTH_RIGHT). This inconsistency prevents confirming a rule for K2 in the BOTH_RIGHT case.
- The exact mechanism for K3 in the BOTH_LEFT case remains ambiguous due to limited examples and the presence of non-color cards in the swap.

**Conclusion:**
- **Supported Rules**: K2 swaps the first card with the left-half blue card in SPLIT cases; K1 swaps the first card with a left-half green card in SPLIT cases.
- **Unconfirmed**: K3's rule in BOTH_LEFT and K2's rule in BOTH_RIGHT require further data.
- **Cited Trajectory**: H05 (steps 1-4).
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill:**

- **Key Actions:**  
  For each key (K1: R, K2: B, K3: G), identify the two cards of its assigned color.  
  - **BOTH_LEFT:** If both cards are in positions 1–3, press the key to swap the **rightmost** card of that color with the **rightmost** card in positions 4–6.  
  - **BOTH_RIGHT:** If both cards are in positions 4–6, press the key to swap the **leftmost** card of that color with the **leftmost** card in positions 1–3.  
  - **SPLIT:** If one card is in positions 1–3 and the other in 4–6, press the key to swap the two cards across the halves.  

**Evidence:**  
- Trajectory **H06** confirms this:  
  - **K3 (G)**: Both G cards were in positions 4–6 → swapped G50 (pos 4) with R65 (pos 1).  
  - **K1 (R)**: Split R cards (pos 1 and 4) → swapped R65 (pos 1) with R13 (pos 4).  
  - **K2 (B)**: Both B cards in positions 4–6 → swapped B57 (pos 4) with G50 (pos 3).  
  - **K1 (R)**: Both R cards in positions 2–3 → swapped R65 (pos 3) with B76 (pos 6).  
  - **K2 (B)**: Both B cards in positions 1–2 → swapped B57 (pos 2) with R65 (pos 6).  

**Unresolved Cases:**  
- The exact positions swapped (e.g., "rightmost" or "leftmost") may vary in untested scenarios. This rule explains the observed transitions in H06 but is not exhaustive.  

**Applicability:**  
- Use this rule for keys in the same instance (Q09) where card positions are split or grouped. Test unobserved configurations (e.g., K3 with split G cards) if needed.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance Q09

**Supported Rules:**
- **K1 (R) - SPLIT:** When the two red cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps **positions 1 ↔ 2** and **positions 3 ↔ 4**.  
  *Observed in step 3 of trajectory H07: [R6, R73, G97, B15] → [R73, R6, B15, G97].*

- **K2 (B) - SPLIT:** When the two blue cards are split, pressing K2 swaps **positions 1 ↔ 5**.  
  *Observed in steps 1 and 5 of H07: [G59, R6] → [R6, G59] and [R73, B53] → [B53, R73].*

**Unresolved Cases:**
- **K3 (G) - SPLIT:** Pressing K3 when green cards are split yields inconsistent outcomes:  
  - *Step 2 of H07:* Swapped **positions 2 ↔ 4** ([R73, G97] → [G97, R73]).  
  - *Step 4 of H07:* Swapped **positions 3 ↔ 4** and **positions 5 ↔ 6** ([G97, B15, G59, B53] → [B15, G59, B53, G97]).  
  *No consistent rule established for K3 in SPLIT cases.*  

**Applicability:**  
- Rules for **K1** and **K2** apply reliably when their respective colors are split.  
- **K3** requires further testing to resolve conflicting outcomes.  

**Unruled-Out Possibilities:**  
- K3’s SPLIT rule might depend on the specific positions of the green cards (e.g., left/right within the split halves), but this remains untested.  

**Trajectory Evidence:**  
- H07 steps 1–5 confirm K1 and K2 rules, but K3’s behavior is inconclusive.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance Q09

**Observed Rules (Based on Trajectory H08):**

1. **K1 (Red - R):**
   - **BOTH_RIGHT (Reds in positions 4–6):** Swaps the two red cards and shifts them leftward. Example: `[R14, R93]` (positions 4–5) → `[R93, R14]` (positions 3–4) after pressing K1.
   - **SPLIT (One red in left, one in right):** Moves the right red (position 4) to the front (position 1). Example: `[R14]` (position 3) and `[R93]` (position 4) → `[R93]` (position 1) after pressing K1.

2. **K2 (Blue - B):**
   - **BOTH_LEFT (Blues in positions 1–3):** Moves the rightmost blue card to the end (position 6). Example: `[B93]` (position 2) → `[B93]` (position 6) after pressing K2.
   - **SPLIT (One blue in left, one in right):** Moves the left blue card to position 5. Example: `[B68]` (position 1) → `[B68]` (position 5) after pressing K2.
   - **BOTH_RIGHT (Blues in positions 4–6):** No visible change. Example: `[B68, B93]` (positions 5–6) remain unchanged after pressing K2.

3. **K3 (Green - G):**
   - **BOTH_LEFT (Greens in positions 1–3):** Shifts both greens right by one position. Example: `[G54, G22]` (positions 1–2) → `[G54, G22]` (positions 2–3) after pressing K3.

**Unresolved Cases:**
- The rules for K2 when both blues are in the right (BOTH_RIGHT) and for K3 when greens are split (one in left, one in right) are **untested** in this trajectory.
- The observed effects for K1 and K2 are **specific to this trajectory** and may not generalize without further evidence.

**Applicability:**
- Use the above rules for the observed cases in H08. Avoid assuming universal applicability; test other scenarios to confirm.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance Q09

**Key Actions and Observed Effects:**

1. **K1 (Red):**  
   - When both Red cards are in the **right half** (positions 4–6), pressing K1 results in **splitting** the Red cards (one to the left half, one to the right).  
   - *Evidence:* Trajectory H09, Step 1: Initial Red cards at positions 4 and 6 → After K1, Red cards at positions 3 and 5.  
   - *Untested Cases:* Effects when Red cards are in the left half or split.  

2. **K2 (Blue):**  
   - When both Blue cards are in the **left half** (positions 1–3), pressing K2 results in **splitting** them (one to the left, one to the right).  
   - When Blue cards are **split**, pressing K2 moves the **left Blue card** to the right half.  
   - *Evidence:* Trajectory H09, Steps 2–3: Both Blue in left → split after K2; split Blue → left Blue moved to right after K2.  
   - *Untested Cases:* Effects when Blue cards are both in the right half.  

3. **K3 (Green):**  
   - When both Green cards are in the **left half**, pressing K3 **splits** them (one to the left, one to the right).  
   - When Green cards are **split**, pressing K3 **reunites** them in the left half.  
   - *Evidence:* Trajectory H09, Steps 4–5: Both Green in left → split after K3; split Green → reunited in left after K3.  
   - *Untested Cases:* Effects when Green cards are both in the right half.  

**Applicability:**  
- The observed rules apply to the tested configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key.  
- Unconfirmed cases (e.g., K1 with split Red cards, K2 with both Blue in the right) require further testing.  

**Unresolved Cases:**  
- No evidence exists for K1 when Red cards are split or in the left half.  
- No evidence exists for K2 when Blue cards are both in the right half.  
- No evidence exists for K3 when Green cards are both in the right half.  

**Conclusion:**  
Use the above rules for the tested configurations, but avoid assuming universal behavior for untested cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance Q09

**Key Actions and Observed Effects:**

- **K1 (Red Inspection):**  
  - **BOTH_LEFT (both reds in positions 1–3):** Pressing K1 swaps the two red cards and moves the green card from position 6 to position 3.  
    *Evidence:* Step 3 of H10: Before `[B16, R47, R32, B48, G88, G31]` → After `[B16, R47, G31, B48, G88, R32]`.  
  - **BOTH_RIGHT (both reds in positions 4–6):** Pressing K1 swaps the two red cards and moves the green card from position 1 to position 6.  
    *Evidence:* Step 1 of H10: Before `[G31, B16, B48, R32, R47, G88]` → After `[B16, B48, R32, R47, G88, G31]`.  

- **K2 (Blue Inspection):**  
  - **SPLIT (one blue in positions 1–3, one in 4–6):** Pressing K2 swaps the blue card in the left half with the green card in the right half.  
    *Evidence:* Step 4 of H10: Before `[B16, R47, G31, B48, G88, R32]` → After `[G88, R47, G31, B48, B16, R32]`.  

- **K3 (Green Inspection):**  
  - **BOTH_RIGHT (both greens in positions 4–6):** The effect is **untested** in this trajectory. No consistent rule can be inferred from the observed step (Step 2 of H10: `[B16, B48, R32, R47, G88, G31]` → `[B16, R47, R32, B48, G88, G31]`).  

**Unresolved Cases:**  
- K3’s effect when greens are in the right half remains unconfirmed.  
- No evidence for K3’s behavior in other configurations (e.g., BOTH_LEFT or SPLIT).  

**Applicability:**  
- Use K1 to manipulate reds based on their half (BOTH_LEFT/BOTH_RIGHT).  
- Use K2 to swap blue and green cards when blue is split.  
- Avoid assuming K3’s behavior without further testing.  

**Trajectory Cited:** H10 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q09

**Observed Rules:**
- When **K2 (B)** is pressed and the two **blue** cards are **SPLIT** (one in positions 1–3, one in 4–6), the card in the **second half** is moved to the **front** of the queue.  
  - Example: In trajectory **H11**, before step 2, blue cards were at positions 2 (B70) and 5 (B21). After pressing **K2**, **B21** (position 5) moved to position 1, while **B70** shifted to position 2.  

**Unresolved Cases:**
- The behavior of **K1 (R)** and **K3 (G)** when their colors are **SPLIT** remains **untested** in this trajectory.  
  - For **K1**, the action in step 1 (moving **G87** to front) does not align with a clear rule tied to **R** cards.  
  - For **K3**, the action in step 3 (moving **G69** to position 4 and **G87** to 6) lacks a consistent pattern.  

**Applicability:**
- The **K2 (B)** rule applies **only when blue cards are SPLIT**. Other cases (BOTH_LEFT, BOTH_RIGHT) are **untested**.  
- No rules for **K1** or **K3** are confirmed due to insufficient evidence.  

**Caveats:**
- The trajectory **did not reach the goal**, but individual steps may still follow correct rules (e.g., K2’s action in step 2).  
- A single example cannot establish an **always** or **never** rule for **K1** or **K3**.  

**Trajectory ID:** H11  
**Observations:** K2’s SPLIT behavior confirmed; K1/K3 rules untested.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q09

**Observed Rule for K3 (Green):**  
When the two Green cards are in **SPLIT** (one in positions 1–3, one in 4–6), pressing **K3** swaps the right Green card (in positions 4–6) with the card immediately to its left (position 3). This was confirmed in the final step of trajectory H12, where Green cards at positions 3 and 4 were swapped to achieve the goal.  

**Applicability:**  
- **SPLIT** case for Green cards (one in left half, one in right half).  
- **Unconfirmed** behavior for other cases (e.g., **BOTH_LEFT** or **BOTH_RIGHT** for Green).  

**Unresolved Cases:**  
- The effect of K3 when both Green cards are in the **BOTH_LEFT** or **BOTH_RIGHT** positions remains untested in this trajectory.  
- The initial K1 press (for Red) was not repeated, so its behavior is unexplored.  

**Evidence from Trajectory H12:**  
- In the final step, pressing K3 on a SPLIT Green pair (positions 3 and 4) resulted in a swap, achieving the goal.  
- Earlier K3 presses on SPLIT Green pairs (positions 1 and 5, then 1 and 4) showed inconsistent movement patterns, suggesting the rule may depend on the exact positions.  

**Conclusion:**  
Use **K3** when Green cards are in **SPLIT** to swap the right Green card with its immediate left neighbor. Avoid assuming this rule applies to other configurations without further testing.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance Q09

**Key Actions and Observed Effects:**

- **K1 (Red Inspection):**  
  When both red cards are in the **right half** (positions 4–6), pressing K1 swaps the **first three cards** with the **last three cards**, but with a **rotation**.  
  - *Example (Trajectory H13, Step 1):*  
    Initial: `["G23","B47","B8","R48","R68","G89"]`  
    After K1: `["B47","B8","R48","R68","G89","G23"]`  
    *Observation:* The first three cards (`G23`, `B47`, `B8`) move to the end, and the last three (`R48`, `R68`, `G89`) shift left, with `G23` ending in position 6.  

- **K2 (Blue Inspection):**  
  - **BOTH_LEFT (blues in positions 1–2):**  
    Pressing K2 swaps **position 2 with 3** and **position 3 with 4**.  
    - *Example (Trajectory H13, Step 2):*  
      Initial: `["B47","B8","R48","R68","G89","G23"]`  
      After K2: `["B47","R48","R68","G89","G23","B8"]`  
      *Observation:* `B8` (pos 2) → `R48` (pos 3), `R48` (pos 3) → `R68` (pos 4), `R68` (pos 4) → `G89` (pos 5).  

  - **SPLIT (blues in positions 1 and 6):**  
    Pressing K2 swaps **position 1 with 5**.  
    - *Example (Trajectory H13, Step 4):*  
      Initial: `["B47","G89","R68","R48","G23","B8"]`  
      After K2: `["G23","G89","R68","R48","B47","B8"]`  
      *Observation:* `B47` (pos 1) ↔ `G23` (pos 5).  

  - **BOTH_RIGHT (blues in positions 5–6):**  
    Pressing K2 rotates the **first three cards left** (pos 1 → 2 → 3 → 1).  
    - *Example (Trajectory H13, Step 5):*  
      Initial: `["G23","G89","R68","R48","B47","B8"]`  
      After K2: `["R68","G23","G89","R48","B47","B8"]`  
      *Observation:* `G23` (pos 1) → pos 2, `G89` (pos 2) → pos 3, `R68` (pos 3) → pos 1.  

- **K3 (Green Inspection):**  
  When both green cards are in the **right half** (positions 4–5), pressing K3 swaps **position 2 with 4**.  
  - *Example (Trajectory H13, Step 3):*  
    Initial: `["B47","R48","R68","G89","G23","B8"]`  
    After K3: `["B47","G89","R68","R48","G23","B8"]`  
    *Observation:* `R48` (pos 2) ↔ `G89` (pos 4).  

**Unresolved Cases:**  
- K1's behavior when red cards are **split** or in the **left half** is untested.  
- K3's behavior when greens are **split** or in the **left half** is untested.  
- K2's behavior when blues are **split** (other than position 1 and 6) is untested.  

**Applicability:**  
Use the above rules when the inspection color's cards are in the specified halves (BOTH_LEFT, SPLIT, BOTH_RIGHT). For untested cases, avoid assumptions and treat as unknown.  

**Trajectory Evidence:**  
- Trajectory H13 confirms K1 (BOTH_RIGHT), K2 (BOTH_LEFT, SPLIT, BOTH_RIGHT), and K3 (BOTH_RIGHT) effects.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance Q09

**Observed Rules:**

1. **K1 (R):**  
   - *When both R cards are in the right half (positions 4–6), pressing K1 swaps their positions and moves the rightmost R to the end of the queue.*  
   - **Evidence:**  
     - Step 2: `[R22, R63]` (positions 4,6) → `[R22, R63]` swapped to positions 3,5, with `R63` moved to 6 (end).  
     - Step 6: `[R63, R22]` (positions 5,6) → `[R63, R22]` swapped to positions 4,5, with `R22` moved to 6 (end).  

2. **K2 (B):**  
   - *When the two B cards are split (one in the left half, one in the right), pressing K2 moves the left B to the right half.*  
   - **Evidence:**  
     - Step 3: `[B72]` (position 1, left) → moved to position 5 (right).  
   - **Unresolved Case:**  
     - Step 5: `[B39]` (position 3, left) and `[B72]` (position 4, right). Pressing K2 left the B cards unchanged. This contradicts the rule unless the left B must be in positions 1–2 for the rule to apply.  

3. **K3 (G):**  
   - *When the two G cards are split, pressing K3 moves the left G to the middle of the right half and the right G to the end.*  
   - **Evidence:**  
     - Step 1: `[G94]` (position 1, left) → moved to position 3 (middle of right half), `[G5]` (position 4, right) → moved to position 6 (end).  
     - Step 4: `[G5]` (position 2, left) → moved to position 3 (middle of right half), `[G94]` (position 6, right) → moved to position 5 (end).  

**Unconfirmed Possibilities:**  
- The rule for **K2** may depend on the left B’s position (e.g., only applies if the left B is in positions 1–2).  
- The rule for **K3** may involve swapping the left G with the card in the right G’s original position before moving the right G to the end.  

**Applicability:**  
- These rules apply to the observed cases but require further testing for edge cases (e.g., K2 with left B in position 3, K3 with Gs in non-middle-right positions).  

**Trajectory Cited:** H14 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance Q09

**Key Actions and Observed Effects:**

- **K1 (Red):**
  - **Split (one red in left half, one in right):**  
    Move the right red card to position 1 and the left red card to position 3.  
    *Evidence:* Step 4 (before: R43 at position 2, R16 at 4 → after: R16 at 1, R43 at 3).
  - **Both in left half:**  
    Move the second red card (non-first in the left half) to the end of the queue.  
    *Evidence:* Step 6 (before: R16 at 1, R43 at 3 → after: R43 moved to 6).

- **K3 (Green):**
  - **Split (one green in left, one in right):**  
    Move the left green card to position 6 (end of right half) and the right green card to position 3 (start of left half).  
    *Evidence:* Step 3 (before: G57 at 3, G30 at 4 → after: G57 at 6, G30 at 3).
  - **Both in right half:**  
    Move the first green card (position 4) to position 2 (start of left half).  
    *Evidence:* Step 5 (before: G30 at 4, G57 at 6 → after: G30 at 2).

- **K2 (Blue):**
  - **Both in left half:**  
    Move the second blue card (non-first in the left half) to the end of the queue.  
    *Evidence:* Step 2 (before: B23 at 1, B32 at 2 → after: B32 moved to 6).  
    *Note:* Step 1 (B23 at 1, B32 at 3) shows B32 moved to 2, which may be an intermediate step or exception, but the rule aligns with the later step.

**Unresolved Cases:**  
- The exact behavior of K2 when both blue cards are in the left half (e.g., positions 1 and 3) is not fully confirmed. Step 1’s outcome (B32 moved to 2) could be a transitional effect or require further testing.  
- No evidence exists for K2 when cards are split or both in the right half.  

**Applicability:**  
This skill applies to the observed cases in trajectory H15. Untested scenarios (e.g., K2 with split or right-half blue cards) remain unresolved and require additional data to confirm.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q09

**Supported Rules:**

- **K1 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K1 swaps the third and sixth cards.  
  *Evidence*: In step 7, initial queue `[R46, R89, G14, B60, B82, G16]` → after K1: `[R46, R89, G16, B60, B82, G14]` (G14 and G16 swapped positions 3 and 6).  

- **K3 (G) - BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 swaps the first card with the leftmost green card and moves the second green card to position 4.  
  *Evidence*: In step 1, initial queue `[R89, G14, G16, R46, B82, B60]` → after K3: `[B82, R89, G14, G16, R46, B60]` (R89 moved to position 2, G14 to 3, G16 to 4).  

- **K2 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K2 moves the left blue card to position 5.  
  *Evidence*: In step 5, initial queue `[B82, G14, R46, B60, R89, G16]` → after K2: `[R89, G14, R46, B60, B82, G16]` (B82 moved from 1 to 5).  

**Unresolved Cases:**

- **K1 (R) - SPLIT**: The effect of pressing K1 when red cards are split (e.g., step 2) is not yet confirmed to be consistent.  
- **K3 (G) - SPLIT**: The observed swap in step 3 (G14 to 3, R89 to 6) may not generalize without further examples.  
- **K2 (B) - BOTH_RIGHT**: The effect in step 6 (R cards moved left) is untested for other configurations.  

**Untested Possibilities:**  
- Whether K1’s BOTH_LEFT rule applies to other splits or configurations.  
- Whether K3’s SPLIT rule involves swapping the right green card with the card in position 3.  

**Note:** This skill is provisional. Single examples do not confirm universal rules. Further testing is required for untested cases.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance Q09

**Supported Rules:**

- **K3 (G) - Split Case:**  
  When both G cards are split (one in positions 1–3, one in 4–6), pressing **K3** moves the left G to the end of the queue (position 6) and the right G to position 4.  
  *(Observed in H17 Step 1: G50 [pos3] → pos6, G92 [pos5] → pos4.)*

- **K2 (B) - Split Case:**  
  When both B cards are split (one in positions 1–3, one in 4–6), pressing **K2** moves the right B to the front (position 1).  
  *(Observed in H17 Step 2: B76 [pos5] → pos1.)*

- **K2 (B) - Both Left Case:**  
  When both B cards are in positions 1–3, pressing **K2** moves the rightmost B to the end of the queue (position 6).  
  *(Observed in H17 Step 4: B57 [pos2] → pos6.)*  
  *(Note: Step 3 shows conflicting behavior [B57 [pos3] → pos2], but this may be an untested edge case or a deviation.)*

**Unresolved Cases:**

- **K2 (B) - Both Left Case:**  
  The movement of the right B when both are on the left is partially supported (Step 4: move to end), but Step 3 shows an alternative behavior (move leftward). Further data is needed to confirm consistency.

- **K1 (R) - Split Case:**  
  Only one observation exists (H17 Step 5: R65 [pos3] → pos4, R13 [pos5] unchanged). No general rule can be inferred from this single step.

- **K2 (B) - Both Right Case:**  
  No observations exist for when both B cards are in positions 4–6. The effect of pressing **K2** in this scenario remains untested.

**Application:**  
Use the above rules for K3 (split G cards) and K2 (split B cards or both-left B cards). Avoid assuming K2 behavior in untested cases (e.g., both-right B cards). For K1, no actionable rule is supported yet.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Key Press Rearrangement Rules (Instance Q09)

**Observed Rules:**
1. **K1 (R):**
   - **BOTH_LEFT** (R cards in positions 1–3): Swap the rightmost R (position 3) with the last card (position 6).
   - **SPLIT** (R cards in positions 3 and 5): Swap the left R (position 3) with position 1, and the right R (position 5) with position 4.

2. **K3 (G):**
   - **BOTH_RIGHT** (G cards in positions 4–6): Swap the first G (position 4) with position 2.

3. **K2 (B):**
   - **BOTH_LEFT** (B cards in positions 1–3): Swap the second B (position 3) with position 4.

**Applicability:**
- These rules apply to the configurations observed in trajectory **H18**, which successfully reached the goal. For example, the final K1 press in **H18** used the **SPLIT** rule to complete the target queue.

**Unresolved Cases:**
- No evidence is provided for **K1** in **BOTH_RIGHT** or **SPLIT** scenarios beyond the final step, or for **K2** and **K3** in **SPLIT** or **BOTH_LEFT** cases. Alternative explanations (e.g., different swap targets) remain possible without additional data.

**Trajectory Evidence:**
- **H18** confirms the rules for **K1 (BOTH_LEFT/SPLIT)**, **K3 (BOTH_RIGHT)**, and **K2 (BOTH_LEFT)**.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance Q09

**Supported Rules:**

- **K1 (R):**
  - **BOTH_LEFT:** Rotate the first three cards left once.  
    *Observed in step 2 (H19):* Before `[R79, G28, R37]` → After `[R79, G28, G49]` (R37 moved to position 6).  
  - **BOTH_RIGHT:** Move both R cards left by one position.  
    *Observed in step 7 (H19):* Before `[R79, R37]` (positions 5–6) → After `[R79, R37]` (positions 4–5).  
  - **SPLIT:** Move the left R card to position 3.  
    *Observed in step 5 (H19):* Before `[R79]` (position 2) → After `[R79]` (position 3).  

- **K2 (B):**
  - **BOTH_RIGHT:** Rotate the first three cards left once.  
    *Observed in step 1 (H19):* Before `[G28, R37, R79]` → After `[R79, G28, R37]`.  
  - **SPLIT:** Swap the two B cards.  
    *Observed in step 4 (H19):* Before `[B79]` (position 1) and `[B49]` (position 5) → After `[B49]` (position 1) and `[B79]` (position 5).  

- **K3 (G):**
  - **SPLIT:** Move the right G card to position 3 and the left G card to position 4.  
    *Observed in step 3 (H19):* Before `[G28]` (position 2) and `[G49]` (position 6) → After `[G28]` (position 3) and `[G49]` (position 4).  

**Unresolved Cases:**  
- **K3 (G):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** are untested.  
- **K1 (R):** Effects for **SPLIT** beyond moving the left R to position 3 are untested.  

**Applicability:**  
Apply the above rules based on the inspection color's card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT) before each key press. Use trajectory H19 as evidence for supported rules.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance Q09

**Supported Rules:**
- **K1 (Red):** When the two red cards are **split** (one in positions 1–3, one in 4–6), pressing **K1** swaps **positions 1 and 4**.  
  - *Evidence:* Trajectory H20, steps 3 and 4.  
- **K2 (Blue):** When the two blue cards are both in the **right half** (positions 4–6), pressing **K2** swaps **positions 1 and 2** of the left half.  
  - *Evidence:* Trajectory H20, steps 1 and 2.  

**Unresolved Cases:**
- **K3 (Green):** The effect of pressing **K3** when the two green cards are **split** (as in step 5 of H20) is **untested**. The observed rearrangement ([G59, B15, R73, G97, R6, B53] → [G59, B15, G97, R6, B53, R73]) does not align with a clear rule (e.g., swapping positions 3 and 4, or 3 and 6).  
- **Other Conditions:** No evidence rules out alternative effects for K1, K2, or K3 under different configurations (e.g., K1 with both red cards in the left/right, or K3 with both green cards in the left/right).  

**Applicability:**  
- Apply the tested rules (K1 split, K2 right) to match the goal state.  
- Avoid assuming K3’s split behavior without further data.  

**Trajectory Cited:** H20.
</trajectory_skill>