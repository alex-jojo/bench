<trajectory_skill id="H02">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (inspects B):**  
  - **BOTH_LEFT** (both B cards in positions 1–3): Apply the permutation `[4,1,2,3,5,6]` (i.e., new positions: `original[4], original[1], original[2], original[3], original[5], original[6]`).  
    *Evidence from step 3 and step 5 of trajectory H02.*

- **K2 (inspects R):**  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Apply the permutation `[5,1,2,3,4,6]` (i.e., new positions: `original[5], original[1], original[2], original[3], original[4], original[6]`).  
    *Evidence from step 1 of trajectory H02.*

- **K3 (inspects G):**  
  - **SPLIT** (G cards in positions 1–3 and 4–6): Swap positions 3 and 6.  
    *Evidence from step 2 and step 6 of trajectory H02.*

**Unresolved Cases:**  
- **K1** has only one observed SPLIT case (step 4 of H02), which may involve moving the right B card to position 3. No data for **BOTH_RIGHT**.  
- **K2** has no observed **BOTH_LEFT** or **BOTH_RIGHT** cases.  
- **K3** has no observed **BOTH_LEFT** or **BOTH_RIGHT** cases.  

**Trajectory Cited:** H02.  
**Observation:** The rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT) are supported by the trajectory. Other branches remain untested.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B) - SPLIT:**  
   When both B cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps the left B (position 3) with position 5 and the right B (position 6) with position 6 (no change).  
   - *Evidence:* Trajectory H03, step 1: B24 (pos 3) → pos 6; B8 (pos 6) → pos 5.  

2. **K3 (G) - BOTH_LEFT:**  
   When both G cards are in positions 1–3, pressing K3 moves the second G (pos 2) to position 6 and swaps the first G (pos 1) with the second G (pos 2).  
   - *Evidence:* Trajectory H03, step 2: G59 (pos 1) → pos 6; G79 (pos 2) → pos 1.  

3. **K2 (R) - BOTH_LEFT:**  
   When both R cards are in positions 1–3, pressing K2 swaps the first card (pos 1) with the fifth card (pos 5).  
   - *Evidence:* Trajectory H03, step 3: G79 (pos 1) → pos 5; B24 (pos 5) → pos 1.  

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT, K1/BOTH_RIGHT, K2/BOTH_RIGHT, or K3/BOTH_RIGHT.  
- No data on how keys behave when their inspected color is not in the queue (though the problem states each color occurs twice).  

**Applicability:**  
These rules apply to the observed branches in H03. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (Blue inspection):**  
  - **When branch is SPLIT** (one blue in first half, one in second):  
    Rearrange the queue using the order `[1, 2, 4, 5, 6, 3]`.  
    *Observed in step H05-2 (before: [G40, G72, B75, B87, R22, R81] → after: [G40, G72, B87, R22, R81, B75]).*

- **K2 (Red inspection):**  
  - **When branch is BOTH_RIGHT** (both reds in second half):  
    Rearrange using `[1, 3, 4, 5, 6, 2]`.  
    *Observed in step H05-3 (before: [G40, G72, B87, R22, R81, B75] → after: [G40, B87, R22, R81, B75, G72]).*  
  - **When branch is SPLIT** (one red in first half, one in second):  
    Rearrange using `[5, 1, 2, 3, 4, 6]`.  
    *Observed in step H05-4 (before: [G40, B87, R22, R81, B75, G72] → after: [B75, G40, B87, R22, R81, G72]).*

- **K3 (Green inspection):**  
  - **When branch is BOTH_LEFT** (both greens in first half):  
    Rearrange using `[2, 3, 4, 5, 6, 1]`.  
    *Observed in step H05-1 (before: [R81, G40, G72, B75, B87, R22] → after: [G40, G72, B75, B87, R22, R81]).*

**Unresolved Cases:**  
- **K1:** No evidence for `BOTH_LEFT` or `BOTH_RIGHT` branches.  
- **K2:** No evidence for `BOTH_LEFT` branch.  
- **K3:** No evidence for `SPLIT` or `BOTH_RIGHT` branches.  

**Applicability:**  
These rules apply only to the observed branches in trajectory H05. Other cases require further testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When both blue cards are in **BOTH_RIGHT**, apply the permutation `[1, 4, 3, 2, 5, 6]`.  
  *Evidence*: Trajectory H11, Step 1: Initial state `["R68","R35","G83","B36","G46","B99"]` → After K1: `["R68","B36","G83","R35","G46","B99"]`.

- **K2 (R)**:  
  - **BOTH_LEFT**: Apply `[5, 2, 3, 4, 1, 6]`.  
    *Evidence*: Trajectory H11, Step 4: Before `["R35","G46","R68","B36","G83","B99"]` → After K2: `["G83","G46","R68","B36","R35","B99"]`.  
  - **SPLIT**: Apply `[5, 1, 2, 3, 4, 6]`.  
    *Evidence*: Trajectory H11, Steps 5–6: Multiple transitions confirm this rule when red cards are split between left and right halves.

**Unresolved Cases:**
- **K1 (B)**: No observations for **BOTH_LEFT** or **SPLIT** branches.  
- **K2 (R)**: No evidence for **BOTH_RIGHT** (both red cards in positions 4–6).  
- **K3 (G)**: No key presses recorded in the trajectory.  

**Application**: Use the supported rules for K1 and K2 when their respective color pairs are in the observed branches. Avoid assumptions for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two B cards are *SPLIT* (one in positions 1–3, one in 4–6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
  - Observed in **H16** steps 1 and 4.  
- **K2 (R)**:  
  - **BOTH_LEFT** (both R cards in positions 1–3): Rule `[5, 2, 3, 4, 1, 6]` (observed in H16 step 2).  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Rule `[5, 1, 2, 3, 4, 6]` (observed in H16 step 3).  

**Unresolved Cases:**  
- No evidence for **K1** with **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** with **BOTH_RIGHT**.  

**Observations:**  
- The trajectory confirms the rules for K1 (SPLIT) and K2 (BOTH_LEFT/SPLIT).  
- Failed to reach the goal within the budget, but individual steps align with the derived rules.  

**Action Plan:**  
Use the above rules for K1 and K2 in future tasks. Test unobserved branches (e.g., K1 with BOTH_LEFT) to refine the skill.
</trajectory_skill>