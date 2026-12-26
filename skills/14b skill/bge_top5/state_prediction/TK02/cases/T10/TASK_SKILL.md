<trajectory_skill id="H05">


### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V2 (B-C) in HIGH (B > C):**  
   - Opens with `delta = [-1, 0, 0, 0]` (A decreases by 1, others unchanged).  
   - Observed in step 1 of H05: `[7,10,7,7] → [6,10,7,7]`.

2. **V3 (C-D) in EQUAL (C = D):**  
   - Opens with `delta = [-1, -1, +1, 0]` (A/B decrease by 1, C increases by 1, D unchanged).  
   - Observed in step 2 of H05: `[6,10,7,7] → [5,9,8,7]`.

3. **V3 (C-D) in HIGH (C > D):**  
   - Opens with `delta = [0, 0, +1, 0]` (C increases by 1, others unchanged).  
   - Observed in steps 3–4 of H05: `[5,9,8,7] → [5,9,9,7]` and `[5,9,9,7] → [5,9,10,7]`.

**Applicability:**  
- These rules apply to the specific comparison cases and valves in the observed trajectory.  
- The goal `[5,9,10,7]` was reached by sequentially applying these deltas.

**Unresolved Cases:**  
- No evidence for V2 in **EQUAL** or **LOW** (B = C or B < C).  
- No evidence for V3 in **LOW** (C < D).  
- Other valves (V1) are untested in this instance.  

**Caveat:**  
A single trajectory cannot confirm these rules as universal; alternative explanations (e.g., different deltas for untested cases) remain possible.
</trajectory_skill>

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

<trajectory_skill id="H10">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B Valve):** When A and B are **EQUAL**, opening V1 results in `[+1, 0, 0, -1]` (A increases by 1, D decreases by 1).  
   - *Observed in step 3 of trajectory H10*.

2. **V2 (B-C Valve):** When B is **HIGH** compared to C, opening V2 results in `[-1, 0, 0, 0]` (A decreases by 1).  
   - *Observed in step 1 of trajectory H10*.

3. **V3 (C-D Valve):** When C is **LOW** compared to D, opening V3 results in `[-1, 0, -1, 0]` (A and C decrease by 1).  
   - *Observed in steps 2 and 4 of trajectory H10*.

**Unresolved Cases:**  
- Other comparison cases for V1 (e.g., A > B or A < B), V2 (e.g., B = C or B < C), and V3 (e.g., C = D or C > D) are **untested** in this trajectory.  
- No evidence rules out alternative delta vectors for these untested scenarios.  

**Applicability:**  
- The rules above apply **only** to the observed comparison cases in the provided trajectory (H10).  
- Future tasks should verify these rules against new data and test untested cases.  

**Trajectory Evidence:**  
- **H10** confirms the deltas for EQUAL (V1), HIGH (V2), and LOW (V3) cases.  
- No conflicts with the observed transitions.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Effects from Trajectory H20

**Observed Rules:**
1. **V1 (A-B) in EQUAL case**:  
   - Increases **A** by 1 and decreases **D** by 1.  
   - *Evidence*: Steps 1 and 3 (before: [5,5,2,3] → after: [6,5,2,2]; before: [5,5,2,2] → after: [6,5,2,1]).

2. **V2 (B-C) in HIGH case**:  
   - Decreases **A** by 1.  
   - *Evidence*: Steps 2–8 (e.g., before: [6,5,2,2] → after: [5,5,2,2]; before: [5,5,2,1] → after: [4,5,2,1]).

**Unresolved Cases:**  
- No data exists for **V1 in HIGH/LOW** or **V2 in EQUAL/LOW** cases.  
- The effect of V2 on **A** (unrelated to its assigned tanks B/C) is unexplained and may not generalize.  

**Limitations:**  
- These rules are provisional and derived from a single trajectory.  
- Alternative explanations (e.g., unintended side effects or hidden dependencies) remain possible.  

**Application:**  
Use these rules for similar scenarios, but validate with additional data to confirm consistency.
</trajectory_skill>