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