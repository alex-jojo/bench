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