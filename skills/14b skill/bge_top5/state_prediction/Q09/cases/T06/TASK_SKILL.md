<trajectory_skill id="H01">


### Provisional Skill for Instance Q09

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch**  
   - When both red cards are in positions 1–3 and 4–6 (split), pressing **K1** swaps their positions:  
     - The **right red card** moves to **position 1**, and the **left red card** moves to **position 3**.  
   - *Evidence*: Trajectory H01, Step 1: Red cards at positions 2 (R27) and 4 (R61) → After K1, R61 (originally 4) moves to 1, R27 (originally 2) moves to 3.

2. **K2 (Blue) - SPLIT Branch**  
   - When both blue cards are split (one in 1–3, one in 4–6), pressing **K2** rotates the **left half** (positions 1–3) by moving the **third element** to position 1 and shifting others right.  
   - *Evidence*: Trajectory H01, Step 2: Blue cards at positions 3 (B81) and 6 (B87) → After K2, left half becomes [R27, R61, G99] (original positions 3, 1, 2).

3. **K3 (Green) - SPLIT Branch**  
   - When both green cards are split (one in 1–3, one in 4–6), pressing **K3** moves the **left green card** to position 4 and the **right green card** to position 6, **swapping their order**.  
   - *Evidence*: Trajectory H01, Step 3: Green cards at positions 3 (G99) and 5 (G39) → After K3, G39 (originally 5) moves to 4, G99 (originally 3) moves to 6.

4. **K3 (Green) - BOTH_RIGHT Branch**  
   - When both green cards are in positions 4–6, pressing **K3** swaps **positions 2 and 4**.  
   - *Evidence*: Trajectory H01, Step 4: Green cards at positions 4 (G39) and 6 (G99) → After K3, position 2 (R61) swaps with position 4 (G39).

**Unresolved Cases:**  
- No evidence for **K1** or **K2** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  
- Only one example for **K3** in **BOTH_RIGHT**; further testing needed to confirm the swap rule.  
- The goal state was not reached, so the full sequence of rules required to achieve it remains unverified.  

**Applicability:**  
Use these rules when the inspection color and branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) match the observed conditions. Avoid assuming rules not explicitly supported by the trajectory.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q09

**Supported Rules:**

- **K3 (G):**
  - **SPLIT**: When one G is in positions 1–3 and the other in 4–6, move the left G to position 5 and the right G to position 6.  
    *Observed in H04 step 1: G64 (pos 3) → pos 5, G86 (pos 6) → pos 6.*
  - **BOTH_RIGHT**: When both Gs are in positions 4–6, move them to positions 2 and 4.  
    *Observed in H04 step 3: G86 (pos 4), G64 (pos 5) → pos 2 and 4.*
  - **BOTH_LEFT**: When both Gs are in positions 1–3, move them to positions 3 and 4.  
    *Observed in H04 step 6: G64 (pos 2), G86 (pos 3) → pos 3 and 4.*

- **K2 (B):**
  - **BOTH_LEFT**: When both Bs are in positions 1–3, move the second B to position 6.  
    *Observed in H04 step 2: B42 (pos 2) → pos 6.*
  - **SPLIT**: When one B is in positions 1–3 and the other in 4–6, move the left B to position 5.  
    *Observed in H04 step 4: B90 (pos 1) → pos 5.*

**Unresolved Cases:**
- **K2 (BOTH_RIGHT)**: No consistent rule established. In H04 step 5, pressing K2 with Bs in positions 5–6 resulted in swapping elements 1–2 with positions 3–4 (G64, G86 → R69, G64), but Bs remained in positions 5–6. This suggests a possible rule for K2 (BOTH_RIGHT) is to swap the first two elements with positions 3–4, but further evidence is needed to confirm.

**Applicability:**  
Apply the supported rules for K3 and K2 (BOTH_LEFT/SPLIT) based on the positions of their respective colors. For K2 (BOTH_RIGHT), avoid assuming a rule until more data is available.  

**Evidence:**  
- H04 steps 1, 3, 6 (K3 rules).  
- H04 steps 2, 4 (K2 rules).  
- H04 step 5 (K2 unresolved case).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_RIGHT**: Left-rotate the queue by 1 (positions `[2,3,4,5,6,1]`).  
    *Evidence: Step 1 of H10 (before: [G31,B16,B48,R32,R47,G88] → after: [B16,B48,R32,R47,G88,G31]).*
  - **BOTH_LEFT**: Swap positions 3 and 6.  
    *Evidence: Step 3 of H10 (before: [B16,R47,R32,B48,G88,G31] → after: [B16,R47,G31,B48,G88,R32]).*
  - **SPLIT**: Unobserved; rule unknown.

