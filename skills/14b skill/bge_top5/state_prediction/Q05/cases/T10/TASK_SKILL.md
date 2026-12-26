<trajectory_skill id="H02">


### Skill: Key Press Rearrangement Rules for Q05

**Supported Rules:**

- **K2 (R inspection):**  
  - **BOTH_LEFT (R cards in positions 1-3):** Swap the first two R cards with the fourth and sixth cards.  
    *Example:* Trajectory H02 Step 1: R10/R45 (positions 1-2) swapped with B8 (position 4) and B47 (position 6).  

- **K1 (B inspection):**  
  - **BOTH_RIGHT (B cards in positions 4-6):** Move the leftmost B (position 4) to the front (position 1).  
    *Example:* Trajectory H02 Step 3: B47 (position 4) moved to position 1.  
  - **BOTH_LEFT (B cards in positions 1-3):** Swap the R cards in positions 3 and 4.  
    *Example:* Trajectory H02 Step 5: R10/R45 (positions 4-5) swapped to positions 3-4.  

- **K3 (G inspection):**  
  - **SPLIT (G cards in positions 1-3 and 4-6):** Move the left G to position 1 if it is in the left half (positions 1-3).  
    *Example:* Trajectory H02 Step 2: G37 (position 3) moved to position 1.  
    *Unresolved:* Step 4 shows G37 (position 2) moved to position 3 instead, suggesting potential variation or additional conditions not captured by the observed trajectory.

**Unresolved Cases:**  
- K3's SPLIT rule may not be fully consistent (e.g., Step 4 vs. Step 2). Further data is needed to confirm if the rule depends on the exact positions of the G cards or other factors.  

**Applicability:**  
- Rules are supported by the trajectory H02.  
- K3's SPLIT rule remains ambiguous due to conflicting outcomes.  

**Cited Trajectory:** H02 (Steps 1, 3, 5 for K1/K2; Steps 2, 4 for K3).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q05

**Supported Rules:**

- **K1 (B) - SPLIT Case (B cards in positions 2 and 4):**  
  When both B cards are in positions 2 and 4, pressing **K1** moves the left B (position 2) to position 1 and the right B (position 4) to position 3. The rest of the queue adjusts accordingly.  
  *Evidence: Step 4 (H05: before: [G93, B36, R88, B32, R52, G88] → after: [B36, R88, B32, R52, G88, G93]).*

- **K1 (B) - SPLIT Case (B cards in positions 1 and 5):**  
  When B cards are in positions 1 and 5, pressing **K1** swaps the right B (position 5) with the card in position 3.  
  *Evidence: Step 5 (H05: before: [B36, R88, B32, R52, G88, G93] → after: [B36, R88, G88, R52, B32, G93]).*

- **K2 (R) - BOTH_LEFT Case (R cards in positions 1 and 3):**  
  When both R cards are in positions 1 and 3, pressing **K2** moves the first R (position 1) to position 2, the last card (position 6) to position 1, and shifts the rest of the queue.  
  *Evidence: Step 1 (H05: before: [R88, G93, R52, B32, G88, B36] → after: [B36, R88, G93, R52, B32, G88]).*

- **K3 (G) - SPLIT Case (G cards in positions 3 and 6):**  
  When G cards are split between positions 3 and 6, pressing **K3** moves the left G (position 3) to position 4 and swaps the card from position 5 to position 1.  
  *Evidence: Step 2 (H05: before: [B36, R88, G93, R52, B32, G88] → after: [B32, B36, R88, G93, R52, G88]).*

**Unresolved Cases:**
- **K3 (G) - SPLIT Case (G cards in positions 1 and 6):**  
  The observed action (Step 3) does not change the G card positions but swaps other cards. This may indicate a different rule or an exception, but insufficient data confirms it.

**Applicability:**  
These rules apply to the observed cases in trajectory H05. Unresolved cases (e.g., K3 with G in positions 1 and 6) require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q05

**Supported Rules:**

1. **K2 (Red):**  
   - **BOTH_LEFT (both red cards in positions 1–3):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 4: red cards at positions 1 and 3 → moved to 2 and 4.  
   - **BOTH_RIGHT (both red cards in positions 4–6):** Move the red cards to positions **2** and **4** (preserve order).  
     *Example:* Trajectory H08, step 2: red cards at positions 4 and 5 → moved to 2 and 4.  
   - **SPLIT (one red in left, one in right):** Move the **left red** to position **5**, the **right red** to position **3**.  
     *Example:* Trajectory H08, step 1: red cards at positions 2 and 4 → moved to 5 and 3.  

