<trajectory_skill id="H06">


```markdown
### Skill: Valve Action Rules from Observed Trajectory H06

**Supported Rules:**
1. **V1 (A-B pair):** When A < B (LOW), opening V1 increases A by 1, leaving others unchanged (`[+1, 0, 0, 0]`).  
   - Observed in step 3: Before [8,9,12,9] → After [9,9,12,9].

2. **V2 (B-C pair):** When B < C (LOW), opening V2 decreases A by 1, increases B and D by 1, leaves C unchanged (`[-1, +1, 0, +1]`).  
   - Observed in steps 1 and 4: Before [9,8,11,8] → After [8,9,11,9], and Before [9,9,12,9] → After [8,10,12,10].

3. **V3 (C-D pair):** When C > D (HIGH), opening V3 increases C by 1, leaving others unchanged (`[0, 0, +1, 0]`).  
   - Observed in steps 2 and 5: Before [8,9,11,9] → After [8,9,12,9], and Before [8,10,12,10] → After [8,10,13,10].

**Unresolved Cases:**
- **V1:** No evidence for EQUAL (A=B) or HIGH (A>B) cases.  
- **V2:** No evidence for EQUAL (B=C) or HIGH (B>C) cases.  
- **V3:** No evidence for EQUAL (C=D) or LOW (C<D) cases.  

**Applicability:**  
The observed rules apply to the specific comparison cases in the trajectory. Unobserved cases remain untested and cannot be ruled out. This skill supports using the derived deltas for the tested conditions but avoids generalizing beyond them.
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules from Observed Trajectory H08

**Supported Rules:**
1. **V1 (A-B):** When A is **LOW** (A < B), apply delta `[+1, 0, 0, 0]` (A increases by 1, others unchanged).  
   - Observed in step 4: `[6,8,11,9]` → `[7,8,11,9]`.

2. **V2 (B-C):** When B is **LOW** (B < C), apply delta `[-1, +1, 0, +1]` (A decreases by 1, B increases by 1, D increases by 1).  
   - Observed in steps 1, 3, 5: e.g., `[8,6,10,7]` → `[7,7,10,8]`.

3. **V3 (C-D):** When C is **HIGH** (C > D), apply delta `[0, 0, +1, 0]` (C increases by 1, others unchanged).  
   - Observed in step 2: `[7,7,10,8]` → `[7,7,11,8]`.

**Unresolved Cases:**
- No evidence for V1 when A is **HIGH** or **EQUAL** to B.
- No evidence for V2 when B is **HIGH** or **EQUAL** to C.
- No evidence for V3 when C is **LOW** or **EQUAL** to D.

**Applicability:**  
These rules apply to the observed comparison cases in H08. Other cases remain untested and require further data. The trajectory successfully reached the goal using these rules, confirming their validity for the observed conditions.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Observed Trajectory H09

**Observed Rules for Valve Actions:**

1. **V1 (A-B comparison):**
   - **EQUAL (A = B):**  
     Apply delta `[+1, 0, 0, -1]` (e.g., step 1: [4,4,5,3] → [5,4,5,2]).
   - **HIGH (A > B):**  
     Apply delta `[-1, 0, -1, +1]` (e.g., step 3: [5,4,6,2] → [4,4,5,3]).
   - **LOW (A < B):**  
     Apply delta `[+1, 0, 0, 0]` (e.g., step 7: [2,6,6,5] → [3,6,6,5]).

2. **V2 (B-C comparison):**
   - **LOW (B < C):**  
     Apply delta `[-1, +1, 0, +1]` (e.g., step 4: [4,4,5,3] → [3,5,5,4]; step 6: [3,5,6,4] → [2,6,6,5]).

3. **V3 (C-D comparison):**
   - **HIGH (C > D):**  
     Apply delta `[0, 0, +1, 0]` (e.g., step 2: [5,4,5,2] → [5,4,6,2]; step 8: [3,6,6,5] → [3,6,7,5]).

**Unresolved Cases:**  
- **V2** (B-C): No evidence for **EQUAL** or **HIGH** cases.  
- **V3** (C-D): No evidence for **EQUAL** or **LOW** cases.  
- **V1** (A-B): All three cases (HIGH, EQUAL, LOW) are confirmed by trajectory H09.

**Application:**  
Use the observed delta vectors when the valve's assigned tanks match the comparison case. Unobserved cases (e.g., V2 in EQUAL/HIGH) remain untested and should not be assumed.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules from Observed Trajectory

**Observed Rules (from trajectory H11):**
1. **V3 (C-D comparison):**  
   - **EQUAL (C = D):** `[-1, -1, +1, 0]` (e.g., step 1: [4,4,10,10] → [3,3,11,10]).  
   - **HIGH (C > D):** `[0, 0, +1, 0]` (e.g., step 2: [3,3,11,10] → [3,3,12,10]).  

2. **V1 (A-B comparison):**  
   - **EQUAL (A = B):** `[+1, 0, 0, -1]` (e.g., step 3: [3,3,12,10] → [4,3,12,9]).  

3. **V2 (B-C comparison):**  
   - **LOW (B < C):** `[-1, +1, 0, +1]` (e.g., step 4: [4,3,12,9] → [3,4,12,10]).  

**Unresolved Cases:**  
- No evidence for V1/2/3 in other comparison cases (e.g., HIGH/LOW for V1/V2, or LOW for V3).  
- Cannot confirm if these deltas are unique to the observed cases or if alternative rules exist.  

**Applicability:**  
- The rules above apply to the observed conditions in H11.  
- Other scenarios (e.g., V3 when C < D) remain untested and require further evidence.  

**Trajectory Support:**  
- **H11** confirms the deltas for V3 (EQUAL/HIGH), V1 (EQUAL), and V2 (LOW).  
- No conflicting data in the provided steps.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Observed Trajectory H19

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - **EQUAL** (A = B): Delta = [**+1, 0, 0, -1**]  
     *(Observed in step 1: [6,6,9,5] → [7,6,9,4])*  
   - **LOW** (A < B): Delta = [**+1, 0, 0, 0**]  
     *(Observed in step 5: [6,7,11,5] → [7,7,11,5])*  

2. **V2 (B-C comparison):**  
   - **LOW** (B < C): Delta = [**-1, +1, 0, +1**]  
     *(Observed in step 2: [7,6,9,4] → [6,7,9,5])*  

3. **V3 (C-D comparison):**  
   - **HIGH** (C > D): Delta = [**0, 0, +1, 0**]  
     *(Observed in steps 3–4: [6,7,9,5] → [6,7,10,5] → [6,7,11,5])*  

**Unresolved Cases:**  
- V1 behavior when A > B (HIGH).  
- V2 behavior when B = C (EQUAL) or B > C (HIGH).  
- V3 behavior when C = D (EQUAL) or C < D (LOW).  

**Evidence:**  
- Trajectory H19 confirms the above deltas for the observed comparison cases.  
- No evidence contradicts these rules, but alternative explanations remain for untested cases.  

**Applicability:**  
- Apply the supported rules when the valve and comparison case match observed conditions.  
- Avoid assuming deltas for untested cases (e.g., V1 HIGH, V2 EQUAL, V3 LOW).
</trajectory_skill>