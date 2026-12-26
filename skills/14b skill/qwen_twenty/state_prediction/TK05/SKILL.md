<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[A-1, B+1, C+0, D+1]`  
  - **EQUAL (A = B):** `[A-1, B+1, C+0, D+0]`  
  - **LOW (A < B):** `[A-1, B+0, C+1, D+0]`  
  *(Observed in steps 2, 4, 5 of trajectory H01)*  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[A+0, B+0, C+1, D+0]`  
  *(Observed in step 1 of trajectory H01)*  

- **V3 (C-D):**  
  - **LOW (C < D):** `[A+0, B+0, C+1, D+1]`  
  *(Observed in step 3 of trajectory H01)*  

**Unresolved Cases:**  
- V2 (B-C) in **EQUAL** or **LOW** comparison cases.  
- V3 (C-D) in **HIGH** or **EQUAL** comparison cases.  

**Evidence:**  
Trajectory H01 confirms the above rules for V1, V2, and V3 under specific comparison cases. Other scenarios remain untested and require further observation.  

**Note:** The changes for V1 in HIGH/EQUAL/LOW cases include non-targeted tanks (e.g., D in HIGH case), suggesting broader system dynamics beyond direct valve connections.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, +1, +1]` (e.g., step 1: [6,4,2,4] → [6,3,3,5]).
  - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., step 3: [5,3,4,4] → [5,3,4,5]).
  - **HIGH (C > D):** `[0, -1, 0, -1]` (e.g., step 6: [7,3,6,5] → [7,2,6,4]).

- **V2 (B-C comparison):**
  - **EQUAL (B = C):** `[-1, 0, +1, -1]` (e.g., step 2: [6,3,3,5] → [5,3,4,4]).
  - **LOW (B < C):** `[+1, 0, +1, 0]` (e.g., steps 4–5: [5,3,4,5] → [6,3,5,5]).

**Unresolved Cases:**
- **V2 (B > C):** No evidence in this trajectory. The HIGH case for V2 remains untested.
- **V1 (A-B comparison):** Not used in this trajectory. Rules for V1 are entirely untested.

**Observations from H02:**
- V3’s rules are fully validated across all comparison cases (LOW, EQUAL, HIGH).
- V2’s rules are partially validated (EQUAL, LOW), but not HIGH.
- All changes are applied simultaneously, with levels clamped at 0 if negative.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
# Observed Valve Behavior Rules (Trajectory H03)

**Supported Rules:**
1. **V1 (A-B)**: When A < B (LOW), the change vector is `[-1, 0, +1, 0]` (A↓1, B=, C↑1, D=).
2. **V2 (B-C)**: When B < C (LOW), the change vector is `[+1, 0, +1, 0]` (A↑1, B=, C↑1, D=).
3. **V3 (C-D)**: When C < D (LOW), the change vector is `[0, -1, +1, +1]` (A=, B↓1, C↑1, D↑1).

**Applicability:**  
These rules are confirmed by the observed steps in trajectory H03 for the LOW comparison cases of each valve.

**Unresolved Cases:**  
No evidence exists for HIGH (left > right) or EQUAL (left = right) comparisons for any valve in this trajectory. These cases remain untested and cannot be generalized from this data alone.
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1.  
     *Observed in step 5: [7,7,9,0] → [6,7,9,0].*
   - **LOW (A < B):** A decreases by 1, C increases by 1.  
     *Observed in step 6: [6,7,9,0] → [5,7,10,0].*

2. **V2 (B-C):**
   - **HIGH (B > C):** C increases by 1.  
     *Observed in step 2: [8,8,7,2] → [8,8,8,2].*
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1.  
     *Observed in step 3: [8,8,8,2] → [7,8,9,1].*

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, D decreases by 1.  
     *Observed in steps 1,4,7,8 (e.g., [8,9,7,3] → [8,8,7,2]).*

**Unresolved Cases:**
- **V1 (HIGH, A > B):** No evidence in this trajectory.
- **V2 (LOW, B < C):** No evidence in this trajectory.
- **V3 (LOW, C < D):** No evidence in this trajectory.

**Conclusion:**  
The trajectory confirms rules for V1 (EQUAL/LOW), V2 (HIGH/EQUAL), and V3 (HIGH). Unobserved cases (e.g., V1 HIGH, V2 LOW, V3 LOW) remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Rules from Trajectory H05

**Supported Rules:**
1. **V1 (A-B) - HIGH (A > B):**  
   - Change vector: `[-1, +1, 0, +1]`  
   - Observed in step 1: `[5,2,2,10]` → `[4,3,2,11]`.  
   - A (5) > B (2) → HIGH → A decreases, B increases, D increases.

2. **V3 (C-D) - LOW (C < D):**  
   - Change vector: `[0, -1, +1, +1]`  
   - Observed in steps 2–3:  
     - Step 2: `[4,3,2,11]` → `[4,2,3,12]` (B decreases, C/D increase).  
     - Step 3: `[4,2,3,12]` → `[4,1,4,13]` (B decreases, C/D increase).

3. **V2 (B-C) - LOW (B < C):**  
   - Change vector: `[+1, 0, +1, 0]`  
   - Observed in step 4: `[4,1,4,13]` → `[5,1,5,13]` (A/C increase, B/D unchanged).

**Unresolved Cases:**  
- Other comparison cases (EQUAL, opposite inequalities) for any valve are **untested** in this trajectory.  
- No evidence rules out alternative change vectors for unobserved cases (e.g., V1 on EQUAL, V3 on HIGH, etc.).  

**Citations:**  
- Trajectory H05 steps 1–4 confirm the above rules.  
- All changes align with the public valve assignments and feedback semantics.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Trajectory H06

**Observed Rules:**
1. **V3 (C-D) when HIGH (C > D):**  
   - Delta: `[0, -1, 0, -1]`  
   - *Evidence:* Step 1: `[5,8,7,3]` → `[5,7,7,2]` (C=7 > D=3).  

2. **V2 (B-C) when EQUAL (B = C):**  
   - Delta: `[-1, 0, +1, -1]`  
   - *Evidence:* Step 2: `[5,7,7,2]` → `[4,7,8,1]` (B=7 = C=7).  

3. **V2 (B-C) when LOW (B < C):**  
   - Delta: `[+1, 0, +1, 0]`  
   - *Evidence:* Steps 3 and 5: `[4,7,8,1]` → `[5,7,9,1]` and `[4,7,10,1]` → `[5,7,11,1]` (B < C in both cases).  

4. **V1 (A-B) when LOW (A < B):**  
   - Delta: `[-1, 0, +1, 0]`  
   - *Evidence:* Step 4: `[5,7,9,1]` → `[4,7,10,1]` (A=5 < B=7).  

**Unresolved Cases:**  
- **V1 (A-B) when HIGH (A > B) or EQUAL (A = B):** No observed evidence.  
- **V2 (B-C) when HIGH (B > C):** No observed evidence.  
- **V3 (C-D) when LOW (C < D) or EQUAL (C = D):** No observed evidence.  

**Conclusion:** The observed rules apply to the tested scenarios. Other cases remain untested and cannot be ruled out. Trajectory H06 confirms the validity of the listed deltas under their respective conditions.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** `[-1, +1, 0, +1]`  
    *(Example: Step 2, Step 5)*
  - **LOW (A < B):** `[-1, 0, +1, 0]`  
    *(Example: Step 6)*
- **V2 (B-C):**
  - **LOW (B < C):** `[+1, 0, +1, 0]`  
    *(Example: Step 4)*
- **V3 (C-D):**
  - **LOW (C < D):** `[0, -1, +1, +1]`  
    *(Example: Step 1, Step 3)*

**Unresolved Cases:**
- **V1 (A-B):** EQUAL case (no evidence).
- **V2 (B-C):** HIGH (B > C) and EQUAL cases (no evidence).
- **V3 (C-D):** HIGH (C > D) and EQUAL cases (no evidence).

**Application:**  
When a valve is opened, compare its assigned tanks. Use the observed delta vectors for the corresponding comparison case. If the comparison case is untested (e.g., EQUAL), the rule remains **unresolved** and cannot be applied definitively. Trajectory H07 confirms the rules for the observed cases but does not test others.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**
1. **V1 (A-B):** When A = B (EQUAL), apply delta `[-1, 0, 0, 0]` (decrease A by 1).
2. **V2 (B-C):** When B < C (LOW), apply delta `[1, 0, 1, 0]` (increase A and C by 1).
3. **V3 (C-D):** When C > D (HIGH), apply delta `[0, 0, 0, -1]` (decrease D by 1).

**Applicability:**  
- These rules are confirmed by the trajectory H08, where the specified valve actions and tank comparisons matched the observed level changes.  
- For example, in step 1 of H08, V1 opened with A=B=6 (EQUAL), leading to A decreasing by 1. In step 4, V2 opened with B=5 < C=10 (LOW), leading to A and C increasing by 1. In steps 2 and 7, V3 opened with C > D (HIGH), reducing D by 1.

**Unresolved Cases:**  
- The rules for **V1 when A ≠ B** (e.g., HIGH or LOW) and **V2/V3 for other comparison cases** (e.g., EQUAL or opposite) are not tested in this trajectory.  
- No evidence rules out alternative explanations for unobserved scenarios (e.g., V1 might have different deltas for HIGH/LOW cases).  

**Conclusion:**  
The trajectory supports specific valve rules for the observed comparison cases but leaves other possibilities untested. Future tasks should validate these rules against new scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** `[-1, +1, 0, +1]` (e.g., step 3: [10,8,8,10] → [8,9,9,11]).  
   - **LOW (A < B):** `[-1, 0, +1, 0]` (e.g., steps 4–5: [9,8,9,10] → [6,9,11,11]).  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** `[-1, 0, +1, -1]` (e.g., step 1: [10,8,8,10] → [9,8,9,9]).  
   - **LOW (B < C):** `[+1, 0, +1, 0]` (e.g., steps 7–8: [7,9,12,12] → [8,9,13,12]).  

3. **V3 (C-D):**  
   - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., step 2: [9,8,9,9] → [9,8,9,10]).  

**Unresolved Cases:**  
- **V2 (B-C):** No evidence for **HIGH (B > C)**.  
- **V3 (C-D):** No evidence for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- **H09** confirms the above rules via steps 1–8.  
- All changes respect non-negative levels (e.g., no negative values in final state [8,9,13,12]).  

**Application Guidance:**  
Use the tested rules for V1/V2/V3 in their respective comparison cases. Avoid assuming behavior for untested scenarios (e.g., V2 in HIGH, V3 in LOW/HIGH).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H10:**

1. **V3 (C-D) with EQUAL comparison (C = D):**  
   - Change vector: `[0, 0, 0, +1]`  
   - *Evidence:* Steps 1 and 3 (e.g., D increases by 1, others unchanged).

2. **V2 (B-C) with HIGH comparison (B > C):**  
   - Change vector: `[0, 0, +1, 0]`  
   - *Evidence:* Step 2 (C increases by 1, others unchanged).

3. **V3 (C-D) with LOW comparison (C < D):**  
   - Change vector: `[0, -1, +1, +1]`  
   - *Evidence:* Step 4 (B decreases by 1, C and D increase by 1).

**Unresolved Cases:**  
- **V3 (C-D) with HIGH comparison (C > D):** No observed data.  
- **V2 (B-C) with EQUAL or LOW comparisons:** No observed data.  
- **V1 (A-B) in any comparison case:** No observed data.  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H10. Other scenarios require further testing. The trajectory confirms that changes can affect tanks not directly tied to the valve (e.g., B in V3's LOW case).  

**Caveat:** A single trajectory cannot establish universal rules. For example, V3's HIGH case or V1's behavior remains untested here.
</trajectory_skill>

<trajectory_skill id="H11">


### Observed Valve Rules from Trajectory H11

**Supported Rules:**
- **V2 (B-C):**  
  - **EQUAL (B=C):** Delta = `[-1, 0, +1, -1]` (Observed in step 1: `[9,7,7,10]` → `[8,7,8,9]`).  
  - **LOW (B < C):** Delta = `[+1, 0, +1, 0]` (Observed in step 2: `[8,7,8,9]` → `[9,7,9,9]`).  

- **V3 (C-D):**  
  - **EQUAL (C=D):** Delta = `[0, 0, 0, +1]` (Observed in step 3: `[9,7,9,9]` → `[9,7,9,10]`).  

- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, +1, 0, +1]` (Observed in step 4: `[9,7,9,10]` → `[8,8,9,11]`).  

