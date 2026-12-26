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