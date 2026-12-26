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

<trajectory_skill id="H12">


### Skill for Instance Q09

**Supported Rules:**  
1. **K1 (Red) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K1 swaps the second red card (position 3) with the blue card in position 4.  
   - *Evidence*: Trajectory H12, Step 1:  
     - **Before**: `["G99","R27","R61","B81","G39","B87"]`  
     - **After**: `["G99","R27","B87","B81","G39","R61"]`  
     - Red cards (R27, R61) in positions 2–3 → R61 (position 3) swapped with B81 (position 4).  

2. **K3 (Green) - SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K3 swaps the right green card with the card in position 5.  
   - *Evidence*: Trajectory H12, Step 2:  
     - **Before**: `["G99","R27","B87","B81","G39","R61"]`  
     - **After**: `["G99","R27","B81","G39","R61","B87"]`  
     - Green cards (G99 in 1, G39 in 5) → G39 (position 5) swapped with B81 (position 4).  

3. **K3 (Green) - BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 moves the second green card (position 3) to position 4 and shifts others left.  
   - *Evidence*: Trajectory H12, Step 4:  
     - **Before**: `["G99","R27","G39","R61","B87","B81"]`  
     - **After**: `["B87","G99","R27","G39","R61","B81"]`  
     - Green cards (G99 in 1, G39 in 3) → G39 (position 3) moves to position 4.  

**Applicability**:  
- Use K1 to resolve red card positions when both are in the left half.  
- Use K3 iteratively to adjust green cards based on their split/clustered state.  

**Unresolved Cases**:  
- No evidence for **K3 - BOTH_RIGHT** or **K2 (Blue)** rules in this trajectory.  
- No observed failure cases to rule out alternative permutations for K3 branches.  

**Trajectory ID**: H12.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q09

**Supported Rules:**

1. **K1 (R) - Split (positions 3 and 5):**  
   - Move the **left R card (position 3)** to **position 4**.  
   - The **right R card (position 5)** remains in place.  
   - *Observed in step 5 of trajectory H17.*

2. **K2 (B) - Split (positions 3 and 5):**  
   - Move the **right B card (position 5)** to **position 1**.  
   - The **left B card (position 3)** remains in place.  
   - *Observed in step 2 of trajectory H17.*

3. **K3 (G) - Split (positions 3 and 5):**  
   - Move the **left G card (position 3)** to **position 4**.  
   - Move the **right G card (position 5)** to **position 6**.  
   - *Observed in step 1 of trajectory H17.*

---

**Unresolved Cases:**

- **K2 (B) - BOTH_LEFT (positions 1 and 3 or 1 and 2):**  
  - In step 3 of H17, pressing K2 with B cards at positions 1 and 3 moved the second B (position 3) to position 2.  
  - In step 4 of H17, pressing K2 with B cards at positions 1 and 2 moved the second B (position 2) to position 6.  
  - **Contradiction:** The same key/branch yields inconsistent results. Further evidence is needed to resolve this ambiguity.

- **K1 (R) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

- **K2 (B) - BOTH_RIGHT:**  
  - Not tested in this trajectory.

- **K3 (G) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

---

**Action Plan:**  
- Prioritize **K1 (R)** and **K3 (G)** actions when cards are **split** (SPLIT branch).  
- For **K2 (B)**, use with caution when cards are **BOTH_LEFT** (inconsistent outcomes observed).  
- Avoid assuming rules for untested branches (e.g., K2 BOTH_RIGHT, K1/BOTH_LEFT).  

**Trajectory Evidence:**  
- Trajectory H17 (steps 1–5) confirms rules for K1/SPLIT, K2/SPLIT, K3/SPLIT.  
- Contradictory outcomes in K2/BOTH_LEFT (steps 3–4) indicate unresolved behavior.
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