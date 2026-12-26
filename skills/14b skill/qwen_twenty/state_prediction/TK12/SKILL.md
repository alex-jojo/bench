<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When A is **LOW** compared to B (A < B), the change vector is `[-1, 0, 1, 0]`.  
  *Evidence:* Step 5 (before: [5,7,7,4] → after: [4,7,8,4]).

- **V2 (B-C):**  
  - When B is **EQUAL** to C (B = C), the change vector is `[0, 0, 1, 0]`.  
    *Evidence:* Step 2 (before: [5,6,6,5] → after: [5,6,7,5]).  
  - When B is **LOW** compared to C (B < C), the change vector is `[0, 0, 1, -1]`.  
    *Evidence:* Step 3 (before: [5,6,7,5] → after: [5,6,8,4]).

- **V3 (C-D):**  
  - When C is **EQUAL** to D (C = D), the change vector is `[0, 0, 1, 0]`.  
    *Evidence:* Step 1 (before: [5,6,5,5] → after: [5,6,6,5]).  
  - When C is **HIGH** compared to D (C > D), the change vector is `[0, 1, -1, 0]`.  
    *Evidence:* Step 4 (before: [5,6,8,4] → after: [5,7,7,4]).

**Unresolved Cases:**  
- Other comparison cases (e.g., B > C for V2, A = B for V1, C < D for V3) are untested in this trajectory.  
- No evidence rules out alternative deltas for unobserved cases.  

**Applicability:**  
These rules are supported by the trajectory H01. Use them for similar scenarios but treat untested cases as uncertain.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**
1. **V1 (A-B):**  
   - **EQUAL** (A = B): Apply `[-1, 0, 0, 0]` (decrease A by 1).  
   - **HIGH** (A > B): Apply `[-1, 0, +1, -1]` (decrease A by 1, increase C by 1, decrease D by 1).  

2. **V2 (B-C):**  
   - **HIGH** (B > C): Apply `[+1, -1, 0, -1]` (increase A by 1, decrease B by 1, decrease D by 1).  

3. **V3 (C-D):**  
   - **LOW** (C < D): Apply `[+1, +1, -1, 0]` (increase A and B by 1, decrease C by 1).  
   - **EQUAL** (C = D): Apply `[0, 0, +1, 0]` (increase C by 1).  

**Unresolved Cases:**  
- **V2** (B-C): No evidence for **EQUAL** or **LOW** cases.  
- **V3** (C-D): No evidence for **HIGH** case.  

**Trajectory Support:**  
- Rules for V1 (EQUAL/HIGH), V2 (HIGH), and V3 (LOW/EQUAL) are confirmed by trajectory H02.  
- Other cases remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**
1. **V1 (A-B)**: When A > B (HIGH), apply delta `[-1, 0, +1, -1]` (observed in steps 3 and 6).
2. **V2 (B-C)**: When B > C (HIGH), apply delta `[+1, -1, 0, -1]` (observed in steps 2, 4, and 7).
3. **V3 (C-D)**:
   - When C < D (LOW), apply delta `[+1, +1, -1, 0]` (observed in step 1).
   - When C > D (HIGH), apply delta `[0, +1, -1, 0]` (observed in step 5).

**Unresolved Cases:**
- No evidence for V1/V2 in EQUAL or LOW cases.
- No evidence for V3 in EQUAL case.

**Observations:**
- Trajectory H03 confirms the above rules for tested scenarios. For example, step 1 (V3 LOW) and step 5 (V3 HIGH) validate distinct deltas for V3 based on comparison.
- Other possibilities (e.g., V1 in LOW, V3 in EQUAL) remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Observed Trajectory H04

