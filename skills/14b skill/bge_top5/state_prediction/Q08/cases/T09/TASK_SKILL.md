<trajectory_skill id="H03">


### Skill: Key Press Rearrangement Rules for Q08

**Supported Rules:**
1. **K1 (G):**
   - **BOTH_RIGHT:** When both G cards are in positions 4–6, the G cards are swapped to positions 1 and 5 (e.g., H03 Step 1: G60→1, G7→5).
   - **BOTH_LEFT:** No observable change (e.g., H03 Step 7: G cards in positions 1–2, K1 press leaves queue unchanged).
   - **SPLIT:** No change (e.g., H03 Step 4: G cards in positions 2 and 6, K1 press leaves them unchanged).

2. **K3 (B):**
   - **SPLIT:** Move the right B to position 1 and the left B to position 3 (e.g., H03 Step 2: B90→1, B56→3).
   - **BOTH_LEFT:** Swap G cards at positions 2 and 6 (e.g., H03 Step 3: G60→6, G7→2).
   - **BOTH_RIGHT:** Swap G cards at positions 2 and 6 (e.g., H03 Step 5: G7→1, G60→2).

3. **K2 (R):**
   - **BOTH_RIGHT:** Swap R cards at positions 5 and 3 (e.g., H03 Step 8: R11→3, R44→6).

**Unresolved Cases:**
- K3's **BOTH_RIGHT** behavior is not tested in this trajectory.
- K2's **SPLIT** and **BOTH_LEFT** behaviors are untested.
- No evidence for K1's **SPLIT** behavior beyond inaction.

**Observations from H03:**
- K1 affects G cards only in **BOTH_RIGHT** cases.
- K3 alters B positions in **SPLIT** and **BOTH_LEFT** cases, indirectly affecting G cards.
- K2 swaps R cards in **BOTH_RIGHT** but requires further testing for other branches.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance Q08

**Supported Rules:**
- **K3 (Blue) with SPLIT**: When both blue cards are split (one in positions 1–3, one in 4–6), pressing K3 moves the **last card** (position 6) to the front, then shifts the rest right by one.  
  - *Evidence*: Trajectory H06, steps 1–3 (K3 presses).  
  - *Example*:  
    `["B96","G74","G93","B38","R93","R7"]` → `["R7","B96","G74","G93","B38","R93"]` (step 1).  

- **K2 (Red) with BOTH_LEFT**: When both red cards are in positions 1–3, pressing K2 moves the **fourth card** (position 4) to the front, then shifts the first three cards to positions 2–4.  
  - *Evidence*: Trajectory H06, step 4 (K2 press).  
  - *Example*:  
    `["B38","R93","R7","B96","G74","G93"]` → `["B96","B38","R93","R7","G74","G93"]`.  

**Unresolved Cases:**  
- No evidence for K1 (Green) or other branches (e.g., BOTH_RIGHT for K3/K2).  
- No confirmation that these rules apply universally (single example does not prove "always").  

**Applicability:**  
- Use K3 to shift the last card to front when blue cards are split.  
- Use K2 to move position 4 to front when both red cards are in the first half.  

**Caveat:**  
- The observed steps did not reach the goal (reward 0), suggesting additional steps or keys may be required.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Key Press Rearrangement Rules for Q08

**Confirmed Rules:**
1. **K1 (Green):**  
   - **When SPLIT (one green card in positions 1–3, one in 4–6):** Swap positions **1 ↔ 4**.  
   - *Evidence:* Trajectory H07, step 1: Initial state `[B30, G58, B73, G77, R64, R63]` → After K1: `[G77, G58, B73, B30, R64, R63]`.  

2. **K3 (Blue):**  
   - **When BOTH_RIGHT (both blue cards in positions 4–6):** Rotate the first three positions **left once** (positions 1→2→3→1).  
   - *Evidence:* Trajectory H07, step 3: `[R63, G77, G58, B73, B30, R64]` → After K3: `[G58, R63, G77, B73, B30, R64]`.  

