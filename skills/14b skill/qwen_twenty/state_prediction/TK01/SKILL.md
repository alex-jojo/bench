<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, apply `[+1, 0, +1, 0]` (e.g., steps 1 and 4).
- **V2 (B-C):** When **B > C (HIGH)**, apply `[0, +1, 0, +1]` (e.g., steps 2 and 5).
- **V3 (C-D):** When **C < D (LOW)**, apply `[-1, 0, -1, +1]` (e.g., steps 3 and 6).

**Applicability:**
- These rules are confirmed by the trajectory's steps (e.g., H01 steps 1–6). Each valve’s effect is consistent with its assigned comparison case and observed deltas.

**Unresolved Cases:**
- No evidence for **EQUAL** or **LOW/HIGH** cases for V1/V2 or other scenarios for V3. Alternative explanations (e.g., different deltas for EQUAL) remain possible but untested here. 

**Note:** A single trajectory cannot establish universal rules; these are provisional based on observed transitions.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Established Rules:**

1. **V1 (A-B Valve):**
   - **EQUAL (A == B):** `[0, +1, 0, 0]`  
     *(Observed in step 1: [8,8,7,2] → [8,9,7,2])*  
   - **HIGH (A > B):** `[+1, 0, +1, 0]`  
     *(Observed in steps 4 and 6: [10,9,9,2] → [11,9,10,2] and [11,8,11,1] → [12,8,12,1])*  

2. **V3 (C-D Valve):**  
   - **HIGH (C > D):** `[+1, 0, +1, 0]`  
     *(Observed in steps 2 and 3: [8,9,7,2] → [9,9,8,2] and [9,9,8,2] → [10,9,9,2])*  

3. **V2 (B-C Valve):**  
   - **LOW (B < C):** `[0, -1, +1, -1]`  
     *(Observed in step 5: [11,9,10,2] → [11,8,11,1])*  

**Unresolved Cases:**  
- No evidence for V1 when A < B (LOW), V2 when B == C (EQUAL) or B > C (HIGH), or V3 when C == D (EQUAL) or C < D (LOW).  
- All changes apply to all four tanks simultaneously, even if the valve only affects two tanks (e.g., V1’s delta affects A and C).  

**Conclusion:**  
Use the observed rules for the tested cases. Avoid assuming behavior for untested scenarios (e.g., V1’s LOW case).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**  
1. **V2 (B-C) EQUAL** → `[0, 0, +1, 0]`  
   - Observed in step 1: B=6, C=6 → C increases by 1.  
2. **V3 (C-D) HIGH** → `[+1, 0, +1, 0]`  
   - Observed in steps 2 and 5: C > D → A and C increase by 1.  
3. **V1 (A-B) EQUAL** → `[0, +1, 0, 0]`  
   - Observed in step 3: A=6, B=6 → B increases by 1.  
4. **V2 (B-C) LOW** → `[0, -1, +1, -1]`  
   - Observed in step 4: B=7 < C=8 → B decreases, C increases, D decreases.  
5. **V1 (A-B) HIGH** → `[+1, 0, +1, 0]`  
   - Observed in step 6: A=7 > B=6 → A and C increase by 1.  

**Unresolved Cases:**  
- **V1 (A-B) LOW**, **V2 (B-C) HIGH**, and **V3 (C-D) EQUAL/LOW** are untested in this trajectory. No evidence rules them out.  

**Applicability:**  
- Rules apply only when the specified valve is opened and the comparison matches the observed case. Other scenarios remain uncertain.  

**Evidence:**  
- Trajectory H03 confirms the listed rules but does not validate or invalidate other cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Established Rules:**
1. **V1 (A-B Valve):**  
   - **HIGH (A > B):** Increases A and C by 1, leaves B and D unchanged.  
     *Observed in steps 1 and 5 (before: [8,5,...] and [8,4,...] → after: [9,5,...] and [9,4,...]).*

