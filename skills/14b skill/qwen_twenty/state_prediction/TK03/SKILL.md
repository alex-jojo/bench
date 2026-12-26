<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When A is **LOW** compared to B (A < B), apply delta `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).  
  - *Evidence:* Step 5 of H01: `[5,9,7,8]` → `[5,10,7,7]`.

- **V2 (B-C):**  
  - **EQUAL (B = C):** Apply delta `[-1, 0, -1, 0]` (A and C decrease by 1).  
    - *Evidence:* Step 1 of H01: `[8,8,8,7]` → `[7,8,7,7]`.  
  - **HIGH (B > C):** Apply delta `[0, 0, 0, +1]` (D increases by 1).  
    - *Evidence:* Step 3 of H01: `[6,8,6,7]` → `[6,8,6,8]`.

- **V3 (C-D):**  
  - **EQUAL (C = D):** Apply delta `[-1, 0, -1, 0]` (A and C decrease by 1).  
    - *Evidence:* Step 2 of H01: `[7,8,7,7]` → `[6,8,6,7]`.  
  - **LOW (C < D):** Apply delta `[-1, +1, +1, 0]` (A decreases by 1, B and C increase by 1).  
    - *Evidence:* Step 4 of H01: `[6,8,6,8]` → `[5,9,7,8]`.

**Unresolved Cases:**  
- V1 in **HIGH** (A > B) or **EQUAL** (A = B) scenarios.  
- V2 in **LOW** (B < C) scenarios.  
- V3 in **HIGH** (C > D) scenarios.  

**Applicability:**  
These rules are derived from trajectory H01 and apply to the observed comparison cases. Other cases remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action and Level Change Rules from Trajectory H02

**Observed Rules:**
- **V1 (A-B)**:
  - **EQUAL (A = B)**: Increases A by 1, decreases B by 1.  
    *Evidence: Step 4 of H02: [5,3,4,4] after V1 opens when A=4, B=4.*
  - **HIGH (A > B)**: Increases A by 1, leaves B unchanged.  
    *Evidence: Step 6 of H02: [5,2,5,4] after V1 opens when A=4, B=2.*

- **V2 (B-C)**:
  - **LOW (B < C)**: Decreases B by 1, increases C by 1.  
    *Evidence: Step 5 of H02: [4,2,5,4] after V2 opens when B=3, C=4.*

- **V3 (C-D)**:
  - **HIGH (C > D)**: Decreases C by 1, leaves D unchanged.  
    *Evidence: Steps 1–3 of H02: C decreases from 8 → 7 → 6 → 5 while D remains 4.*

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **LOW (A < B)**. Could involve other changes (e.g., B increases, A unchanged).
- **V2 (B-C)**: No evidence for **HIGH (B > C)** or **EQUAL (B = C)**. Possible alternate rules exist.
- **V3 (C-D)**: No evidence for **EQUAL (C = D)** or **LOW (C < D)**. Behavior in these cases is unknown.

**Applicability:**  
These rules apply only to the observed comparison cases in H02. Future tasks should verify assumptions about untested scenarios (e.g., V1 in LOW, V2 in HIGH, V3 in EQUAL/LOW).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**  
- **V1 (A-B):** When **A > B** (HIGH), opening V1 increases **A by 1** ([+1, 0, 0, 0]).  
- **V2 (B-C):** When **B < C** (LOW), opening V2 decreases **A and B by 1**, increases **C by 1** ([-1, -1, +1, 0]).  
- **V3 (C-D):** When **C > D** (HIGH), opening V3 decreases **C by 1** ([0, 0, -1, 0]).  

**Applicability:**  
These rules are confirmed by the observed transitions in **trajectory H03**. For example:  
- V1’s HIGH case (A > B) caused A to increase by 1 in steps 3–6.  
- V2’s LOW case (B < C) caused A/B to decrease and C to increase in step 1.  
- V3’s HIGH case (C > D) caused C to decrease in steps 2 and 7.  

**Unresolved Cases:**  
- **V1** when **A < B** (LOW) or **A = B** (EQUAL): No evidence in this trajectory.  
- **V2** when **B > C** (HIGH) or **B = C** (EQUAL): Not tested.  
- **V3** when **C < D** (LOW) or **C = D** (EQUAL): Not tested.  

**Conclusion:**  
These rules apply to the observed comparison cases in H03, but other scenarios remain untested and could yield different outcomes.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Effects from Trajectory H04

**Observed Rules:**
- **V1 (A-B):** If A > B (HIGH), A increases by 1.  
  *Evidence:* Steps 1–2: [11,7,5,5] → [12,7,5,5] → [13,7,5,5].  

- **V2 (B-C):** If B > C (HIGH), D increases by 1.  
  *Evidence:* Steps 3–4 and 7–8: [13,7,5,5] → [13,7,5,6] → [13,7,5,7]; [11,9,7,8] → [11,9,7,9].  

- **V3 (C-D):** If C < D (LOW), A decreases by 1, B increases by 1, C increases by 1.  
  *Evidence:* Steps 5–6: [13,7,5,7] → [12,8,6,7] → [11,9,7,7].  

**Unresolved Cases:**  
- No evidence for V1 (EQUAL/LOW), V2 (EQUAL/LOW), or V3 (EQUAL/HIGH).  
- No data on simultaneous valve interactions or edge cases (e.g., negative levels).  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H04. Future tasks should verify untested scenarios.  

**Trajectory Cited:** H04.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Rules from Trajectory H05

**Observed Rules:**
1. **V1 (A-B)**: When **A > B** (HIGH), the delta is `[+1, 0, 0, 0]` (A increases by 1, others unchanged).  
   - *Evidence*: Step 1 of H05: `[8,5,10,3]` → `[9,5,10,3]`.

2. **V2 (B-C)**: When **B < C** (LOW), the delta is `[-1, -1, +1, 0]` (A and B decrease by 1, C increases by 1).  
   - *Evidence*: Step 2 of H05: `[9,5,10,3]` → `[8,4,11,3]`.

3. **V3 (C-D)**: When **C > D** (HIGH), the delta is `[0, 0, -1, 0]` (C decreases by 1, others unchanged).  
   - *Evidence*: Steps 3 and 4 of H05: `[8,4,11,3]` → `[8,4,10,3]` → `[8,4,9,3]`.

**Unresolved Cases:**
- Rules for **V1** when A < B (LOW) or A = B (EQUAL) are untested.
- Rules for **V2** when B = C (EQUAL) or B > C (HIGH) are untested.
- Rules for **V3** when C < D (LOW) or C = D (EQUAL) are untested.

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparison cases but does not rule out alternative effects for untested scenarios. Apply the above deltas only when the observed comparison cases match.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill: Valve Actions and Level Changes**  
- **V2 (B < C):** `[A-1, B-1, C+1, D0]` (Observed in H06, step 1).  
- **V3 (C=D):** `[A-1, B0, C-1, D0]` (Observed in H06, steps 2 and 5).  
- **V3 (C < D):** `[A-1, B+1, C+1, D0]` (Observed in H06, step 3).  
- **V1 (A > B):** `[A+1, B0, C0, D0]` (Observed in H06, step 4).  

**Applicability:** These rules apply to the specific comparison cases and valves observed in trajectory H06. Other cases (e.g., V2 when B > C, V1 when A < B) are untested and unresolved. The evidence confirms these deltas for the tested conditions but does not rule out alternative explanations for unobserved scenarios.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B):** When A > B (HIGH), opening V1 increases A by 1.  
   - *Evidence:* Trajectory H07 steps 1 and 5 ([9,8,8,2] → [10,8,8,2] and [9,8,6,3] → [10,8,6,3]).

2. **V2 (B-C):**  
   - **EQUAL (B = C):** Decreases A by 1, B and C by 1 each.  
     - *Evidence:* H07 step 2 ([10,8,8,2] → [9,8,7,2]).  
   - **HIGH (B > C):** Increases D by 1.  
     - *Evidence:* H07 steps 3 ([9,8,7,2] → [9,8,7,3]) and 6 ([10,8,6,3] → [10,8,6,4]).

3. **V3 (C-D):** When C > D (HIGH), decreases C by 1.  
   - *Evidence:* H07 step 4 ([9,8,7,3] → [9,8,6,3]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or LOW (A < B) cases.  
- V2 in LOW (B < C) case.  
- V3 in EQUAL (C = D) or LOW (C < D) cases.  

**Observations:**  
- The rules above are derived from H07’s steps where the valve action and tank comparisons directly matched the observed level changes.  
- Other scenarios (e.g., V2 in LOW) remain untested and cannot be ruled out based on this trajectory.  

**Application:**  
Use these rules to predict tank changes when the specified valve opens, ensuring all updates are applied simultaneously and clamped at zero if negative.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Effect Rules from Trajectory H08

**Supported Rules:**
1. **V1 (A & B):**  
   - **If A > B (HIGH):** Apply delta `[+1, 0, 0, 0]` (e.g., step 3 and 5: A increases by 1, others unchanged).  
   - *Untested cases:* A < B (LOW) or A = B (EQUAL).  

2. **V2 (B & C):**  
   - **If B > C (HIGH):** Apply delta `[0, 0, 0, +1]` (e.g., step 4 and 7: D increases by 1, others unchanged).  
   - *Untested cases:* B < C (LOW) or B = C (EQUAL).  

3. **V3 (C & D):**  
   - **If C < D (LOW):** Apply delta `[-1, +1, +1, 0]` (e.g., step 1 and 6: A decreases, B/C increase, D unchanged).  
   - **If C = D (EQUAL):** Apply delta `[-1, 0, -1, 0]` (e.g., step 2: A decreases, C decreases, others unchanged).  
   - *Untested case:* C > D (HIGH).  

**Observations:**  
- Trajectory H08 confirms deltas for V1 (HIGH), V2 (HIGH), and V3 (LOW/EQUAL).  
- Other comparison cases (e.g., V1 LOW, V2 EQUAL) are **untested** and remain possible.  
- No contradictions in the observed rules.  

**Unresolved Cases:**  
- No evidence rules out alternative deltas for untested comparison cases.  
- Example: V3’s HIGH case (C > D) is not observed, so its delta is unknown.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Observed Trajectory H09

**Supported Rules:**
- **V1 (A-B)**:
  - **HIGH (A > B)**: Increases A by 1, others unchanged.  
    *Observed in steps 5,6 (e.g., [8,6,4,6] → [9,6,4,6]).*
  - **EQUAL (A = B)**: Increases A by 1, decreases B and C by 1.  
    *Observed in steps 2,4 (e.g., [7,7,5,6] → [8,6,4,6]).*

- **V3 (C-D)**:
  - **EQUAL (C = D)**: Decreases A and C by 1.  
    *Observed in step 1 (e.g., [8,7,6,6] → [7,7,5,6]).*
  - **LOW (C < D)**: Decreases A and D by 1, increases B and C by 1.  
    *Observed in steps 3,7,8 (e.g., [8,6,4,6] → [7,7,5,6]).*

**Unresolved Cases:**
- **V1 (A-B)**: **LOW (A < B)** is untested in this trajectory.  
- **V3 (C-D)**: **HIGH (C > D)** is untested in this trajectory.  
- **V2 (B-C)**: No observations for any comparison case.  

**Applicability:**  
The rules above apply to the observed cases in trajectory H09. Unresolved cases (e.g., V1 LOW, V3 HIGH, V2) remain unconfirmed and require further testing.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: V2 Behavior in EQUAL and HIGH Cases

**Observed Rules:**
- **When V2 is opened and B = C (EQUAL):**  
  - A decreases by 1.  
  - B remains unchanged.  
  - C decreases by 1.  
  - D remains unchanged.  
  *(Supported by H10 step 1: [2,3,3,7] → [1,3,2,7])*  

- **When V2 is opened and B > C (HIGH):**  
  - A remains unchanged.  
  - B remains unchanged.  
  - C remains unchanged.  
  - D increases by 1.  
  *(Supported by H10 steps 2–4: [1,3,2,7] → [1,3,2,10] via four increments of D)*  

**Unresolved Cases:**  
- The **LOW case (B < C)** for V2 is untested in this trajectory. No evidence rules it out.  

**Applicability:**  
- These rules apply to V2 actions where B and C are compared.  
- The observed changes align with the trajectory's outcome (goal achieved with budget).  

**Caveat:**  
- A single trajectory cannot confirm or refute rules for unobserved cases (e.g., V2 in LOW). Alternative explanations for untested scenarios remain possible.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects Based on Trajectory H11

**Observed Rules:**
- **V2 (B-C comparison):**  
  - **EQUAL (B=C):** Delta `[-1, 0, -1, 0]` (A-1, B=0, C-1, D=0).  
  - **HIGH (B>C):** Delta `[0, 0, 0, +1]` (D+1, others unchanged).  

- **V3 (C-D comparison):**  
  - **LOW (C<D):** Delta `[-1, +1, +1, 0]` (A-1, B+1, C+1, D=0).  

- **V1 (A-B comparison):**  
  - **LOW (A<B):** Delta `[0, +1, 0, -1]` (B+1, D-1, others unchanged).  

**Evidence:**  
- Trajectory H11 confirms these deltas for the specified comparison cases.  
- For example, when V2 was opened with B=C (EQUAL), A and C decreased by 1 (step 1). When V2 was opened with B>C (HIGH), D increased by 1 (step 2).  

**Unresolved Cases:**  
- **V1 (HIGH, EQUAL):** No observed data.  
- **V2 (LOW):** No observed data.  
- **V3 (HIGH, EQUAL):** No observed data.  

**Conclusion:**  
These rules apply to the observed conditions in H11. Other scenarios (e.g., V1 with A>B, V2 with C>B) remain untested and could have different outcomes.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill: Valve Action Effects from Trajectory H12**  

**Observed Rules:**  
- **V1 (A-B):**  
  - **EQUAL (A=B):** `[+1, -1, -1, 0]` (Step 1: A=3→4, B=3→2, C=8→7).  
  - **HIGH (A>B):** `[+1, 0, 0, 0]` (Step 2: A=4→5, B=2→2).  

- **V3 (C-D):**  
  - **HIGH (C>D):** `[0, 0, -1, 0]` (Steps 3-4: C=7→6→5).  

- **V2 (B-C):**  
  - **LOW (B<C):** `[-1, -1, +1, 0]` (Step 5: B=2→1, C=5→6).  

**Applicability:**  
These rules apply to the specific comparison cases observed in H12. For example, V1’s `[+1, -1, -1, 0]` change occurs only when A and B are equal.  

**Unresolved Cases:**  
- V1’s behavior when A < B (LOW case) is untested.  
- V2’s effects for HIGH (B>C) or EQUAL (B=C) are untested.  
- V3’s effects for LOW (C<D) or EQUAL (C=D) are untested.  

**Evidence:**  
Trajectory H12 confirms these rules but does not rule out alternative behaviors for untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V3 (C-D) EQUAL**:  
   - When C and D are equal, opening V3 decreases A and C by 1, leaves B and D unchanged.  
   - *Evidence*: Trajectory H13 steps 1 and 3 (`[7,3,7,7]` → `[6,3,6,7]` and `[5,4,7,7]` → `[4,4,6,7]`).

2. **V3 (C-D) LOW**:  
   - When C < D, opening V3 decreases A by 1, increases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 2 (`[6,3,6,7]` → `[5,4,7,7]`).

3. **V1 (A-B) EQUAL**:  
   - When A and B are equal, opening V1 increases A by 1, decreases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 4 (`[4,4,6,7]` → `[5,3,5,7]`).

4. **V1 (A-B) HIGH**:  
   - When A > B, opening V1 increases A by 1, leaves B, C, D unchanged.  
   - *Evidence*: Trajectory H13 step 6 (`[4,2,6,7]` → `[5,2,6,7]`).

5. **V2 (B-C) LOW**:  
   - When B < C, opening V2 decreases A and B by 1, increases C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 5 (`[5,3,5,7]` → `[4,2,6,7]`).

**Unresolved Cases:**  
- V1 (A-B) LOW (A < B) and V3 (C-D) HIGH (C > D) are untested in this trajectory.  
- No evidence rules out alternative change vectors for these cases.  

**Applicability:**  
These rules apply to the observed comparison cases in H13. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** `[0, +1, 0, -1]`  
    *Example:* Step 3: `[1,9,2,3]` → `[1,10,2,2]` (B+1, D-1).  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[0, 0, 0, +1]`  
    *Example:* Step 1: `[2,9,3,2]` → `[2,9,3,3]` (D+1).  
    *Example:* Step 7: `[0,11,1,2]` → `[0,11,1,3]` (D+1).  