**Unresolved Cases:**  
- **V1 (A-B):** No data for **LOW (A < B)** or **EQUAL (A=B)**.  
- **V2 (B-C):** No data for **HIGH (B > C)**.  
- **V3 (C-D):** No data for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- Steps 1–4 confirm the above rules for tested cases.  
- The goal `[7,6,10,12]` was not reached, suggesting insufficient exploration of untested rules or alternative paths.  

**Conclusion:**  
Apply the observed deltas for tested valve-comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 with A < B). Further trials are needed to confirm or refute untested possibilities.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**
- **V1 (A-B comparison):**
  - **EQUAL (A = B):** `[-1, 0, 0, 0]` (A decreases by 1).
  - **LOW (A < B):** `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
- **V2 (B-C comparison):**
  - **HIGH (B > C):** `[0, 0, +1, 0]` (C increases by 1).
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, +1, +1]` (B decreases by 1, C and D increase by 1).

**Unresolved Cases:**
- V1's **HIGH (A > B)** case is untested.
- V2's **EQUAL (B = C)** and **LOW (B < C)** cases are untested.
- V3's **EQUAL (C = D)** and **HIGH (C > D)** cases are untested.

**Trajectory Evidence:**
- **H12** confirms the rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (LOW). No conflicting observations.
- **Untested possibilities** (e.g., V1 HIGH) remain valid until further evidence.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V1 (A-B):** When A < B (LOW), apply delta `[-1, 0, +1, 0]` (observed in H13 step 1).
- **V2 (B-C):** When B < C (LOW), apply delta `[1, 0, +1, 0]` (observed in H13 steps 2 and 4).
- **V3 (C-D):** When C > D (HIGH), apply delta `[0, -1, 0, -1]` (observed in H13 steps 3 and 5).