2. **V3 (C-D Valve):**  
   - **EQUAL (C = D):** Increases D by 1, leaves others unchanged.  
     *Observed in steps 2 and 6 (before: [9,5,10,10] and [9,4,11,11] → after: [9,5,10,11] and [9,4,11,12]).*  
   - **LOW (C < D):** Decreases C by 1, increases D by 1; B remains unchanged.  
     *Observed in step 3 (before: [9,5,10,11] → after: [8,5,9,12]).*

3. **V2 (B-C Valve):**  
   - **LOW (B < C):** Decreases B by 1, increases C by 1; A and D unchanged.  
     *Observed in step 4 (before: [8,5,9,12] → after: [8,4,10,11]).*

**Unresolved Cases:**  
- **V1:** No observations for EQUAL (A = B) or LOW (A < B).  
- **V2:** No observations for HIGH (B > C) or EQUAL (B = C).  
- **V3:** No observations for HIGH (C > D).  

**Evidence Constraints:**  
- The observed rules are consistent with the trajectory’s transitions but cannot be generalized beyond the tested comparison cases.  
- Unobserved cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in HIGH) remain **untested** and are not ruled out by the current data.  

**Applicability:**  
Use the established rules for their respective comparison cases. For untested scenarios, avoid assumptions unless further evidence is available.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H05:**

1. **V1 (A-B):**  
   - **EQUAL (A = B):** B increases by 1 (`[0, +1, 0, 0]`).  
   - *Untested:* HIGH (A > B) or LOW (A < B) cases.  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** C increases by 1 (`[0, 0, +1, 0]`).  
   - **LOW (B < C):** B decreases by 1, C increases by 1, D decreases by 1 (`[0, -1, +1, -1]`).  
   - *Untested:* HIGH (B > C) case.  

3. **V3 (C-D):**  
   - **HIGH (C > D):** A and C increase by 1 (`[+1, 0, +1, 0]`).  
   - *Untested:* EQUAL (C = D) or LOW (C < D) cases.  

**Observations:**  
- Trajectory H05 confirms the above rules via consistent changes in states.  
- Unresolved cases (e.g., V1 with HIGH/LOW, V2 with HIGH, V3 with EQUAL/LOW) remain untested and require further evidence.  

**Note:** A single trajectory cannot establish universal rules; alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Trajectory H06

**Supported Rules:**  
- **V1 (A-B):**  
  - **EQUAL** (A = B): `[0, +1, 0, 0]` (e.g., step 3: A=3, B=3 → B increases by 1).  
  - **LOW** (A < B): `[-1, +1, 0, 0]` (e.g., step 5: A=3, B=4 → A decreases by 1, B increases by 1).  

- **V2 (B-C):**  
  - **EQUAL** (B = C): `[0, 0, +1, 0]` (e.g., step 1: B=3, C=3 → C increases by 1).  

- **V3 (C-D):**  
  - **EQUAL** (C = D): `[0, 0, 0, +1]` (e.g., step 2: C=4, D=4 → D increases by 1).  
  - **LOW** (C < D): `[0, 0, -1, +1]` (e.g., step 6: C=4, D=5 → C decreases by 1, D increases by 1).  

**Applicability:**  
These rules apply to the observed comparison cases in **trajectory H06**. For example, V1’s EQUAL and LOW cases, V2’s EQUAL, and V3’s EQUAL and LOW cases were tested here.  

**Unresolved Cases:**  
- **V1 (A-B):** No evidence for **HIGH** (A > B) case.  
- **V2 (B-C):** No evidence for **HIGH** (B > C) or **LOW** (B < C) cases.  
- **V3 (C-D):** No evidence for **HIGH** (C > D) case.  

**Observations:**  
- All changes align with the trajectory’s steps and final goal achievement (reward=1).  
- Negative levels are clamped to zero (e.g., step 6: A=2 → 1 after V3 action).  

**Citation:**  
Trajectory **H06** establishes these rules for the tested cases. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects from Trajectory H07

**Established Rules:**
1. **V1 (A-B)**:
   - **EQUAL (A = B)**: `[0, +1, 0, 0]` (e.g., step 2: B increases by 1).
   - **LOW (A < B)**: `[-1, +1, 0, 0]` (e.g., steps 4 and 6: A decreases by 1, B increases by 1).

