<trajectory_skill id="H03">


### Skill: Valve Action Delta Rules from Observed Trajectory

**Supported Rules:**
1. **V1 (A-B):**  
   - If **A < B (LOW)**, apply `[+1, 0, 0, 0]` (observed in step 3: `before [6,7,7,11]` → `after [7,7,7,11]`).  
2. **V2 (B-C):**  
   - If **B < C (LOW)**, apply `[-1, +1, 0, +1]` (observed in steps 1–2: `before [8,5,7,9]` → `after [7,6,7,10]`).  
   - If **B > C (HIGH)**, apply `[-1, 0, 0, 0]` (observed in step 5: `before [5,7,5,11]` → `after [4,7,5,11]`).  
3. **V3 (C-D):**  
   - If **C < D (LOW)**, apply `[-1, 0, -1, 0]` (observed in steps 4–5–7: `before [7,7,7,11]` → `after [6,7,6,11]`).  

**Applicability:**  
These rules are derived from the trajectory `H03` and apply to the observed comparison cases. All changes are applied simultaneously, with levels clamped at zero if negative.  

**Unresolved Cases:**  
- **V1 (A-B):** No data for **EQUAL** or **HIGH** cases (e.g., A = B or A > B).  
- **V2 (B-C):** No data for **EQUAL** (B = C).  
- **V3 (C-D):** No data for **EQUAL** or **HIGH** (C = D or C > D).  

**Evidence:**  
- Trajectory `H03` confirms the above deltas for tested cases.  
- Unobserved cases remain untested and cannot be ruled out.  

**Action:**  
Use these deltas for matching comparison cases. For untested scenarios, avoid assumptions.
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

<trajectory_skill id="H07">


### Skill: Valve Action Effects from Trajectory H07

**Established Rules:**

- **V1 (A-B pair):**
  - **EQUAL (A = B):** Apply delta `[+1, 0, 0, -1]` (A↑, D↓).
  - **HIGH (A > B):** Apply delta `[-1, 0, -1, +1]` (A↓, C↓, D↑).

- **V2 (B-C pair):**
  - **HIGH (B > C):** Apply delta `[-1, 0, 0, 0]` (A↓).

- **V3 (C-D pair):**
  - **LOW (C < D):** Apply delta `[-1, 0, -1, 0]` (A↓, C↓).

**Unresolved Cases:**
- V1's **LOW (A < B)** case is untested.
- V2's **EQUAL (B = C)** or **LOW (B < C)** cases are untested.
- V3's **EQUAL (C = D)** or **HIGH (C > D)** cases are untested.

**Observations from H07:**
- V1's EQUAL and HIGH cases, V2's HIGH case, and V3's LOW case were directly observed. No evidence contradicts these rules.
- Other comparison cases remain untested and could yield different deltas.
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