**Applicability:**
- These rules apply **only** when the comparison case matches the observed conditions (e.g., V1 LOW, V2 LOW, V3 HIGH).
- All changes are applied **simultaneously** to all four tanks, clamped at zero if negative.

**Unresolved Cases:**
- No evidence exists for other comparison cases (e.g., V1 HIGH/EQUAL, V2 HIGH/EQUAL, V3 LOW). These remain **untested** and cannot be generalized from this trajectory.

**Trajectory Evidence:**
- **H13** confirms the above rules for the observed comparison cases. Other possibilities (e.g., V2 HIGH) are not ruled out but lack supporting data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Behavior from Observed Trajectory H14

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - **When A < B (LOW):**  
     - A decreases by 1, B stays same, C increases by 1, D stays same.  
     - Observed in steps 1–3 and 5–6 (before states: [6,7,...], [5,7,...], [4,7,...], [2,6,...]).  

2. **V3 (C-D Valve):**  
   - **When C > D (HIGH):**  
     - B decreases by 1, D decreases by 1; A and C stay same.  
     - Observed in steps 4 and 7 (before states: [3,7,11,7], [1,6,13,6]).  

**Applicability:**  
- These rules apply to the specific comparison cases (LOW for V1, HIGH for V3) seen in the trajectory.  
- **Unresolved Cases:**  
  - No evidence for V1 when A = B or A > B.  
  - No evidence for V3 when C = D or C < D.  
  - Other valves (V2) are not tested in this trajectory.  