2. **V2 (B-C)**:
   - **EQUAL (B = C)**: `[0, 0, +1, 0]` (e.g., steps 1 and 3: C increases by 1).

3. **V3 (C-D)**:
   - **HIGH (C > D)**: `[+1, 0, +1, 0]` (e.g., step 5: A and C increase by 1).

**Unresolved Cases:**
- **V1 (A-B)** in **HIGH (A > B)**: No observed data.
- **V2 (B-C)** in **HIGH (B > C)** or **LOW (B < C)**: No observed data.
- **V3 (C-D)** in **EQUAL (C = D)** or **LOW (C < D)**: No observed data.

**Observations from H07**:
- The trajectory confirms the effects of V1 (EQUAL/LOW), V2 (EQUAL), and V3 (HIGH) but does not test other comparison cases for these valves.
- The failure to reach the goal (`reward: 0`) does not invalidate the inferred rules, as individual steps were executed correctly.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Operation Rules from Trajectory H08

**Observed Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Increase A and C by 1.  
    *Evidence:* Step 5 (before [2,0,5,5] → after [3,0,6,5]).  
- **V2 (B-C):**  
  - **EQUAL (B = C):** Increase C by 1.  
    *Evidence:* Step 2 (before [2,2,2,7] → after [2,2,3,7]).  
  - **LOW (B < C):** Decrease B by 1, increase C by 1, decrease D by 1.  
    *Evidence:* Steps 3–4 (before [2,2,3,7] → [2,1,4,6] and [2,1,4,6] → [2,0,5,5]).  
- **V3 (C-D):**  
  - **LOW (C < D):** Decrease A and C by 1, increase D by 1.  
    *Evidence:* Step 1 (before [3,2,3,6] → after [2,2,2,7]).  
  - **HIGH (C > D):** Increase A and C by 1.  
    *Evidence:* Step 6 (before [3,0,6,5] → after [4,0,7,5]).  

**Unresolved Cases:**  
- V1's **EQUAL (A = B)** and **LOW (A < B)** cases are untested.  
- V2's **HIGH (B > C)** case is untested.  
- V3's **EQUAL (C = D)** case is untested.  

