<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V2 (B-C):**  
  - If **B = C** (EQUAL), apply `[+1, 0, 0, 0]` (A increases by 1).  
  - If **B > C** (HIGH), apply `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).  
- **V3 (C-D):**  
  - If **C > D** (HIGH), apply `[0, +1, -1, +1]` (B increases by 1, C decreases by 1, D increases by 1).  
  - If **C < D** (LOW), apply `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).  
- **V1 (A-B):**  
  - If **A > B** (HIGH), apply `[+1, 0, -1, 0]` (A increases by 1, C decreases by 1).  

**Applicability:**  
These rules are derived from **trajectory H01**, where:  
- V2 was opened during **EQUAL** (B=3, C=3) and **HIGH** (B=5, C=2) comparisons.  
- V3 was opened during **HIGH** (C=3, D=2) and **LOW** (C=2, D=3) comparisons.  
- V1 was opened during **HIGH** (A=11, B=5) comparison.  

**Unresolved Cases:**  
- **V2** when **B < C** (LOW) or **C = D** (EQUAL for V3).  
- **V1** when **A < B** or **A = B**.  

**Observation:**  
The trajectory confirms specific delta vectors for tested comparison cases but does not rule out alternative behaviors for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**
- **V1 (A-B):**  
  - If **A < B (LOW)**, apply delta `[-1, 0, 0, 0]` (e.g., step 1, 3).  
  - If **A == B (EQUAL)**, apply delta `[0, -1, -1, 0]` (e.g., step 6).  

- **V2 (B-C):**  
  - If **B < C (LOW)**, apply delta `[1, 0, -1, -1]` (e.g., step 4).  

- **V3 (C-D):**  
  - If **C == D (EQUAL)**, apply delta `[1, 0, 0, 0]` (e.g., step 2, 5).  

**Applicability:**  
These rules apply when the valve is opened **exactly once** and the comparison case matches the observed conditions in trajectory H02.  

**Unresolved Cases:**  
- **V1:** No evidence for **HIGH** (A > B) case.  
- **V2:** No evidence for **HIGH** (B > C) or **EQUAL** (B == C) cases.  
- **V3:** No evidence for **HIGH** (C > D) or **LOW** (C < D) cases.  

**Observations from H02:**  
- Confirmed deltas for **V1 (LOW/EQUAL)**, **V2 (LOW)**, and **V3 (EQUAL)**.  
- No conflicting evidence found for the tested cases.  

**Note:** These rules are **specific to the observed trajectory**. Other scenarios (e.g., V1 HIGH) require further testing to confirm.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Skill: Valve Action Effects from Trajectory H03

**Supported Rules:**
1. **V1 (A-B):** When A is LOW compared to B (A < B), opening V1 decreases A by 1.  
   - Observed in steps 3 and 4 (before: [4,10,2,2] → [3,10,2,2], and [3,10,2,2] → [2,10,2,2]).

2. **V3 (C-D):**  
   - If C = D (EQUAL), opening V3 increases A by 1.  
     - Observed in steps 1, 2, and 5 (before: [2,10,2,2] → [3,10,2,2], etc.).  
   - If C > D (HIGH), opening V3 increases B by 1, decreases C by 1, and increases D by 1.  
     - Observed in step 7 (before: [3,10,3,1] → [3,11,2,2]).