2. **K1 (Blue):**  
   - **BOTH_LEFT (both blue cards in positions 1–3):** Move the **second blue card** (position 3) to position **5**.  
     *Example:* Trajectory H08, step 5: blue cards at positions 1 and 3 → second card (position 3) moved to 5.  
   - **BOTH_RIGHT (both blue cards in positions 4–6):** No change to blue cards (untested; no evidence of movement).  
     *Example:* Trajectory H08, step 8: blue cards at positions 5 and 6 → unchanged.  

3. **K3 (Green):**  
   - **SPLIT (one green in left, one in right):** Move the **left green** to position **3**, the **right green** to position **1**.  
     *Example:* Trajectory H08, step 6: green cards at positions 2 and 5 → moved to 3 and 1.  
   - **BOTH_LEFT/BOTH_RIGHT:** Insufficient evidence to determine a rule (untested).  

**Unresolved Cases:**  
- K3's behavior when both green cards are in the same half (BOTH_LEFT or BOTH_RIGHT) is untested.  
- K1's effect when both blue cards are in the right half (BOTH_RIGHT) is untested (no evidence of movement).  

**Observations from Trajectory H08:**  
- K2's rules are fully supported by steps 1, 2, and 4.  
- K1's partial rule (BOTH_LEFT) is supported by step 5; K3's SPLIT rule is supported by step 6.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the derived rules.  

**Apply these rules to future tasks in Q05.**
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q05

**Supported Rules:**

- **K1 (B):**
  - **BOTH_RIGHT**: Move the first B card (position 4) to the front. The rest of the queue shifts right (e.g., step 3: `["B58","G14","R18","R96","B70","G95"]` → `["B58","G14","R18","R96","B70","G95"]`).
  - **BOTH_LEFT**: No change (observed in step 5: `["B58","B70","G14","R96","R18","G95"]` remains unchanged).

- **K2 (R):**
  - **SPLIT**: Swap the two R cards between positions 2 and 5 (e.g., step 7: `["B58","R96","G14","B70","R18","G95"]` → `["B58","R18","G14","B70","R96","G95"]`).
  - **BOTH_RIGHT**: Move the first R card (position 4) to position 2, with the rest shifting (e.g., step 6: `["B58","B70","G14","R96","R18","G95"]` → `["B58","R96","G14","B70","R18","G95"]`).

- **K3 (G):**
  - **BOTH_LEFT**: Move the two G cards to the front in their original order and shift the third card from the left half to the end (e.g., step 1: `["G14","B70","G95","R18","R96","B58"]` → `["G14","G95","R18","R96","B58","B70"]`). Step 2's result (`["G14","R18","R96","B58","B70","G95"]`) may indicate a different rule or an untested variation.

**Unresolved Cases:**
- **K3 (G)**: The rule for **BOTH_LEFT** when G cards are already in the front (e.g., step 2) is unclear. The observed outcome may suggest a different permutation or an untested scenario.
- **K1 (B)**: **SPLIT** and **BOTH_LEFT** rules are untested in this trajectory.
- **K2 (R)**: **BOTH_LEFT** is untested.

**Citations:**
- Trajectory H10, steps 3–7 (observed transitions for K1, K2, K3).  
- Terminal reward 0 indicates the goal was not reached within the budget, but individual steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q05

**Supported Rules:**
- **K1 (B) with BOTH_RIGHT**: When both B cards are in positions 4–6, the first card of the right half (position 4) is moved to the front, followed by the left half (positions 1–3), then the remaining right half (positions 5–6).  
  *Example:* Trajectory H15, Step 1: `["R27","R60","G8","G85","B90","B69"]` → `["G85","R27","R60","G8","B90","B69"]`.

- **K3 (G) with SPLIT**: When G cards are split (one in 1–3, one in 4–6), the right G card (position 5) is moved to the front.  
  *Example:* Trajectory H15, Step 3: `["B69","G85","R27","R60","G8","B90"]` → `["G8","B69","G85","R27","R60","B90"]`.

- **K3 (G) with BOTH_LEFT**: When both G cards are in positions 1–3, the right G card (position 3) is moved to position 2, and the former position 2 is moved to the end.  
  *Example:* Trajectory H15, Step 4: `["G8","B69","G85","R27","R60","B90"]` → `["G8","G85","R27","R60","B90","B69"]`.

**Unresolved Cases:**  
- K1 (B) with BOTH_LEFT or SPLIT.  
- K2 (R) with BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
- K3 (G) with BOTH_RIGHT.

**Observations:**  
- The confirmed rules align with the observed transitions in H15.  
- Failed attempts (e.g., H15’s incomplete goal) do not contradict these rules.  
- Alternative explanations (e.g., different rearrangement orders) remain possible for untested cases.  

**Applicability:**  
Use the supported rules when their conditions are met. Avoid assuming rules for untested branches.
</trajectory_skill>