- **V3 (C-D):**  
  - **EQUAL (C = D):** `[-1, 0, -1, 0]`  
    *Example:* Step 2: `[2,9,3,3]` → `[1,9,2,3]` (A-1, C-1).  
    *Example:* Step 4: `[1,10,2,2]` → `[0,10,1,2]` (A-1, C-1).  
  - **LOW (C < D):** `[0, +1, +1, 0]`  
    *Example:* Step 5: `[0,10,1,2]` → `[0,11,2,2]` (B+1, C+1).  

**Unresolved Cases:**  
- **V1:** No observed cases for HIGH (A > B) or EQUAL (A = B).  
- **V2:** No observed cases for EQUAL (B = C) or LOW (B < C).  
- **V3:** No observed cases for HIGH (C > D).  

**Conclusion:**  
The trajectory confirms specific delta patterns for V1 (LOW), V2 (HIGH), and V3 (EQUAL/LOW). However, these rules cannot be generalized beyond the tested cases. Future tasks must verify untested scenarios (e.g., V3 in HIGH, V1 in EQUAL).  

**Trajectory Evidence:**  
- H14: Steps 1-7 validate the above rules.  
- Clamping to zero (e.g., A=0 in step 6) is handled automatically.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When **V1** is opened and **A > B** (HIGH), **A increases by 1**. When **V2** is opened and **B < C** (LOW), **B decreases by 1** and **C increases by 1**. When **V3** is opened and **C > D** (HIGH), **C decreases by 1**.  