- **K2 (Blue):**
  - **SPLIT**: Swap positions 1 and 5.  
    *Evidence: Step 4 of H10 (before: [B16,R47,G31,B48,G88,R32] → after: [G88,R47,G31,B48,B16,R32]).*
  - **BOTH_LEFT/BOTH_RIGHT**: Unobserved; rule unknown.

- **K3 (Green):**
  - **BOTH_RIGHT**: Swap positions 2 and 4.  
    *Evidence: Step 2 of H10 (before: [B16,B48,R32,R47,G88,G31] → after: [B16,R47,R32,B48,G88,G31]).*
  - **BOTH_LEFT/SPLIT**: Unobserved; rule unknown.

**Unresolved Cases:**  
No evidence exists for K1's SPLIT, K2's BOTH_LEFT/BOTH_RIGHT, or K3's BOTH_LEFT/SPLIT. These remain untested and could vary.  

**Applicability:**  
Use the above rules for their respective branches. If a key's branch is untested, avoid assuming its effect.  

**Trajectory Context:**  
Trajectory H10 confirms the rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_RIGHT). The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red)**  
  - **BOTH_LEFT**: Swap positions 3 and 6.  
    *(Observed in step 7: G14 and G16 swapped positions 3 and 6.)*  
  - **SPLIT**: Move the left Red card (positions 1–3) to position 3.  
    *(Observed in step 2: R89 moved from position 2 to 3.)*  
  - **BOTH_RIGHT**: Move Red cards from positions 4 and 6 to positions 3 and 5.  
    *(Observed in step 4: R46 and R89 moved from positions 4 and 6 to 3 and 5.)*  

- **K2 (Blue)**  
  - **SPLIT**: Move the left Blue card (positions 1–3) to position 5.  
    *(Observed in step 5: B82 moved from position 1 to 5.)*  
  - **BOTH_RIGHT**: Swap positions 1 and 2.  
    *(Observed in step 6: R89 and R46 swapped positions 1 and 2.)*  
    *(Note: Step 8 contradicts this, suggesting possible variability or missing data.)*  

- **K3 (Green)**  
  - **BOTH_LEFT**: Swap positions 1 and 5, and move Green cards to positions 3 and 4.  
    *(Observed in step 1: B82 moved to position 1, G14 and G16 moved to 3 and 4.)*  
  - **SPLIT**: Move the right Green card (positions 4–6) to position 3, and swap the third element with the sixth.  
    *(Observed in step 3: G14 moved to position 3, R89 moved to position 6.)*  

**Unresolved Cases:**  
- The effect of **K2 (Blue)** with **BOTH_RIGHT** is inconsistent (step 6 vs. step 8). Further data is needed to confirm the rule.  
- **K3 (Green)** with **BOTH_RIGHT** is not observed in this trajectory.  

**Trajectory Evidence:**  
- Trajectory H16 confirms the above rules for K1, K2 (SPLIT), and K3 (BOTH_LEFT/SPLIT).  
- The terminal reward of 0 indicates the goal was not reached, but individual steps align with the inferred rules.  

**Application:**  
Use the above rules to predict queue rearrangements for future tasks in this instance. Verify **K2 (BOTH_RIGHT)** with additional observations.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q09

**Supported Rules:**
- **K2 (B):**
  - **BOTH_RIGHT:** Rotate the first three positions left by one (e.g., `1→2→3→1`).
    - Observed in step 1: `["G28","R37","R79",...]` → `["R79","G28","R37",...]`.
  - **SPLIT:** Swap positions 1 and 5 (e.g., `B49` and `B79` in step 4).

- **K1 (R):**
  - **BOTH_LEFT:** Swap positions 3 and 6 (e.g., `R37` and `G49` in step 2).
  - **BOTH_RIGHT:** Rotate the first three positions left by one and swap positions 4 and 5 (e.g., step 7: `["G49","B49","G28",...]` → `["B49","G28","B79","R37",...]`).

- **K3 (G):**
  - **SPLIT:** Rotate positions 3–6 left by one (e.g., step 6: `["R79","G28","G49",...]` → `["G28","B79","R37","R79",...]`).

**Unresolved Cases:**
- **K1 (R):** The **SPLIT** case (step 5) shows inconsistent behavior. The first three positions shift (`["B49","R79","G28",...]` → `["G49","B49","R79",...]`), but the exact rule (e.g., rotation or swap) is not fully confirmed. Further data would clarify this.

**Applicability:**
- These rules apply to the observed trajectory `H19`, where the goal was reached via these actions. Unconfirmed rules (e.g., K1 SPLIT) require additional testing.
</trajectory_skill>