**Observed Rules:**
- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[ -1, 0, +1, 0 ]`  
    *Example:* Step 2 (before [7,8,10,7] → after [6,8,11,7]) and Step 6 (before [6,8,14,4] → after [5,8,15,4]).  
    A decreases by 1, C increases by 1.  

- **V2 (B-C comparison):**  
  - **LOW (B < C):** `[ 0, 0, +1, -1 ]`  
    *Example:* Steps 3–5 (e.g., before [6,8,11,7] → after [6,8,12,6]).  
    C increases by 1, D decreases by 1.  

- **V3 (C-D comparison):**  
  - **HIGH (C > D):** `[ 0, +1, -1, 0 ]`  
    *Example:* Steps 1, 7, 8 (e.g., before [7,7,11,7] → after [7,8,10,7]).  
    B increases by 1, C decreases by 1.  

**Unresolved Cases:**  
- **V1 (EQUAL, HIGH):** No observed cases where A = B or A > B.  
- **V2 (EQUAL, HIGH):** No observed cases where B = C or B > C.  
- **V3 (EQUAL, LOW):** No observed cases where C = D or C < D.  

**Trajectory Evidence:**  
- Trajectory H04 successfully reached the goal `[5,10,13,4]` using the above rules.  
- All observed steps align with the inferred change vectors.  

**Note:** These rules apply to the observed cases but cannot generalize to untested scenarios (e.g., EQUAL or reversed comparisons). Alternative explanations for untested cases remain possible.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Increases C by +1 (e.g., step 1: [5,3,4,4] → [5,3,5,4]).
   - **HIGH (C > D):** Increases B by +1, decreases C by -1 (e.g., step 2: [5,3,5,4] → [5,4,4,4]).

2. **V1 (A-B Valve):**
   - **HIGH (A > B):** Decreases A by -1, increases C by +1, decreases D by -1 (e.g., step 3: [5,4,4,4] → [4,4,5,3]).
   - **EQUAL (A = B):** Decreases A by -1 (e.g., step 4: [4,4,5,3] → [3,4,5,3]).

**Unresolved Cases:**
- **V1 (LOW, A < B):** No observed examples in trajectory H05.
- **V2 (B-C Valve):** No steps involving V2 in this trajectory.
- **V3 (LOW, C < D):** No observed examples in trajectory H05.

**Observations:**
- Trajectory H05 confirms specific delta patterns for V1 (HIGH/EQUAL) and V3 (EQUAL/HIGH).
- Alternative explanations for untested cases (e.g., V1 LOW, V2) remain possible due to insufficient data.

**Applicability:**
- Rules derived from H05 apply to the observed comparison cases but cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When opening a valve, the following changes occur based on the comparison between connected tanks:  
- **V1 (A-B):** If A < B (LOW), subtract 1 from A and add 1 to C. (Observed in trajectory H06 steps 1 and 4.)  
- **V2 (B-C):** If B > C (HIGH), add 1 to A, subtract 1 from B, and subtract 1 from D. (Observed in trajectory H06 step 2.)  
- **V3 (C-D):** If C < D (LOW), add 1 to A and B, subtract 1 from C. (Observed in trajectory H06 step 3.)  

Unresolved cases: The effects of other comparison cases (e.g., V1 when A > B, V2 when B < C, V3 when C > D) are not tested in the provided trajectory and cannot be generalized from this data.  

**Trajectory Evidence:**  
- **H06** confirms the rules for V1 (LOW), V2 (HIGH), and V3 (LOW).  
- No evidence rules out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Supported Rules:**
1. **V1 (A & B) - EQUAL comparison**:  
   - **Observation**: In step 2, when A=B=8 (EQUAL), opening V1 caused A to decrease by 1 (delta: [-1, 0, 0, 0]).  
   - **Applicability**: Confirmed by trajectory H07 step 2.

2. **V3 (C & D) - HIGH comparison**:  
   - **Observation**: In steps 3 and 6, when C > D (e.g., 6 > 5 or 6 > 4), opening V3 caused B to increase by 1 and C to decrease by 1 (delta: [0, +1, -1, 0]).  
   - **Applicability**: Confirmed by trajectory H07 steps 3 and 6.

3. **V3 (C & D) - EQUAL comparison**:  
   - **Observation**: In step 4, when C=D=5 (EQUAL), opening V3 caused C to increase by 1 (delta: [0, 0, +1, 0]).  
   - **Applicability**: Confirmed by trajectory H07 step 4.

**Unresolved Cases:**
- **V2 (B & C) - HIGH comparison**:  
  - **Inconsistency**: In step 1 (B=9, C=6), delta was [1, -1, -1, -1], but in step 5 (B=9, C=6), delta was [1, -1, 0, -1]. This suggests no fixed rule for V2 in HIGH case.  
  - **Evidence**: Trajectory H07 steps 1 and 5 rule out a consistent delta for V2-HIGH.  

**Alternative Explanations:**  
- The observed changes for V2 may depend on unmeasured factors (e.g., prior state or other valves), but the evidence here does not confirm a fixed rule.  
- The trajectory does not test V2-Low or V2-EQUAL cases, leaving them unverified.  

**Conclusion:**  
The rules for V1-EQUAL and V3-HIGH/EQUAL are supported by the trajectory. V2-HIGH remains unresolved due to inconsistent deltas. Future tasks should validate V2-HIGH and test unobserved cases (e.g., V2-Low, V2-EQUAL).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Delta Rules from Trajectory H08

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
     *(Observed in step 1 and 5 of H08)*
   - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`  
     *(Observed in step 7 of H08)*