**Conclusion:**  
The observed changes align with the rules above, but untested scenarios (e.g., EQUAL comparisons, other valves) remain uncertain. Trajectory H14 confirms the described behavior for the tested conditions.  

**Cited Trajectory:** H14 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Rules from Trajectory H15

**Supported Rules:**
- **V1 (A-B)**: If **A > B (HIGH)**, apply `[-1, +1, 0, +1]` (observed in step 1).
- **V2 (B-C)**:
  - If **B > C (HIGH)**, apply `[0, 0, +1, 0]` (observed in step 2).
  - If **B < C (LOW)**, apply `[+1, 0, +1, 0]` (observed in step 6).
- **V3 (C-D)**: If **C < D (LOW)**, apply `[0, -1, +1, +1]` (observed in steps 3–5, 8).

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., A = B, B = C, C = D) are **not tested** in this trajectory. No evidence rules them out.

**Applicability:**
- These rules apply when the specified valve is opened **exactly once**, with the observed comparison case. All changes are applied **simultaneously** to the four tanks, with levels clamped at 0 if negative.

**Cited Evidence:**
- Trajectory H15 (steps 1–8) confirms the deltas for HIGH/LOW cases but **does not test EQUAL cases**.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
- **V1 (A-B)**: When **HIGH** (A > B), applies delta `[-1, +1, 0, +1]`.  
  *Evidence*: Step 3: `[10,3,6,6]` → `[9,4,6,7]` (A decreased, B increased, D increased).  