**Conclusion:**  
The trajectory confirms the rules for the tested comparison cases. Other cases remain unverified and require further observations.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[0, +1, 0, 0]` (e.g., step 2: B increases by 1).
  - **LOW (A < B):** `[-1, +1, -1, 0]` (e.g., step 3: A-1, B+1, C-1).
- **V2 (B-C):**
  - **HIGH (B > C):** `[0, +1, 0, +1]` (e.g., steps 4 and 6: B+1, D+1).
- **V3 (C-D):**
  - **EQUAL (C=D):** `[0, 0, 0, +1]` (e.g., step 1: D+1).
  - **LOW (C < D):** `[0, 0, -1, +1]` (e.g., step 5: C-1, D+1).

**Untested Possibilities:**
- V1 in **HIGH (A > B)** or V2/V3 in **EQUAL/LOW** cases not observed in this trajectory.  
- No evidence for other combinations (e.g., V2 when B=C, V3 when C>D).

**Applicability:**  
These rules apply to the observed cases in trajectory H09. Unobserved scenarios (e.g., V1 HIGH) remain unconfirmed.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A & B):**
   - **EQUAL (A = B):** `[0, +1, 0, 0]` (e.g., Step 2: B increases by 1).
   - **LOW (A < B):** `[-1, +1, -1, 0]` (e.g., Step 3: A decreases, B increases, C decreases).

2. **V2 (B & C):**
   - **HIGH (B > C):** `[0, +1, 0, +1]` (e.g., Steps 5–6: B and D increase by 1).

3. **V3 (C & D):**
   - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., Step 1: D increases by 1).
   - **LOW (C < D):** `[-1, 0, -1, +1]` (e.g., Step 4: C decreases, D increases).

**Unresolved Cases:**
- **V1 HIGH (A > B):** No evidence; behavior unknown.
- **V2 EQUAL/LOW (B = C or B < C):** No evidence; behavior unknown.
- **V3 HIGH (C > D):** No evidence; behavior unknown.

**Evidence Basis:**
- Trajectory H10 confirms the deltas above for observed comparison cases.
- Other scenarios (e.g., V1 HIGH) remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules from Trajectory H11

**Supported Rules (from observed comparisons and changes):**  
- **V1 (A-B):**  
  - *EQUAL (A = B)* → `[0, +1, 0, 0]` (e.g., step 2).  
  - *LOW (A < B)* → `[-1, +1, -1, 0]` (e.g., step 3).  

- **V2 (B-C):**  
  - *HIGH (B > C)* → `[0, +1, 0, +1]` (steps 4–5).  

- **V3 (C-D):**  
  - *EQUAL (C = D)* → `[0, 0, 0, +1]` (step 1).  
  - *LOW (C < D)* → `[-1, 0, -1, +1]` (step 6).  

**Unresolved Cases (not tested in this trajectory):**  
- V1 when **HIGH (A > B)**.  
- V2 when **EQUAL (B = C)** or **LOW (B < C)**.  
- V3 when **HIGH (C > D)**.  

**Observations from Trajectory H11:**  
- Each valve action applied the expected delta vector for its tested comparison case.  
- The goal `[1,6,0,7]` was not reached (reward = 0), but intermediate steps aligned with the inferred rules.  

**Note:** This skill applies only to the tested comparison cases in H11. Other scenarios (e.g., V2 on EQUAL/LOW or V3 on HIGH) require further evidence.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Behavior Based on Trajectory H12

**Supported Rules:**
- **V1 (A-B):** When A < B (LOW), the change vector is **[-1, +1, -1, 0]**.  
  - Example: Step 3 and 4 (A=2→1, B=5→6, C=9→8, D=8→8).  

- **V2 (B-C):**  
  - **LOW (B < C):** Change vector **[0, -1, +1, -1]**.  
    - Example: Step 2 (B=6→5, C=8→9, D=9→8).  
  - **EQUAL (B = C):** Change vector **[0, 0, +1, 0]**.  
    - Example: Step 5 (C=7→8).  

- **V3 (C-D):** When C = D (EQUAL), change vector **[0, 0, 0, +1]**.  
  - Example: Step 1 and 6 (D=8→9).  

**Unresolved Cases:**  
- **V1 (HIGH, EQUAL):** No observed data (e.g., A > B or A = B).  
- **V2 (HIGH):** No observed data (B > C).  
- **V3 (HIGH, LOW):** No observed data (C > D or C < D).  

**Observations from H12:**  
- V1's LOW case affects C (unlike other valves, which only modify their assigned tanks).  
- V2's LOW case reduces D, suggesting indirect effects on non-assigned tanks.  
- V3's EQUAL case consistently increases D.  

**Caveat:** A single trajectory cannot confirm universal rules. For example, V1’s effect on C may be unique to this case. Further testing is needed for untested comparison cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Trajectory H13

**Supported Rules:**
1. **V1 (A-B valve):**  
   - When **A > B** (HIGH), apply delta `[+1, 0, +1, 0]`.  
   - Observed in steps: [9,5,4,7] → [9,6,4,9] (last step of H13).  

2. **V2 (B-C valve):**  
   - When **B > C** (HIGH), apply delta `[0, +1, 0, +1]`.  
   - Observed in steps: [8,4,3,6] → [8,5,3,7] (step 2) and [8,5,3,8] → [8,6,3,9] (step 5).  

3. **V3 (C-D valve):**  
   - When **C < D** (LOW), apply delta `[-1, 0, -1, +1]`.  
   - Observed in steps: [9,4,4,5] → [8,4,3,6] (step 1) and [9,5,4,7] → [8,5,3,8] (step 4).  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons (e.g., A = B, B = C, C = D) or **LOW** for V1/V2 or **HIGH** for V3.  
- No evidence for negative deltas (e.g., reducing A or B when HIGH).  

**Trajectory Evidence:**  
- **H13** confirms the above rules for the observed comparison cases.  
- Other scenarios (e.g., V1 when A < B, V3 when C > D) remain untested.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
1. **V2 (B & C) in HIGH case (B > C):**  
   - Delta: `[0, +1, 0, +1]`  
   - **Applicability:** When B > C, opening V2 increases B and D by 1.  
   - **Evidence:** Trajectory H14 steps 2–7 (e.g., `[8,10,6,11]` → `[8,11,6,12]`).

2. **V3 (C & D) in LOW case (C < D):**  
   - Delta: `[-1, 0, -1, +1]`  
   - **Applicability:** When C < D, opening V3 decreases A and C by 1, increases D by 1.  
   - **Evidence:** Trajectory H14 step 1 (`[9,10,7,10]` → `[8,10,6,11]`).

**Unresolved Cases:**  
- **V2 in EQUAL (B = C) or LOW (B < C):** No data in H14; effects unknown.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** Not tested in H14.  

**Note:** The observed deltas for V3 (e.g., A decreasing) seem unrelated to its assigned tanks (C & D), but they align with the trajectory data. Future testing is needed to validate or refine these rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, increases **A** and **C** by 1 each.  
  *Evidence:* Trajectory H15 steps 3 and 8 (before: [8,3,9,8] → [9,3,10,8]; before: [10,0,14,5] → [11,0,15,5]).
- **V2 (B-C):** When **B < C (LOW)**, decreases **B** by 1, increases **C** by 1, and decreases **D** by 1.  
  *Evidence:* Trajectory H15 steps 2, 4, 5, 7 (e.g., before: [8,4,8,9] → [8,3,9,8]; before: [9,3,10,8] → [9,2,11,7]).
- **V3 (C-D):**  
  - When **C = D (EQUAL)**, increases **D** by 1.  
    *Evidence:* Trajectory H15 step 1 (before: [8,4,8,8] → [8,4,8,9]).  
  - When **C > D (HIGH)**, increases **A** and **C** by 1 each.  
    *Evidence:* Trajectory H15 step 6 (before: [9,1,12,6] → [10,1,13,6]).

**Unresolved Cases:**  
- **V1** in EQUAL or LOW comparison.  
- **V2** in HIGH (B > C) or EQUAL (B = C) comparison.  
- **V3** in LOW (C < D) comparison.  

**Note:** The observed rules apply to the specific comparison cases and valve actions in H15. Other scenarios (e.g., V2 affecting D in HIGH/EQUAL cases) remain untested.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - **When A > B (HIGH):**  
     Apply delta `[+1, 0, +1, 0]` (A↑1, B=, C↑1, D=).  
     *Evidence:* Steps 1 and 3 of H16 (before: [8,5,10,9] → [9,5,11,9]; [9,4,12,8] → [10,4,13,8]).

2. **V2 (B-C Valve):**  
   - **When B < C (LOW):**  
     Apply delta `[0, -1, +1, -1]` (A=, B↓1, C↑1, D↓1).  
     *Evidence:* Steps 2 and 4 of H16 (before: [9,5,11,9] → [9,4,12,8]; [9,4,12,8] → [10,3,14,7]).

**Unresolved Cases:**  
- No data for V1 in EQUAL or LOW comparisons (A=B or A < B).  
- No data for V2 in EQUAL or HIGH comparisons (B=C or B > C).  
- No data for V3 (C-D Valve) in any comparison case.

**Applicability:**  
- The rules above apply **only** when the observed comparison cases (HIGH for V1, LOW for V2) occur.  
- Other scenarios (e.g., V1 with EQUAL or LOW, V2 with EQUAL or HIGH) remain untested and require further evidence.  

**Note:** This skill is derived from trajectory H16 and does not assume universal rules. Alternative explanations for untested cases are preserved.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):** When **A > B** (HIGH), the change vector is **[+1, 0, +1, 0]**.  
  *Evidence:* Trajectory H17 steps 2–4 (before [6,2,7,3] → [7,2,8,3] → [8,2,9,3] → [9,2,10,3]).  
- **V2 (B and C):** When **B < C** (LOW), the change vector is **[0, -1, +1, 0]**.  
  *Evidence:* Trajectory H17 steps 1 and 5 (before [6,3,6,4] → [6,2,7,3] and before [9,2,10,3] → [9,1,11,2]).

**Unresolved Cases:**  
- No observations for V1 in EQUAL or LOW cases (e.g., A = B or A < B).  
- No observations for V2 in HIGH or EQUAL cases (e.g., B > C or B = C).  

**Conclusion:** The rules above are confirmed by H17’s transitions. Other scenarios remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Trajectory H18

**Supported Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, increases **A by +1**.  
  *Evidence:* Steps 5 and 6 (before [6,4,10,0] → after [7,4,11,0] and [8,4,12,0]).

- **V2 (B-C):** When **B ≤ C (EQUAL or LOW)**, increases **C by +1**.  
  *Evidence:* Steps 1 (B=6=C=6), 3 (B=5 < C=9), and 4 (B=4 < C=10).

- **V3 (C-D):** When **C > D (HIGH)**, increases **A by +1 and C by +1**.  
  *Evidence:* Step 2 (C=7 > D=2 → after [6,6,8,2]).

**Unresolved Cases:**
- **V2 (B-C):** No observed behavior when **B > C (HIGH)**.  
- **V3 (C-D):** No observed behavior when **C ≤ D (EQUAL or LOW)**.  

**Applicability:**  
The rules apply to the observed comparison cases in H18. Untested scenarios (e.g., V2 on B > C, V3 on C ≤ D) remain unconfirmed and may require further data.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Observed Trajectory H19

**Established Rules:**
1. **V2 (B-C comparison):**
   - **EQUAL**: When B = C, opening V2 increases **C by +1** (observed in step 1: [8,7,7,7] → [8,7,8,7]).
   - **LOW**: When B < C, opening V2 decreases **B by -1**, increases **C by +1**, and decreases **D by -1** (observed in step 2: [8,7,8,7] → [8,6,9,6]).

2. **V3 (C-D comparison):**
   - **HIGH**: When C > D, opening V3 increases **A by +1** and **C by +1** (observed in steps 3, 6, and 7: e.g., [8,6,9,6] → [9,6,10,6]).

3. **V1 (A-B comparison):**
   - **HIGH**: When A > B, opening V1 increases **A by +1** and **C by +1** (observed in steps 5 and 7: e.g., [9,5,11,5] → [10,5,12,5]).

**Unresolved Cases:**
- **V2 (HIGH case)**: No observed instances where B > C during V2 operation.
- **V1 (EQUAL/LOW cases)**: No observed instances where A = B or A < B during V1 operation.
- **V3 (EQUAL/LOW cases)**: No observed instances where C = D or C < D during V3 operation.

**Applicability:**
- Rules are derived from **trajectory H19**, which shows consistent changes for the tested comparison cases.
- **Unconfirmed** behavior exists for untested cases (e.g., V2 HIGH, V1 EQUAL/LOW, V3 EQUAL/LOW). Alternative explanations (e.g., different delta vectors) remain possible without further evidence.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Trajectory H20

**Observed Rules:**
1. **V2 (B and C comparison):**  
   - **Case:** `B < C` (LOW)  
   - **Delta:** `[0, -1, +1, -1]`  
   - **Evidence:** Step 1 of H20: `[7,7,9,10]` → `[7,6,10,9]`  

2. **V3 (C and D comparison):**  
   - **Case:** `C > D` (HIGH)  
   - **Delta:** `[1, 0, +1, 0]`  
   - **Evidence:** Steps 2, 4, 5, 7, 8 of H20 (e.g., `[7,6,10,9]` → `[8,6,11,9]`)  

3. **V1 (A and B comparison):**  
   - **Case:** `A > B` (HIGH)  
   - **Delta:** `[+1, 0, +1, 0]`  
   - **Evidence:** Step 3 of H20: `[8,6,11,9]` → `[9,6,12,9]`  

**Unresolved Cases:**  
- **V1:** No data for `A == B` (EQUAL) or `A < B` (LOW).  
- **V2:** No data for `B == C` (EQUAL) or `B > C` (HIGH).  
- **V3:** No data for `C == D` (EQUAL) or `C < D` (LOW).  

**Conclusion:**  
The observed rules apply to the tested scenarios. Other cases remain untested and cannot be generalized from this trajectory.
</trajectory_skill>