2. **V2 (B-C comparison):**
   - **LOW (B < C):** Delta = `[0, 0, +1, -1]`  
     *(Observed in steps 2 and 4 of H08)*

3. **V3 (C-D comparison):**
   - **HIGH (C > D):** Delta = `[0, +1, -1, 0]`  
     *(Observed in steps 3 and 6 of H08)*

**Applicability:**  
These deltas apply when the specified valve is opened **exactly once** and the comparison case matches the observed conditions in trajectory H08. For example, V1’s `[-1, 0, +1, -1]` delta is valid when A > B, and V2’s `[0, 0, +1, -1]` delta applies when B < C.

**Unresolved Cases:**  
- **V1 in LOW (A < B):** No evidence in H08.  
- **V2 in HIGH (B > C) or EQUAL (B = C):** Not tested.  
- **V3 in LOW (C < D) or EQUAL (C = D):** Not tested.  

**Trajectory Evidence:**  
- H08 confirms deltas for V1 (HIGH/EQUAL), V2 (LOW), and V3 (HIGH).  
- All changes are applied simultaneously, with levels clamped to zero if negative.  

**Note:** A single trajectory cannot establish universal rules. These deltas are specific to the observed conditions in H08 and may vary in other scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
1. **V2 (B-C) in LOW case (B < C):**  
   - Change vector: `[0, 0, +1, -1]`  
   - Observed in steps: H09 (initial to [8,3,6,9], then [6,4,8,6], etc.)  
   - Confirmed by consistent application of this delta when B < C.

2. **V1 (A-B) in HIGH case (A > B):**  
   - Change vector: `[-1, 0, +1, -1]`  
   - Observed in steps: H09 (from [8,3,6,9] → [7,3,7,8] and [7,3,7,8] → [6,3,8,7]).  
   - Confirmed by matching deltas when A > B.

3. **V3 (C-D) in HIGH case (C > D):**  
   - Change vector: `[0, +1, -1, 0]`  
   - Observed in step: H09 (from [6,3,8,7] → [6,4,7,7]).  
   - Confirmed by the delta when C > D.

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in LOW/EQUAL) are **untested** in this trajectory.  
- No evidence rules out these possibilities, but they are not supported by the observed data.

**Applicability:**  
- Use the confirmed rules for the observed comparison cases (e.g., V2 LOW, V1 HIGH, V3 HIGH).  
- Avoid assuming behavior for untested cases (e.g., V2 when B ≥ C).  

**Cited Trajectory:** H09 (steps 1–8).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Effects from Trajectory H10

**Supported Rules:**
- **V1 (A-B) HIGH (A > B):**  
  Apply delta `[-1, 0, +1, -1]` to tanks [A, B, C, D].  
  *Observed in step 1 of H10: [8,4,2,10] → [7,4,3,9].*

- **V2 (B-C) HIGH (B > C):**  
  Apply delta `[+1, -1, 0, -1]` to tanks [A, B, C, D].  
  *Observed in step 3 of H10: [8,5,2,9] → [9,4,2,8].*

- **V3 (C-D) LOW (C < D):**  
  Apply delta `[+1, +1, -1, 0]` to tanks [A, B, C, D].  
  *Observed in steps 2 and 4 of H10: [7,4,3,9] → [8,5,2,9] and [9,4,2,8] → [10,5,1,8].*

**Applicability:**  
These rules are confirmed by the trajectory H10. The observed changes align with the valve-comparison cases and their associated delta vectors.

**Unresolved Cases:**  
- No evidence for V1 (EQUAL/LOW), V2 (EQUAL/LOW), or V3 (HIGH/EQUAL).  
- Other scenarios (e.g., V2 in LOW) remain untested in this instance.

**Note:** A single example (H10) confirms these rules but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Established Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
    *(Observed in step 2: A=6→5, B=5→5, C=4→5, D=4→3)*  
  - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`  
    *(Observed in step 3: A=5→4, B=5→5, C=5→5, D=3→3)*  
  - **LOW (A < B):** Delta = `[-1, 0, +1, 0]`  
    *(Observed in step 4: A=4→3, B=5→5, C=5→6, D=3→3)*  

- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, +1, -1, 0]`  
    *(Observed in step 1: A=6→6, B=4→5, C=5→4, D=4→4)*  