3. **K2 (Red):**  
   - **When BOTH_RIGHT (both red cards in positions 4–6):** Swap positions **3 ↔ 5**.  
   - *Evidence:* Trajectory H07, step 4: `[G58, R63, G77, B73, B30, R64]` → After K2: `[G58, G77, R64, B30, B73, R63]`.  

**Unresolved Cases:**  
- K1 behavior for **BOTH_LEFT** or **BOTH_RIGHT** (green cards in same half).  
- K3 behavior for **BOTH_LEFT** (blue cards in first half) or **SPLIT** (blue cards in different halves).  
- K2 behavior for **SPLIT** (red cards in different halves) or **BOTH_LEFT** (red cards in first half).  

**Observations:**  
- The terminal reward of 0 indicates the goal was not reached within the budget.  
- Intermediate steps (e.g., K3 in step 2) show untested cases where the rule is unclear.  

**Action:** Use the confirmed rules for K1 (SPLIT), K3 (BOTH_RIGHT), and K2 (BOTH_RIGHT) in future tasks. Further data is needed to resolve other branches.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q08

**Supported Rules:**
1. **K1 (G) - BOTH_RIGHT:** When both green cards are in positions 4–6, rotate the first five positions **left by one**.  
   - Observed in steps 2 and 3 of trajectory H08.  
   - Example: Before `[R93, B96, R7, B38, G93, G74]` → After `[G93, R93, B96, R7, B38, G74]`.

2. **K3 (B) - BOTH_LEFT:** When both blue cards are in positions 1–3, **swap positions 2 and 6**.  
   - Observed in step 1 of trajectory H08.  
   - Example: Before `[B96, G74, B38, G93, R93, R7]` → After `[B96, R7, B38, G93, R93, G74]`.

3. **K2 (R) - SPLIT:** When red cards are split (one in 1–3, one in 4–6), **move the left red to position 6 and the right red to position 3**.  
   - Observed in step 4 of trajectory H08.  
   - Example: Before `[G93, R93, B96, R7, B38, G74]` → After `[G93, B96, R7, B38, G74, R93]`.

**Unresolved Cases:**  
- No evidence for K1 (G) when cards are **SPLIT** or **BOTH_LEFT**.  
- No evidence for K2 (R) when cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for K3 (B) when cards are **SPLIT** or **BOTH_RIGHT**.  

**Trajectory Reference:** H08 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q08

**Supported Rules:**
- **K2 (R) - BOTH_LEFT:** Swaps positions 1 ↔ 3 and 2 ↔ 4.  
  *Observed in step 1 of trajectory H19: [R33, B55, R20, B70, G15, G78] → [B70, R33, B55, R20, G15, G78].*
- **K3 (B) - BOTH_LEFT:** Swaps positions 2 ↔ 6.  
  *Observed in step 2 of trajectory H19: [B70, R33, B55, R20, G15, G78] → [B70, G78, B55, R20, G15, R33].*
- **K2 (R) - BOTH_RIGHT:** Swaps positions 3 ↔ 5.  
  *Observed in step 3 of trajectory H19: [B70, G78, B55, R20, G15, R33] → [B70, G78, G15, R20, B55, R33].*
- **K1 (G) - BOTH_LEFT:** Rotates positions 3–6 left by one.  
  *Observed in step 4 of trajectory H19: [B70, G78, G15, R20, B55, R33] → [B70, G78, R20, B55, R33, G15].*

**Unresolved Cases:**  
- No observations for K1 (G) with SPLIT or BOTH_RIGHT.  
- No observations for K3 (B) with SPLIT or BOTH_RIGHT.  
- No observations for K2 (R) with SPLIT.  

**Applicability:**  
These rules apply only to the observed branches (BOTH_LEFT, BOTH_RIGHT) in trajectory H19. Other cases require further testing.
</trajectory_skill>