**Evidence:**  
- Trajectory **H15** confirms these rules:  
  - **V1** (A > B) → [9,8,9,7] → [10,8,9,7] (A+1).  
  - **V2** (B < C) → [13,8,9,7] → [12,7,10,7] (B-1, C+1).  
  - **V3** (C > D) → [9,8,10,7] → [9,8,9,7] (C-1).  

**Unresolved Cases:**  
- Rules for **V1** when A == B or A < B, **V2** when B == C or B > C, and **V3** when C == D or C < D are not tested here.  

**Note:** This skill applies to the observed conditions in H15 but does not generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
- **V3 (C-D comparison):**  
  - **LOW (C < D):** `[-1, +1, +1, 0]` (A-1, B+1, C+1, D 0)  
    *Observed in step 1: [10,7,8,9] → [9,8,9,9]*  
  - **EQUAL (C = D):** `[-1, 0, -1, 0]` (A-1, B 0, C-1, D 0)  
    *Observed in step 2: [9,8,9,9] → [8,8,8,9]*  

- **V2 (B-C comparison):**  
  - **EQUAL (B = C):** `[-1, 0, -1, 0]` (A-1, B 0, C-1, D 0)  
    *Observed in step 3: [8,8,8,9] → [7,8,7,9]*  
  - **HIGH (B > C):** `[0, 0, 0, +1]` (A 0, B 0, C 0, D+1)  
    *Observed in step 4: [7,8,7,9] → [7,8,7,10]*  

