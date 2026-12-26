<trajectory_skill id="H02">


### Skill: Valve Action Effects Based on Trajectory H02

**Supported Rules:**
- **V2 (B-C):**  
  - **EQUAL (B=C):** `[0, 0, +1, -1]` (Observed in H02 step 1: [5,8,8,10] → [5,8,9,9]).  
  - **LOW (B < C):** `[-1, +1, 0, +1]` (Observed in H02 step 2: [5,8,9,9] → [4,9,9,10]).  
  - **HIGH (B > C):** `[-1, 0, 0, 0]` (Observed in H02 step 4: [3,9,8,10] → [2,9,8,10]).  

- **V3 (C-D):**  
  - **LOW (C < D):** `[-1, 0, -1, 0]` (Observed in H02 steps 3 and 6: [4,9,9,10] → [3,9,8,10] and [3,9,8,10] → [2,9,7,10]).  

- **V1 (A-B):**  
  - **LOW (A < B):** `[+1, 0, 0, 0]` (Observed in H02 step 5: [2,9,8,10] → [3,9,8,10]).  

**Unresolved Cases:**  
- V1's **EQUAL (A=B)** and **HIGH (A > B)** scenarios.  
- V3's **EQUAL (C=D)** and **HIGH (C > D)** scenarios.  

**Applicability:**  
The observed rules apply to the specific comparison cases in H02. Untested cases (e.g., V1 HIGH, V3 HIGH) remain unconfirmed and require further evidence. The trajectory confirms that V2 and V3 actions depend on their connected tanks' comparison states, while V1's effect is tied to A-B imbalance.  

**Cited Trajectory:** H02 (steps 1–6).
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

<trajectory_skill id="H15">


```markdown
### Skill: Valve Action Patterns from Trajectory H15

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL (A=B):** Increases A by 1, decreases D by 1 (`[+1, 0, 0, -1]`).  
    *(Observed in step 1: [3,3,3,5] → [4,3,3,4])*  
  - **HIGH (A > B):** Decreases A by 1, decreases C by 1, increases D by 1 (`[-1, 0, -1, +1]`).  
    *(Observed in step 2: [4,3,3,4] → [3,3,2,5])*  

**Unresolved Cases:**
- **V2 (B-C):**  
  - **HIGH (B > C):** Observed deltas include `[-1, 0, 0, 0]` (step 3) and `[-2, 0, -1, 0]` (step 5).  
    *(Inconsistent changes; no fixed rule confirmed.)*  
- **V3 (C-D):**  
  - **LOW (C < D):** Observed deltas include `[-2, 0, -1, 0]` (step 3) and `[0, 0, -1, 0]` (step 7).  
    *(Inconsistent changes; no fixed rule confirmed.)*  

**Citations:**  
- Trajectory H15 steps 1–8 show these patterns.  
- The evidence rules out consistent rules for V2 and V3 in their respective comparison cases.  
- A single example cannot establish always/never rules for V2 and V3.  
```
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