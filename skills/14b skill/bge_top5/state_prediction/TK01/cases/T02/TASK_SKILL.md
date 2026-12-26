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