- **V2 (B-C)**: When **LOW** (B < C), applies delta `[+1, 0, +1, 0]`.  
  *Evidence*: Steps 2 and 4: `[9,3,5,6]` → `[10,3,6,6]` and `[9,4,6,7]` → `[10,4,7,7]` (A and C increased).  

- **V3 (C-D)**: When **EQUAL** (C = D), applies delta `[0, 0, 0, +1]`.  
  *Evidence*: Step 1: `[9,3,5,5]` → `[9,3,5,6]` (D increased).  

**Unresolved Cases:**  
- No evidence for **V1** in EQUAL or LOW cases.  
- No evidence for **V2** in HIGH (B > C) or EQUAL (B = C) cases.  
- No evidence for **V3** in HIGH (C > D) or LOW (C < D) cases.  

**Conclusion:**  
The trajectory confirms specific valve rules for observed comparison cases but leaves other scenarios untested. Future tasks should validate these rules against unobserved cases.  

---  
*Trajectory ID: H16*  
*Observations: Confirmed rules for V1-HIGH, V2-LOW, V3-EQUAL. Unresolved: All other valve-comparison combinations.*
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**  
- **V1 (A-B comparison):** When A is **LOW** relative to B, opening V1 results in:  
  `[A-1, B+0, C+1, D+0]` (e.g., trajectory H17 steps 1–2).  
- **V2 (B-C comparison):** When B is **LOW** relative to C, opening V2 results in:  
  `[A+1, B+0, C+1, D+0]` (e.g., trajectory H17 steps 3–5).  

**Applicability:**  
These rules are confirmed by the observed transitions in **trajectory H17**. The changes align with the valve assignments and comparison logic.  