**Unresolved Cases:**  
- **V3 (C-D):** No evidence for EQUAL (C=D) or LOW (C < D) cases.  
- **V2 (B-C):** No observations in this trajectory.  

**Evidence Source:**  
Trajectory `H11` confirms the above rules for V1 and V3 in specific comparison cases. Other possibilities remain untested.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Effects from Trajectory H12

**Observed Rules:**
- **V2 (B-C Valve):**
  - **HIGH (B > C):** `[+1, -1, 0, -1]` (e.g., Step 1: [7,4,2,8] → [8,3,2,7]).
  - **EQUAL (B = C):** `[0, 0, +1, 0]` (e.g., Step 3: [9,2,2,6] → [9,2,3,6]).
  - **LOW (B < C):** `[0, 0, +1, -1]` (e.g., Step 4: [9,2,3,6] → [9,2,4,5]).
- **V3 (C-D Valve):**
  - **LOW (C < D):** `[+1, +1, -1, 0]` (e.g., Step 5: [9,2,4,5] → [10,3,3,5]).

**Unresolved Cases:**
- **V3 (C-D Valve):** No evidence for **HIGH (C > D)** or **EQUAL (C = D)** cases. These remain untested.

**Applicability:**
- The observed rules apply to the comparison states directly inferred from the trajectory. For example, V2’s HIGH case is confirmed by B=4 > C=2 in Step 1.
- The terminal outcome (reward=0) indicates the goal was not reached despite correct individual steps (e.g., Step 5’s V3 action aligns with the LOW rule).

**Evidence Cited:**
- Trajectory H12, Steps 1–5.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**

1. **V3 (C-D comparison):**
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Example: Step 1: [9,8,5,4] → [9,9,4,4].*
   - **EQUAL (C = D):** `[0, 0, +1, 0]`  
     *Example: Step 2: [9,9,4,4] → [9,9,5,4].*

2. **V1 (A-B comparison):**
   - **EQUAL (A = B):** `[-1, 0, 0, 0]`  
     *Example: Step 3: [9,9,5,4] → [8,9,5,4].*
   - **LOW (A < B):** `[-1, 0, +1, 0]`  
     *Example: Step 6: [8,10,5,4] → [7,10,6,4].*

**Unresolved Cases:**
- **V1 (HIGH, A > B):** No observed data; behavior unknown.
- **V3 (LOW, C < D):** No observed data; behavior unknown.
- **V2:** No observed actions; rules undetermined.

**Trajectory Evidence:**
- **H13** confirms the above rules for V1 (EQUAL/LOW) and V3 (HIGH/EQUAL).  
- No contradictions in the observed steps.  
- Other possibilities (e.g., V1 HIGH, V3 LOW) remain untested.  

**Application Guidance:**  
Apply the observed rules for V1 and V3 when their respective comparison cases match the observed conditions. Avoid assuming rules for untested scenarios (e.g., V2, V1 HIGH, V3 LOW).
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
1. **V1 (A-B)**:
   - **EQUAL (A = B)**: `[A-1, B+0, C+0, D+0]`  
     *Evidence*: Step 1 (before [4,4,10,9] → after [3,4,10,9]).
   - **LOW (A < B)**: `[A-1, B+0, C+1, D+0]`  
     *Evidence*: Steps 3, 4, 6 (e.g., before [3,5,9,9] → after [2,5,10,9]).

2. **V3 (C-D)**:
   - **HIGH (C > D)**: `[A+0, B+1, C-1, D+0]`  
     *Evidence*: Step 2 (before [3,4,10,9] → after [3,5,9,9]).

3. **V2 (B-C)**:
   - **LOW (B < C)**: `[A+0, B+0, C+1, D-1]`  
     *Evidence*: Steps 5 and 7 (e.g., before [1,5,12,8] → after [1,5,13,7]).

**Unresolved Cases:**
- **V1**: No evidence for **HIGH (A > B)**.
- **V2**: No evidence for **EQUAL (B = C)** or **HIGH (B > C)**.
- **V3**: No evidence for **EQUAL (C = D)** or **LOW (C < D)**.

**Application Note:** These rules apply only to the comparison cases observed in H14. Other scenarios (e.g., V1 in HIGH, V3 in LOW) remain untested and may behave differently. Use the above patterns for matching conditions, but avoid assuming universal rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules from Trajectory H15:**
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Applies delta `[-1, 0, +1, -1]` to tanks [A, B, C, D].  
     *Evidence:* Step 1 and 3 (before states [8,5,8,7] and [7,6,8,6] → after states [7,5,9,6] and [6,6,9,5]).  