3. **V2 (B-C):** When B > C (HIGH), opening V2 has no effect on all tanks.  
   - Observed in step 6 (before: [3,10,3,1] → [3,10,3,1]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or HIGH (A > B) scenarios.  
- V2 in EQUAL (B = C) or LOW (B < C) scenarios.  
- V3 in LOW (C < D) scenarios.  

**Evidence:**  
- Trajectory H03 confirms the above rules for tested cases but does not rule out alternative behaviors for untested comparisons.  
- No contradictions in observed transitions.  
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Effects from Trajectory H04

**Supported Rules:**
1. **V3 (C vs D) - LOW (C < D):**  
   - **Delta:** `[0, +1, 0, -1]`  
   - **Evidence:** Observed in steps 1 and 2 of H04. When C < D, opening V3 increases B by 1 and decreases D by 1.  
   - **Applicability:** Confirmed for this case.  

2. **V2 (B vs C) - HIGH (B > C):**  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Evidence:** Observed in steps 3–7 of H04. When B > C, opening V2 increases C by 1 and decreases D by 1.  
   - **Applicability:** Confirmed for this case.  

3. **V2 (B vs C) - EQUAL (B = C):**  
   - **Delta:** `[+1, 0, 0, 0]`  
   - **Evidence:** Observed in step 8 of H04. When B = C, opening V2 increases A by 1.  
   - **Applicability:** Confirmed for this case, but only one example exists.  

**Unresolved Cases:**
- **V2 (B vs C) - LOW (B < C):** No data in H04.  
- **V3 (C vs D) - HIGH (C > D) or EQUAL (C = D):** No data in H04.  
- **V1 (A vs B):** Not used in H04.  

**Conclusion:**  
The trajectory supports specific valve rules for V2 and V3 in observed comparison cases. However, other cases (e.g., V2 LOW, V3 HIGH/EQUAL) remain untested. The EQUAL case for V2 is provisionally supported but requires further validation.  

**Trajectory ID:** H04  
**Observations:** Confirmed deltas for V3 LOW and V2 HIGH/EQUAL. Unresolved cases for V2 LOW and V3 HIGH/EQUAL.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V2 (B & C):**
  - **LOW (B < C):** Apply delta `[+1, 0, -1, -1]` (observed in H05 step 1: A↑, C↓, D↓).
  - **HIGH (B > C):** Apply delta `[0, 0, +1, -1]` (observed in H05 step 4: C↑, D↓).
- **V3 (C & D):**
  - **LOW (C < D):** Apply delta `[0, +1, 0, -1]` (observed in H05 step 3: B↑, D↓).
  - **HIGH (C > D):** Apply delta `[0, +1, -1, +1]` (observed in H05 step 2: B↑, C↓, D↑).

**Unresolved Cases:**
- **EQUAL (B = C for V2, C = D for V3):** No evidence from H05 steps. Delta vectors for these cases are unknown.

**Applicability:**
- Rules apply when the specified valve is opened and the comparison case matches the observed state (e.g., V2 for B vs. C, V3 for C vs. D).
- Changes to tanks not directly connected to the valve (e.g., A for V2, B for V3) are inferred from the observed deltas.

**Citations:**
- H05 step 1: `[9,5,8,7]` → `[10,5,7,6]` (V2, B < C).
- H05 step 2: `[10,5,7,6]` → `[10,6,6,7]` (V3, C > D).
- H05 step 3: `[10,6,6,7]` → `[10,7,6,6]` (V3, C < D).
- H05 step 4: `[10,7,6,6]` → `[10,7,7,5]` (V2, B > C).
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
### Skill: Valve Action Effects from Trajectory H06

**Observed Rules:**
1. **V1 (A-B Valve):**
   - **EQUAL (A = B):** Applies `[0, -1, -1, 0]` (B and C decrease by 1).
   - **HIGH (A > B):** Applies `[1, 0, -1, +1]` (A and D increase by 1, C decreases by 1).
2. **V2 (B-C Valve):**
   - **HIGH (B > C):** Applies `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).
   - **EQUAL (B = C):** Applies `[1, 0, 0, 0]` (A increases by 1).

**Applicability:**
- These rules were confirmed in **trajectory H06** through observed transitions (e.g., steps 1–5). For example, opening **V1** when A = B (step 1) and **V2** when B > C (step 2) produced the recorded deltas.

**Unresolved Cases:**
- **V3 (C-D Valve):** Not tested in this trajectory; its rules remain unknown.
- **Other comparison cases for V1/V2** (e.g., V1 when B > A, V2 when C > B) are untested and cannot be inferred from this data alone.

**Note:** A single trajectory provides evidence for these specific conditions but does not establish universal rules. Alternative explanations for unobserved cases are possible.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** (A = B): `[0, -1, -1, 0]` (observed in step 1).  
  - **HIGH** (A > B): `[1, 0, -1, 1]` (observed in step 3).  
- **V2 (B-C):**  
  - **EQUAL** (B = C): `[1, 0, 0, 0]` (observed in step 2).  
  - **HIGH** (B > C): `[0, 0, +1, -1]` (observed in step 5).  
- **V3 (C-D):**  
  - **LOW** (C < D): `[0, +1, 0, -1]` (observed in steps 4 and 6).  

**Unresolved Cases:**  
- **V1** when **LOW** (A < B) and **V2** when **LOW** (B < C) are untested.  
- **V3** when **EQUAL** (C = D) or **HIGH** (C > D) are untested.  

**Observations:**  
Trajectory H07 confirms the rules above via step-by-step transitions. For example, opening **V1** when A = B reduces B and C by 1 (step 1), while opening **V2** when B = C increases A by 1 (step 2).  

**Limitations:**  
No evidence rules out alternative deltas for untested comparison cases (e.g., V1 on LOW). Always/never claims cannot be made without further data.  

**Applicability:**  
Use these deltas for the observed comparison cases. For untested cases, apply caution or gather additional evidence.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects on Tank Levels

**Observed Rules from Trajectory H08:**

1. **Valve V2 (B & C):**
   - **LOW Case (B < C):**  
     Change vector: `[+1, 0, -1, -1]`  
     *Example:* Step 1: `[4,2,3,9]` → `[5,2,2,8]`  
     *Observation:* Increases A by 1, decreases C and D by 1.
   - **EQUAL Case (B == C):**  
     *Unresolved Case:* Two conflicting observations:  
     - `[+1, 0, 0, 0]` (Step 2: `[5,2,2,8]` → `[6,2,2,8]`)  
     - `[0, 0, 0, 0]` (Step 4: `[7,2,2,8]` → `[7,2,2,8]`)  
     *Conclusion:* The EQUAL case may have variable effects, but `[+1, 0, 0, 0]` is supported by Step 2.

2. **Valve V1 (A & B):**
   - **HIGH Case (A > B):**  
     Change vector: `[+1, 0, -1, +1]`  
     *Example:* Step 3: `[6,2,2,8]` → `[7,2,1,9]`  
     *Observation:* Increases A and D, decreases C.

3. **Valve V3 (C & D):**
   - **LOW Case (C < D):**  
     *Untested Case:* Only observed in Step 5: `[7,3,2,7]` → `[7,3,2,7]` (no change).  
     *Hypothesis:* No effect, but further evidence is needed.

**Unresolved Cases:**  
- V2's EQUAL case behavior (conflicting deltas).  
- V3's effect when C < D (only zero change observed).  

**Applicability:**  
- Supported rules apply to the observed comparison cases.  
- Unresolved cases remain untested and require further data to confirm.  

**Cited Trajectory:**  
- H08: Steps 1–2 (V2 LOW/EQUAL), Step 3 (V1 HIGH), Step 5 (V3 LOW).
</trajectory_skill>

<trajectory_skill id="H09">


**Skill: Valve Actions Based on Comparison Cases**  

Observed rules from trajectory **H09**:  
- **V2 (B vs C)**:  
  - **HIGH** (B > C): Delta `[0, 0, +1, -1]` (Steps 1, 2, 5).  
- **V3 (C vs D)**:  
  - **LOW** (C < D): Delta `[0, +1, 0, -1]` (Steps 3, 4).  
  - **HIGH** (C > D): Delta `[0, +1, -1, +1]` (Step 6).  
- **V1 (A vs B)**:  
  - **LOW** (A < B): Delta `[-1, 0, 0, 0]` (Step 8).  

**Unresolved Cases**:  
- No observations for **EQUAL** comparisons (e.g., B = C, C = D, A = B).  
- No tested rules for **V1** when A ≥ B or **V2/V3** in other scenarios.  

**Evidence Rules Out**:  
- For tested cases (e.g., V2 HIGH), other delta patterns (e.g., `[0, +1, ...]`) are invalid.  
- The observed deltas are consistent across all instances of the same valve/comparison case.  

Apply these deltas when the respective comparison cases are confirmed. Avoid assuming rules for untested scenarios (e.g., EQUAL cases).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A-B comparison):**
   - **LOW (A < B):** Apply delta `[-1, 0, 0, 0]` (A decreases by 1).
   - **EQUAL (A = B):** Apply delta `[0, -1, -1, 0]` (B and C decrease by 1).

2. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply delta `[1, 0, 0, 0]` (A increases by 1).

**Evidence:**
- Trajectory **H10** confirms these rules:
  - Step 1: V1 on `[6,7,6,6]` (LOW) → `[-1,0,0,0]`.
  - Step 4: V1 on `[7,7,6,6]` (EQUAL) → `[0,-1,-1,0]`.
  - Steps 2 and 3: V3 on `[6,6]` (EQUAL) → `[1,0,0,0]`.

**Unresolved Cases:**
- **V1 (HIGH: A > B)** and **V3 (HIGH/LOW: C ≠ D)** are untested in this trajectory.
- **V2** (B-C comparison) is not used in H10, so its rules remain unknown.

**Applicability:**
- Use the observed rules for V1 (LOW/EQUAL) and V3 (EQUAL) in future tasks. Avoid assuming rules for untested cases (e.g., V1 HIGH, V3 non-EQUAL, or V2).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules from Trajectory H11

**Observed Rules:**
1. **V2 (B-C Valve):**  
   - **Case:** B > C (HIGH)  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Evidence:** Step 1: `[8,7,4,2]` → `[8,7,5,1]` (C↑1, D↓1).

2. **V3 (C-D Valve):**  
   - **Case:** C > D (HIGH)  
   - **Delta:** `[0, +1, -1, +1]`  
   - **Evidence:** Step 2: `[8,7,5,1]` → `[8,8,4,2]` (B↑1, C↓1, D↑1).

3. **V1 (A-B Valve):**  
   - **Case 1:** A = B (EQUAL)  
     - **Delta:** `[0, -1, -1, 0]`  
     - **Evidence:** Step 3: `[8,8,4,2]` → `[8,7,3,2]` (B↓1, C↓1).  
   - **Case 2:** A > B (HIGH)  
     - **Delta:** `[+1, 0, -1, +1]`  
     - **Evidence:** Step 4: `[8,7,3,2]` → `[9,7,2,3]` (A↑1, C↓1, D↑1).

**Unresolved Cases:**  
- **V1 (LOW case: A < B):** Not tested in this trajectory.  
- **V2 (EQUAL/LOW cases):** Not tested.  
- **V3 (EQUAL/LOW cases):** Not tested.  

**Conclusion:** The observed rules align with the trajectory steps. However, untested cases (e.g., V1 in LOW) remain speculative. Use the confirmed deltas for the tested comparison cases.  

**Trajectory ID:** H11
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action and Level Change Rules

**Observed Rules from Trajectory H12:**
1. **V3 (C-D comparison):**
   - **LOW (C < D):** `[0, +1, 0, -1]` (B increases, D decreases).
   - **EQUAL (C = D):** `[0, 0, 0, 0]` (no change).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** `[+1, 0, 0, 0]` (A increases).

3. **V1 (A-B comparison):**
   - **LOW (A < B):** `[-1, 0, 0, 0]` (A decreases).

**Applicability:**
- These deltas apply when the specified valve is opened and the comparison case matches the observed state.
- **Untested Cases:** Rules for other comparison cases (e.g., V1 in HIGH, V2 in HIGH/LOW, V3 in HIGH) are not validated here.

**Unresolved Cases:**
- No evidence for valve actions in other comparison scenarios (e.g., V1 when A > B or A = B).
- No data on how valves behave when their assigned tanks are in HIGH or unequal states.

**Cited Trajectory:** H12 (steps 1–5).  
**Supported Rule:** Valve-specific delta vectors depend on the comparison case of their assigned tanks.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Effects from Observed Trajectory H13

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[+1, 0, -1, +1]` (observed in steps 2 and 6).  
- **V2 (B-C):**  
  - **LOW (B < C):** `[+1, 0, -1, -1]` (step 1).  
  - **EQUAL (B = C):** `[+1, 0, 0, 0]` (step 3).  
  - **HIGH (B > C):** `[0, 0, +1, -1]` (step 5).  
- **V3 (C-D):**  
  - **LOW (C < D):** `[0, +1, 0, -1]` (step 4).  

**Applicability:**  
These deltas apply to the observed comparison cases in the trajectory. For example, V2’s HIGH case (B > C) caused C to increase and D to decrease when B was higher than C.  

**Unresolved Cases:**  
- **V1:** No observations for EQUAL (A = B) or LOW (A < B).  
- **V3:** No observations for EQUAL (C = D) or HIGH (C > D).  
- **V2:** While HIGH, LOW, and EQUAL cases are covered, further testing could confirm consistency.  

**Evidence:**  
- Trajectory H13 confirms the above rules for the tested cases.  
- Unobserved cases (e.g., V1’s LOW or V3’s HIGH) remain untested and cannot be ruled out.  

**Note:** A single trajectory cannot establish universal rules, but these deltas are consistent with the observed steps. Future tasks should test unobserved scenarios.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules from Trajectory H14

**Supported Rules:**

1. **V3 (C-D) - LOW (C < D):**  
   - Delta: `[0, +1, 0, -1]`  
   - Observed in steps: 1, 3, 5.  
   - Applies when C is lower than D.

2. **V2 (B-C) - LOW (B < C):**  
   - Delta: `[+1, 0, -1, -1]`  
   - Observed in steps: 2, 4.  
   - Applies when B is lower than C.

3. **V2 (B-C) - HIGH (B > C):**  
   - Delta: `[0, 0, +1, -1]`  
   - Observed in step: 6.  
   - Applies when B is higher than C.

4. **V1 (A-B) - HIGH (A > B):**  
   - Delta: `[+1, 0, -1, +1]`  
   - Observed in step: 7.  
   - Applies when A is higher than B.

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves (V1, V2, V3) are untested.  
- **V1 (A-B) - LOW (A < B)** and **EQUAL** cases are untested.  
- **V2 (B-C) - EQUAL** case is untested.  
- **V3 (C-D) - HIGH (C > D)** and **EQUAL** cases are untested.  

**Evidence:**  
- Trajectory H14 confirms the above rules through consistent changes in steps 1–7.  
- No evidence rules out other possibilities (e.g., EQUAL cases).  

**Applicability:**  
- Use the supported rules for their specific comparison cases.  
- Avoid assuming behavior for untested cases (e.g., EQUAL, unobserved HIGH/LOW).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
1. **V3 (C and D):**
   - **HIGH (C > D):** `[0, +1, -1, +1]` (B↑1, C↓1, D↑1).  
     *Observed in H15-step1: [10,9,9,8] → [10,10,8,9].*
   - **LOW (C < D):** `[0, +1, 0, -1]` (B↑1, D↓1).  
     *Observed in H15-step2: [10,10,8,9] → [10,11,8,8].*

2. **V2 (B and C):**
   - **HIGH (B > C):** `[0, 0, +1, -1]` (C↑1, D↓1).  
     *Observed in H15-steps3,4,8: e.g., [10,11,8,7] → [10,11,9,6].*

3. **V1 (A and B):**
   - **LOW (A < B):** `[-1, 0, 0, 0]` (A↓1).  
     *Observed in H15-steps5,7: e.g., [10,11,10,6] → [9,11,10,6].*

**Unresolved Case:**  
H15-step6 (V3 HIGH) shows no change (`[9,12,9,7]` → `[9,12,9,7]`), conflicting with the expected `[0, +1, -1, +1]` delta. This may indicate an error in the trajectory or an untested edge case (e.g., zero net change due to constraints).  

**Applicability:**  
- Rules apply to the specified valve's assigned tanks (e.g., V1 affects A and B).  
- Changes are applied simultaneously to all four tanks.  
- Levels are clamped to ≥0.  

**Evidence:**  
- **H15-steps1–2:** V3 HIGH/LOW rules.  
- **H15-steps3–4,8:** V2 HIGH rule.  
- **H15-steps5,7:** V1 LOW rule.  

**Note:** The trajectory does not confirm or refute rules for other comparison cases (e.g., V3 EQUAL, V2 EQUAL, V1 HIGH). Alternative explanations remain possible for unobserved scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
1. **V1 (A-B valve)**:
   - **Comparison Case: LOW (A < B)** → Delta: `[-1, 0, 0, 0]`  
     *Applies when A < B: Decreases A by 1, leaves others unchanged.*  
     *Evidence: Step 1 of H16 ([3,5,8,8] → [2,5,8,8]).*

2. **V3 (C-D valve)**:
   - **Comparison Case: EQUAL (C = D)** → Delta: `[1, 0, 0, 0]`  
     *Applies when C = D: Increases A by 1, leaves others unchanged.*  
     *Evidence: Steps 2–4 of H16 (three applications of V3 on [2,5,8,8] → [5,5,8,8]).*

**Unresolved Cases:**
- **V1** in HIGH (A > B) or EQUAL (A = B) cases: Not tested in H16.
- **V3** in HIGH (C > D) or LOW (C < D) cases: Not tested in H16.

**Applicability:**
- Rules are specific to the observed comparison cases and valves in H16. Other scenarios (e.g., V1 in HIGH, V3 in HIGH/LOW) remain untested and require further data.  
- The trajectory’s goal ([5,5,7,7]) was not reached due to unresolved C/D adjustments (stuck at 8,8), suggesting additional rules or actions may be needed for those tanks.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action and Level Change Rules from Trajectory H17

**Supported Rules:**
1. **V3 (C-D valve)**: When **C < D (LOW)**, opening V3 increases **B by 1** and decreases **D by 1** (delta: `[0, +1, 0, -1]`).  
   - Observed in step 1: `[4,8,2,3]` → `[4,9,2,2]`.

2. **V1 (A-B valve)**: When **A < B (LOW)**, opening V1 decreases **A by 1** (delta: `[-1, 0, 0, 0]`).  
   - Observed in step 2: `[4,9,2,2]` → `[3,9,2,2]`.

3. **V2 (B-C valve)**: When **B > C (HIGH)**, opening V2 increases **C by 1** and decreases **D by 1** (delta: `[0, 0, +1, -1]`).  
   - Observed in steps 3–5: `[3,9,2,2]` → `[3,9,3,1]` → `[3,9,4,0]` → `[3,9,5,0]`.

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H17. The changes are consistent with the valve assignments and the described mechanics (simultaneous updates, zero flooring).

**Unresolved Cases:**  
- Other comparison cases for each valve (e.g., V1 when A = B or A > B, V2 when B = C or B < C, V3 when C = D or C > D) are untested in this trajectory.  
- No evidence rules out alternative change vectors for untested scenarios.  

**Conclusion:**  
The observed steps confirm the rules for V1 (LOW), V2 (HIGH), and V3 (LOW). Future tasks should test remaining comparison cases to refine the valve behavior model.  

**Trajectory Evidence:**  
- H17 steps 1–5 establish the above rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Effects from Observed Trajectory H18

**Supported Rules from Evidence:**
1. **V1 (A-B) when A < B (LOW):**  
   - Decreases A by 1, leaves others unchanged.  
   - Observed in step 4: `[4,10,3,3]` → `[4,10,3,3]` (A: 5 → 4).  

2. **V2 (B-C) when B > C (HIGH):**  
   - Increases C by 1, decreases D by 1, leaves others unchanged.  
   - Observed in steps 2, 5, 6: `[5,9,2,5]` → `[5,9,3,4]`, `[4,10,3,3]` → `[4,10,4,2]`, `[4,10,4,2]` → `[4,10,5,1]`.  

3. **V3 (C-D) when C < D (LOW):**  
   - Increases B by 1, decreases D by 1, leaves others unchanged.  
   - Observed in steps 1, 3: `[5,8,2,6]` → `[5,9,2,5]`, `[5,9,3,4]` → `[5,10,3,3]`.  

**Unresolved Cases:**  
- No data exists for V1 when A > B (HIGH) or A = B (EQUAL).  
- No data exists for V2 when B < C (LOW) or B = C (EQUAL).  
- No data exists for V3 when C > D (HIGH) or C = D (EQUAL).  

**Trajectory Evidence:**  
- All observed changes align with the rules above.  
- Unobserved cases (e.g., V2 on B=C) remain untested and cannot be ruled out.  

**Applicability:**  
- Apply the supported rules only when the comparison case matches the observed conditions.  
- Avoid assuming effects for untested cases.  

**Citations:**  
- Trajectory H18 steps 1–6 (ID: H18).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V1 (A-B)**:
   - **LOW (A < B)**: Apply delta `[-1, 0, 0, 0]` (e.g., steps 2, 5, 6).
2. **V2 (B-C)**:
   - **HIGH (B > C)**: Apply delta `[0, 0, +1, -1]` (e.g., step 3).
3. **V3 (C-D)**:
   - **HIGH (C > D)**: Apply delta `[0, +1, -1, +1]` (e.g., steps 1, 4).
   - **EQUAL (C = D)**: Apply delta `[1, 0, 0, 0]` (e.g., step 7).

**Unresolved Cases:**
- **V1**: No evidence for EQUAL (A=B) or HIGH (A > B) cases.
- **V2**: No evidence for EQUAL (B=C) or LOW (B < C) cases.
- **V3**: No evidence for LOW (C < D) case.

**Observations from H19:**
- Opening valves applies predefined delta vectors for their assigned tanks, even if unrelated tanks change (e.g., V3 affects B in HIGH case).
- Zero values are enforced if negative (e.g., step 7: A=3→4 via V3 EQUAL case).

**Untested Possibilities:**
- Other comparison cases (e.g., V1 HIGH, V2 LOW) are not confirmed by this trajectory.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill: Valve Action Rules from Trajectory H20

**Supported Rules:**
- **V1 (A-B)**: When **A > B** (HIGH), the change is **[+1, 0, -1, +1]**.  
  *Observed in steps 1, 2, 5.*  
- **V2 (B-C)**: When **B > C** (HIGH), the change is **[0, 0, +1, -1]**.  
  *Observed in steps 6, 7.*  
- **V3 (C-D)**: When **C < D** (LOW), the change is **[0, +1, 0, -1]**.  
  *Observed in steps 3, 4, 8.*  

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **EQUAL** (A=B) or **LOW** (A < B).  
- **V2 (B-C)**: No evidence for **EQUAL** (B=C) or **LOW** (B < C).  
- **V3 (C-D)**: No evidence for **EQUAL** (C=D) or **HIGH** (C > D).  

**Evidence Context:**
- The trajectory only tested **HIGH** for V1/V2 and **LOW** for V3. Other cases remain untested.  
- No contradictions in observed rules (e.g., consistent deltas across repeated actions).  

**Limitations:**
- Cannot generalize beyond observed comparison cases.  
- No data to infer behavior for EQUAL or reverse comparisons.
</trajectory_skill>