**Unresolved Cases:**  
- **V3 with HIGH (C > D):** No evidence or contradiction in this trajectory.  
- **V2 with LOW (B < C):** No evidence or contradiction in this trajectory.  

**Applicability:**  
The observed deltas apply strictly to the comparison cases and valves tested in H16. Other scenarios remain untested and cannot be generalized from this data.  

**Evidence Source:**  
Trajectory H16, steps 1–4.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects from Trajectory H17

**Observed Rules:**
- **V1 (A-B):** When **A < B** (LOW), the change vector is `[0, +1, 0, -1]`.  
  *Evidence:* Step 1 of H17: `[2,5,3,8]` → `[2,6,3,7]` (B increases, D decreases).
- **V2 (B-C):** When **B > C** (HIGH), the change vector is `[0, 0, 0, +1]`.  
  *Evidence:* Steps 2–5 of H17: D increases by 1 in all instances of V2 opened during B > C.

**Unresolved Cases:**
- No evidence for **V1** in **EQUAL** (A=B) or **HIGH** (A>B) cases.
- No evidence for **V2** in **EQUAL** (B=C) or **LOW** (B<C) cases.
- No evidence for **V3** (C-D) in any comparison case.

**Constraints:**
- Changes apply to all four tanks simultaneously, with non-negative results.
- Rules derived from H17 are specific to observed comparison cases and valve actions. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill: Valve V1 and V2 behavior observed in trajectory H18**

