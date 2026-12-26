<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**

1. **V1 (A-B Valve):**
   - **When A > B (HIGH):**  
     `[A-1, B+0, C-1, D+1]`  
     *Observed in step 2 (before [9,8,11,9] → after [8,8,10,10]).*
   - **When A = B (EQUAL):**  
     `[A+1, B+0, C+0, D-1]`  
     *Observed in step 4 (before [7,7,11,10] → after [8,7,11,9]).*

2. **V2 (B-C Valve):**
   - **When B < C (LOW):**  
     `[A-1, B+1, C+0, D+1]`  
     *Observed in step 1 (before [10,7,11,8] → after [9,8,11,9]).*

3. **V3 (C-D Valve):**
   - **When C = D (EQUAL):**  
     `[A-1, B-1, C+1, D+0]`  
     *Observed in step 3 (before [8,8,10,10] → after [7,7,11,10]).*
   - **When C > D (HIGH):**  
     `[A+0, B+0, C+1, D+0]`  
     *Observed in step 5 (before [8,7,11,9] → after [8,7,12,9]).*

**Unresolved Cases:**  
- V1's effect when **A < B (LOW)** is untested.  
- V2's effects when **B = C (EQUAL)** or **B > C (HIGH)** are untested.  
- V3's effect when **C < D (LOW)** is untested.  

**Evidence Source:**  
Trajectory H01 steps 1–5 (ID: H01). All observed changes align with the rules above, confirming their validity for tested cases. Unobserved cases remain plausible but require further validation.
</trajectory_skill>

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

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
1. **V1 (A-B comparison)**:  
   - **LOW (A < B)**: Apply `[+1, 0, 0, 0]`.  
     - *Observed in step 2*: A increases by 1, others unchanged.  
     - *Example*: `[1,7,8,7]` → `[2,7,8,7]`.  

2. **V2 (B-C comparison)**:  
   - **LOW (B < C)**: Apply `[-1, +1, 0, +1]`.  
     - *Observed in steps 3 and 5*: B increases by 1, D increases by 1; A decreases by 1 (but clamped to 0 if negative).  
     - *Examples*:  
       - `[2,7,8,7]` → `[1,8,8,8]`.  
       - `[0,7,9,8]` → `[0,8,9,9]` (A remains 0 due to clamping).  

3. **V3 (C-D comparison)**:  
   - **EQUAL (C = D)**: Apply `[-1, -1, +1, 0]`.  
     - *Observed in steps 1 and 4*: A and B decrease by 1, C increases by 1.  
     - *Examples*:  
       - `[2,8,7,7]` → `[1,7,8,7]`.  
       - `[1,8,8,8]` → `[0,7,9,8]`.  
   - **LOW (C < D)**: Apply `[-1, 0, 0, 0]`.  
     - *Observed in step 8*: A decreases by 1, others unchanged.  
     - *Example*: `[1,9,9,10]` → `[0,9,9,10]`.  

**Unresolved Cases:**  
- **V1 (HIGH or EQUAL)**, **V2 (EQUAL or HIGH)**, **V3 (HIGH)**: No evidence in this trajectory.  
- **Clamping Behavior**: Negative levels are set to zero, but this does not override the fixed delta vectors (e.g., V2 LOW delta `[-1, +1, 0, +1]` in step 5).  

**Evidence Context:**  
- Trajectory H04 confirms rules for V1 (LOW), V2 (LOW), and V3 (EQUAL/LOW).  
- Conflicts resolved by assuming fixed deltas with clamping for negative results.  
- Unobserved cases (e.g., V2 EQUAL) remain untested.  

**Application:**  
Use these deltas for matching comparison cases. For untested scenarios, avoid assumptions unless further evidence is available.
</trajectory_skill>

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

<trajectory_skill id="H12">


### Skill: Valve Action Effects from Trajectory H12

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** Delta `[-1, 0, -1, +1]` (Step 1: `[5,3,6,7]` → `[4,3,5,8]`).  
   - **LOW (A < B):** Delta `[+1, 0, 0, 0]` (Step 5: `[2,3,4,7]` → `[3,3,4,7]`).  

2. **V3 (C-D):**  
   - **LOW (C < D):** Delta `[-1, 0, -1, 0]` (Steps 2–3: `[6,7]` → `[5,8]` and `[5,8]` → `[4,8]`).  

3. **V2 (B-C):**  
   - **EQUAL (B = C):** Delta `[0, 0, +1, -1]` (Step 4: `[3,3]` → `[3,4]` and `[8]` → `[7]`).  

**Unresolved Cases:**  
- **V1 (EQUAL):** Not tested in H12.  
- **V2 (HIGH/LOW):** Not tested in H12.  
- **V3 (HIGH/EQUAL):** Not tested in H12.  

**Applicability:**  
These rules apply to the specific comparison cases observed in H12. Other cases remain untested and cannot be generalized from this trajectory alone.  

**Citations:**  
- **V1 HIGH:** Step 1 of H12.  
- **V1 LOW:** Step 5 of H12.  
- **V3 LOW:** Steps 2–3 of H12.  
- **V2 EQUAL:** Step 4 of H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Trajectory H13

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Apply `[-1, 0, -1, +1]` (observed in step 3).  
  - **EQUAL (A = B):** Apply `[+1, 0, 0, -1]` (observed in step 4).  
- **V2 (B-C):**  
  - **EQUAL (B = C):** Apply `[0, 0, +1, 0]` (observed in step 1).  
  - **HIGH (B > C):** Apply `[-1, 0, 0, 0]` (observed in steps 5–6).  