**Unresolved Cases:**  
- No evidence exists for V1 in **HIGH** (A > B) or **EQUAL** (A = B) cases.  
- No evidence exists for V2 in **HIGH** (B > C) or **EQUAL** (B = C) cases.  
- Other valves (V3) are not tested here.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations for untested scenarios remain possible.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Observed Trajectory H18

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), delta = [-1, +1, 0, 0].  
  *Evidence:* Steps 5 and 6 of H18 show A decreases by 1 and B increases by 1 when V1 is opened under HIGH (A > B).  
- **V2 (B-C):** When B > C (HIGH), delta = [0, 0, +1, 0].  
  *Evidence:* Steps 1 and 2 of H18 show C increases by 1 when V2 is opened under HIGH (B > C).  
- **V3 (C-D):** When C > D (HIGH), delta = [0, -1, 0, -1].  
  *Evidence:* Steps 3 and 4 of H18 show B decreases by 1 and D decreases by 1 when V3 is opened under HIGH (C > D).  

**Applicability:**  
These rules apply **only when the comparison case is HIGH** (left tank > right tank) for the valve’s assigned pair. The observed trajectory confirms these deltas under HIGH conditions but does not test EQUAL or LOW cases for any valve.  

**Unresolved Cases:**  
- No evidence exists for V1, V2, or V3 when the comparison is EQUAL (A=B, B=C, or C=D) or LOW (A < B, B < C, or C < D).  
- The trajectory does not confirm whether these deltas are unique to HIGH or vary across cases.  

**Note:** The observed rules are supported by H18’s steps but require further testing to generalize beyond HIGH scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
- **V1 (A/B comparison):**
  - **HIGH (A > B):** `[-1, +1, 0, +1]`  
    (A decreases, B increases, D increases).
  - **LOW (A < B):** `[-1, 0, +1, 0]`  
    (A decreases, C increases).
- **V3 (C/D comparison):**  
  - **LOW (C < D):** `[0, -1, +1, +1]`  
    (B decreases, C and D increase).
- **V2 (B/C comparison):**  
  - **LOW (B < C):** `[+1, 0, +1, 0]`  
    (A and C increase).

**Observations from H19:**  
- V1’s HIGH/LOW deltas are confirmed by steps 1, 3–5.  
- V3’s LOW delta is confirmed by steps 2 and 6.  
- V2’s LOW delta is confirmed by step 7.

**Unresolved Cases:**  
- V1’s EQUAL case (A = B) and V2/V3’s HIGH/EQUAL cases are untested.  
- No evidence rules out alternative deltas for unobserved scenarios.  

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming deltas for untested conditions (e.g., V1 on EQUAL, V2/V3 on HIGH).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** → `[A-1, B, C, D]`  
  *(Observed in step 7: A=5→4, B=5→5)*  

- **V2 (B-C):**  
  - **LOW** → `[A+1, B, C+1, D]`  
  *(Observed in steps 3–5: B=6→6, C=9→10→11, A=2→3→4)*  

- **V3 (C-D):**  
  - **EQUAL** → `[A, B, C, D+1]`  
  *(Observed in step 1: D=8→9)*  
  - **LOW** → `[A, B-1, C+1, D+1]`  
  *(Observed in step 2: B=7→6, C=8→9, D=9→10)*  
  - **HIGH** → `[A, B-1, C, D-1]`  
  *(Observed in steps 6 and 8: B=6→5→4, D=10→9→8)*  

**Unresolved Cases:**  
- V1's **HIGH** or **LOW** cases (no steps where A ≠ B).  
- V2's **EQUAL** or **HIGH** cases (only **LOW** observed).  
- V3's **EQUAL** and **LOW** cases are confirmed, but **HIGH** is confirmed only in steps 6 and 8.  

**Trajectory Evidence:**  
- **H20** confirms the rules for V1 (EQUAL), V2 (LOW), and V3 (EQUAL, LOW, HIGH).  
- No contradictions in observed steps.  

**Application:**  
Use these deltas for the specified valve and comparison case. Unobserved cases (e.g., V1's HIGH) remain plausible but untested.
</trajectory_skill>