- **V1 Rules**:
  - **EQUAL (A = B)**: Opens with delta [**+1, -1, 0, 0**]. Observed in H18 step 1 (before: [2,2,8,5] → after: [3,1,7,5]).
  - **HIGH (A > B)**: Opens with delta [**+1, 0, 0, 0**]. Observed in H18 steps 3, 5, 6 (e.g., [2,0,8,5] → [3,0,8,5]).

- **V2 Rules**:
  - **LOW (B < C)**: Opens with delta [**-1, -1, +1, 0**]. Observed in H18 steps 2 and 4 (e.g., [3,1,7,5] → [2,0,8,5]; clamping applies to B in step 4).

- **Unresolved Cases**:
  - V1's **LOW (B > A)** and V2's **HIGH (B > C)**, **EQUAL (B = C)** cases are untested in this trajectory.
  - V3 behavior is not observed here.

- **Context**: The observed rules align with the steps in H18, but untested scenarios (e.g., V2's HIGH case) remain possible. The trajectory’s failure to reach the goal [2,0,10,5] suggests further exploration of V2’s impact on C (e.g., repeated LOW case applications) might be needed.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**  
- **V2 (B-C comparison):**  
  - **EQUAL (B == C):** `[-1, 0, -1, 0]` (Observed in step 1 of H19).  
  - **HIGH (B > C):** `[0, 0, 0, +1]` (Observed in steps 3–4 of H19).  

- **V3 (C-D comparison):**  
  - **EQUAL (C == D):** `[-1, 0, -1, 0]` (Observed in step 2 of H19).  
  - **LOW (C < D):** `[-1, +1, +1, 0]` (Observed in step 5 of H19).  

- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[0, +1, 0, -1]` (Observed in step 7 of H19).  

**Unresolved Cases:**  
- No evidence for **V1** when A == B or A > B.  
- No evidence for **V2** when B < C (LOW).  
- No evidence for **V3** when C > D (HIGH).  

**Trajectory Evidence:**  
- All rules above are derived from changes in **H19**.  
- Unlisted cases remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Behavior Inference from Trajectory H20

**Observed Rules:**
- **V3 in EQUAL case (C=D):**  
  - **C decreases by 1** (confirmed in steps 1, 3, and 5).  
  - **A decreases by 1** *only if A > 0* (step 1: A=2→1; step 3: A=0→0).  
  - **D remains unchanged** (steps 1, 3, 5).  
  - **B remains unchanged** (steps 1, 3).  

- **V3 in LOW case (C < D):**  
  - **C increases by 1** (step 2: C=5→6).  
  - **B increases by 1** (step 2: B=8→9).  
  - **D remains unchanged** (step 2: D=6→6).  
  - **A decreases by 1** (step 2: A=1→0).  

- **V1 in LOW case (A < B):**  
  - **B increases by 1** (steps 4 and 6: B=9→10, B=10→11).  
  - **D decreases by 1** *only if D > 0* (step 4: D=6→5; step 6: D=4→4).  
  - **A remains unchanged** (steps 4 and 6).  
  - **C remains unchanged** (steps 4 and 6).  

**Unresolved Cases:**  
- **V3 EQUAL case:** Inconsistent A behavior (step 1: A-1, step 3: A-0). This may indicate a rule where A decreases by 1 unless it is already 0, but this is not definitively confirmed.  
- **V3 LOW case:** Step 5 shows no change (delta [0,0,0,0]), conflicting with step 2’s [−1,+1,+1,0]. This may suggest a rule-dependent on other factors (e.g., tank levels), but the evidence is insufficient to confirm.  
- **V1 LOW case:** Step 6 shows D unchanged (D=4→4), conflicting with step 4’s D-1. This may reflect clamping (D=4 cannot decrease further), but the rule is not fully established.  

**Supported Rules:**  
- **V3 EQUAL:** C−1, A−1 (if >0), B=0, D=0.  
- **V3 LOW:** C+1, B+1, A−1, D=0.  
- **V1 LOW:** B+1, A=0, C=0, D−1 (if >0).  

**Cited Trajectory IDs:**  
- **H20** (steps 1–8).  

**Conclusion:**  
The observed data supports rules for V3 and V1 in specific comparison cases, but inconsistencies in A and D behavior suggest the need for further evidence to confirm fixed delta vectors. Current rules apply to the observed steps but may require refinement.
</trajectory_skill>