- **V3 (C-D):**  
  - **LOW (C < D):** Apply `[0, 0, -1, 0]` (observed in step 2).  

**Unresolved Cases:**  
- V1's **LOW (A < B)**, V2's **LOW (B < C)**, and V3's **EQUAL/HIGH (C = D or C > D)** are not tested in this trajectory.  

**Evidence:**  
Trajectory H13 confirms the above rules for the observed comparison cases. No conflicting data is present. Alternative explanations (e.g., different delta vectors for unresolved cases) remain possible due to limited observations.  

**Applicability:**  
Use these rules for the specified comparison cases in future tasks. For untested cases, apply caution or request additional data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Patterns from Trajectory H14

**Observed Rules:**  
1. **V1 (A-B)**:  
   - **EQUAL/LOW**: `[+1, 0, 0, 0]` (increases A by 1, others unchanged).  
     - *Evidence*: Steps 1, 4, 5 (A=B or A<B).  
   - **HIGH**: `[-1, 0, -1, +1]` (decreases A by 1, C by 1; increases D by 1).  
     - *Evidence*: Step 2 (A=4, B=3).  

2. **V2 (B-C)**:  
   - **HIGH**: `[-1, 0, 0, 0]` (decreases B by 1).  
     - *Evidence*: Step 6 (B=3, C=1).  

3. **V3 (C-D)**:  
   - **LOW**: `[0, 0, -1, 0]` (decreases C by 1).  
     - *Evidence*: Step 3 (C=2, D=4).  

**Unresolved Cases:**  
- V1’s behavior in **EQUAL vs. LOW** is indistinguishable based on this trajectory (same delta).  
- V2’s behavior in **EQUAL/LOW** (B=C or B<C) is untested.  
- V3’s behavior in **HIGH/EQUAL** (C>D or C=D) is untested.  

**Conclusion:**  
The trajectory supports specific valve-action rules for observed comparison cases but does not rule out alternative behaviors for untested scenarios. Further data is needed to confirm consistency.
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

<trajectory_skill id="H16">


### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
1. **V3 (C-D comparison):** When C < D (LOW), opening V3 decreases **A** and **C** by 1, leaving B and D unchanged.  
   - *Evidence:* Trajectory H16 steps 1 and 3 (before: [2,8,7,11] → [1,8,6,11]; before: [2,8,6,11] → [1,8,5,11]).

2. **V1 (A-B comparison):** When A < B (LOW), opening V1 increases **A** by 1, leaving B, C, D unchanged.  
   - *Evidence:* Trajectory H16 step 2 (before: [1,8,6,11] → [2,8,6,11]).

3. **V2 (B-C comparison):** When B > C (HIGH), opening V2 decreases **A** by 1, leaving B, C, D unchanged.  
   - *Evidence:* Trajectory H16 step 4 (before: [1,8,5,11] → [0,8,5,11]).

**Unresolved Cases:**  
- No evidence for other comparison cases (e.g., EQUAL, or opposite comparisons for these valves).  
- No data on how other valves (e.g., V2 in LOW or V3 in HIGH) behave.  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H16. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects from Trajectory H17

**Observed Rules:**
- **V3 (C-D)**:
  - **EQUAL (C=D)**: Apply `[-1, -1, +1, 0]` (e.g., step 1: [8,3,6,6] → [7,2,7,6]).
  - **LOW (C < D)**: Apply `[-1, 0, -1, 0]` (e.g., steps 4-5: [5,4,7,8] → [4,4,6,8] and [4,4,6,8] → [3,4,5,8]).

- **V2 (B-C)**:
  - **LOW (B < C)**: Apply `[-1, +1, 0, +1]` (e.g., steps 2-3: [7,2,7,6] → [6,3,7,7] and [6,3,7,7] → [5,4,7,8]).

**Unresolved Cases:**
- **V2 (B-C)**: No evidence for **HIGH (B > C)** or **EQUAL (B=C)**.
- **V3 (C-D)**: No evidence for **HIGH (C > D)**.

**Applicability:**
- The observed rules align with the trajectory’s valve actions and transitions. For example, V3’s EQUAL case matches the first step, and V2’s LOW case matches steps 2-3.
- Unconfirmed cases (e.g., V2 HIGH/EQUAL, V3 HIGH) remain speculative due to insufficient data.

**Trajectory Context:**
- Trajectory **H17** demonstrates correct application of the tested rules but failed to reach the goal [5,2,10,7] within the budget. The observed steps validate partial valve behavior but do not confirm all possible scenarios.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Effects from Trajectory H18

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[-1, 0, -1, +1]` (Observed in step 1).  
  - **EQUAL (A = B):** `[+1, 0, 0, -1]` (Observed in step 2).  
  - **LOW (A < B):** `[+1, 0, 0, 0]` (Observed in step 5).  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[-1, 0, 0, 0]` (Observed in step 4).  

- **V3 (C-D):**  
  - **LOW (C < D):** `[-1, 0, -1, 0]` (Observed in step 3; clamped in step 6).  

**Unresolved Cases:**  
- V2's behavior for **EQUAL (B = C)** or **LOW (B < C)** is untested.  
- V3's behavior for **HIGH (C > D)** or **EQUAL (C = D)** is untested.  

**Clamping Rule:**  
Any resulting level below zero is set to zero after applying the delta vector.  

**Evidence:**  
- Trajectory H18 confirms the above rules for the tested cases.  
- Other scenarios (e.g., V2 EQUAL/LOW, V3 HIGH/EQUAL) remain unverified.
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