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