2. **V3 (C-D comparison):**  
   - **HIGH (C > D):** Applies delta `[0, +1, -1, 0]` to tanks [A, B, C, D].  
     *Evidence:* Steps 2, 5–8 (before states [7,5,9,6], [6,6,10,4], etc. → after states [7,6,8,6], [6,7,9,4], etc.).  

3. **V2 (B-C comparison):**  
   - **LOW (B < C):** Applies delta `[0, 0, +1, 0]` to tanks [A, B, C, D].  
     *Evidence:* Step 4 (before [6,6,9,4] → after [6,6,10,4]).  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No observations.  
- **V1 LOW (A < B):** No observations.  
- **V2 HIGH (B > C):** No observations.  
- **V2 EQUAL (B = C):** No observations.  
- **V3 EQUAL (C = D):** No observations.  
- **V3 LOW (C < D):** No observations.  

**Application:**  
Use the observed deltas for the tested comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 EQUAL or V3 LOW). For example, if V1 is HIGH, apply `[-1, 0, +1, -1]` to all tanks. If V2 is LOW, apply `[0, 0, +1, 0]`. Unseen cases remain untested.  

**Trajectory ID:** H15.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve V1 Behavior Based on A-B Comparison

**Observed Rules:**
- When **V1** is opened, the change in tank levels depends on the comparison between **A** and **B** (V1's assigned tanks) **before** the valve opens:
  - **HIGH** (A > B): Apply delta `[-1, 0, +1, -1]` (A↓1, B→, C↑1, D↓1).
  - **EQUAL** (A = B): Apply delta `[-1, 0, 0, 0]` (A↓1, others unchanged).
  - **LOW** (A < B): Apply delta `[-1, 0, +1, 0]` (A↓1, C↑1, others unchanged).

**Evidence:**
- Trajectory **H16** confirms these deltas for all three comparison cases during four consecutive V1 openings. For example:
  - Step 1: A=5, B=3 (HIGH) → delta `[-1, 0, +1, -1]`.
  - Step 3: A=3, B=3 (EQUAL) → delta `[-1, 0, 0, 0]`.
  - Step 4: A=2, B=3 (LOW) → delta `[-1, 0, +1, 0]`.

**Unresolved Cases:**
- This trajectory does not test other valves (V2, V3) or alternative scenarios for V1 (e.g., different initial levels). Thus, the rules for other valves or edge cases (e.g., negative levels) remain untested. 

**Conclusion:**
The observed behavior of V1 aligns with the derived rules. However, further evidence is needed to generalize these rules beyond this specific trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects from Observed Trajectory H17

**Supported Rules:**
1. **V3 (C-D Valve) - EQUAL Case:**  
   - When **C = D**, opening **V3** increases **C** by 1 and leaves others unchanged: `[0, 0, +1, 0]`.  
   - *Evidence:* Step 1 (`[2,7,2,2]` → `[2,7,3,2]`), Step 5 (`[1,9,2,2]` → `[1,9,3,2]`).

2. **V3 (C-D Valve) - HIGH Case:**  
   - When **C > D**, opening **V3** increases **B** by 1 and decreases **C** by 1: `[0, +1, -1, 0]`.  
   - *Evidence:* Step 2 (`[2,7,3,2]` → `[2,8,2,2]`), Step 4 (`[1,8,3,2]` → `[1,9,2,2]`).

3. **V1 (A-B Valve) - LOW Case:**  
   - When **A < B**, opening **V1** decreases **A** by 1 and increases **C** by 1: `[-1, 0, +1, 0]`.  
   - *Evidence:* Step 3 (`[2,8,2,2]` → `[1,8,3,2]`).

**Unresolved Cases:**  
- **V1 (A-B Valve):** No observed data for **EQUAL** (A=B) or **HIGH** (A>B) cases.  
- **V3 (C-D Valve):** No observed data for **LOW** (C < D) case.  
- **V2 (B-C Valve):** No steps in the trajectory involve V2, so its rules are entirely untested.

**Conclusion:**  
The trajectory confirms specific effects for **V1 (LOW)** and **V3 (EQUAL/HIGH)**. Other valve/comparison combinations remain unverified and require further testing.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Observed Trajectory H18

**Supported Rules:**
- **V1 (A-B comparison):**  
  When **A > B (HIGH)**, apply delta `[-1, 0, +1, -1]`.  
  *Observed in steps 1 and 2 of H18.*  

- **V3 (C-D comparison):**  
  - When **C > D (HIGH)**, apply delta `[0, +1, -1, 0]`.  
    *Observed in step 3 of H18.*  
  - When **C = D (EQUAL)**, apply delta `[0, 0, +1, 0]`.  
    *Observed in step 4 of H18.*  

- **V2 (B-C comparison):**  
  When **B > C (HIGH)**, apply delta `[+1, -1, 0, -1]`.  
  *Observed in step 6 of H18.*  

**Unresolved Cases:**  
- No evidence for **V1** when A < B (LOW) or A = B (EQUAL).  
- No evidence for **V2** when B < C (LOW) or B = C (EQUAL).  
- No evidence for **V3** when C < D (LOW).  

**Conclusion:**  
The trajectory confirms specific valve rules for HIGH comparisons but does not test other cases. Apply observed deltas only for the confirmed comparison cases.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action and Water Level Changes

**Supported Rules:**

1. **V1 (A-B) when A < B (LOW):**  
   - **Delta:** `[ -1, 0, +1, 0 ]`  
   - **Observation:** Steps 2 and 5 show consistent changes: A decreases by 1, C increases by 1, B and D unchanged.  
   - **Applicability:** Confirmed by trajectory H19 steps 2, 5, and 6 (clamped to zero for A in step 6).  

2. **V2 (B-C) when B < C (LOW):**  
   - **Delta:** `[ 0, 0, +1, -1 ]`  
   - **Observation:** Step 3 and 7 show B unchanged, C increases by 1, D decreases by 1.  
   - **Applicability:** Confirmed by trajectory H19 steps 3 and 7.  

3. **V3 (C-D) when C > D (HIGH):**  
   - **Delta:** `[ 0, +1, -1, 0 ]`  
   - **Observation:** Step 1 shows B increases by 1, C decreases by 1, others unchanged.  
   - **Unresolved Case:** Step 4 (before `[1,7,7,3]`, valve V3, after `[1,7,7,3]`) contradicts this rule. Applying `[0, +1, -1, 0]` would yield `[1,8,6,3]`, but the recorded after state is unchanged. This may indicate a data inconsistency or an untested condition (e.g., D=3 being a boundary case).  

**Unresolved Cases:**  
- **V3 (HIGH) in step 4:** The observed no-change result does not align with the derived rule. This could reflect a data error, a missing rule variant, or a scenario where the delta vector is context-dependent (e.g., D=3 triggers a different behavior).  

**Conclusion:**  
The rules for V1 (LOW) and V2 (LOW) are strongly supported by the trajectory. V3 (HIGH) shows a conflict in step 4, requiring further investigation. For now, apply the derived deltas for V1 and V2, and treat V3 (HIGH) with caution, noting the discrepancy.  

**Cited Trajectory IDs:**  
- H19 (steps 1–7) for all observations.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Operation Effects Based on Tank Comparisons

**Supported Rules:**
1. **V2 (B-C Valve):** When B is **LOW** compared to C (B < C), the change vector is `[0, 0, +1, -1]`.  
   - Observed in steps: H20 (steps 1, 3, 5, 6).  
   - Example: `[7,6,10,5]` → `[7,6,11,4]` (B=6 < C=10).

2. **V3 (C-D Valve):** When C is **HIGH** compared to D (C > D), the change vector is `[0, +1, -1, 0]`.  
   - Observed in steps: H20 (steps 2, 4).  
   - Example: `[7,6,11,4]` → `[7,7,10,4]` (C=11 > D=4).

3. **V1 (A-B Valve):** When A is **LOW** compared to B (A < B), the change vector is `[-1, 0, +1, 0]`.  
   - Observed in step: H20 (step 8).  
   - Example: `[7,8,13,0]` → `[6,8,14,0]` (A=7 < B=8).

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., B=C, C=D, A=B) are untested in this trajectory. No evidence rules them out, but their effects remain unknown.  
- **HIGH comparisons for V2 (B > C)** and **LOW comparisons for V3 (C < D)** are not observed here.  

**Trajectory Evidence:**  
- H20 steps confirm the above rules apply when comparisons are LOW for V2/V1 and HIGH for V3.  
- No contradictions in observed transitions.  

**Conclusion:**  
Apply the inferred change vectors for V1, V2, and V3 based on tank comparisons. Avoid assuming EQUAL or unobserved comparison cases.
</trajectory_skill>