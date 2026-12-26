<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H01:**

1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Apply delta `[+1, +1, 0, -1]` (e.g., step 1: [5,2,6,6] → [6,3,6,5]).
   - **HIGH (C > D):** Apply delta `[0, +1, -1, 0]` (e.g., step 2: [6,3,6,5] → [6,4,5,5]).

2. **V2 (B-C Valve):**
   - **LOW (B < C):** Apply delta `[0, 0, 0, +1]` (e.g., step 3: [6,4,5,5] → [6,4,5,6]).
   - **EQUAL (B = C):** Apply delta `[0, -1, 0, +1]` (e.g., step 5: [7,4,4,7] → [7,3,4,8]).

3. **V1 (A-B Valve):**
   - **HIGH (A > B):** Apply delta `[+1, 0, -1, +1]` (e.g., step 4: [6,4,5,6] → [7,4,4,7]).

**Unresolved Cases:**
- **V1 (A-B Valve):** No observed rules for EQUAL (A=B) or LOW (A < B).
- **V2 (B-C Valve):** No observed rules for HIGH (B > C).
- **V3 (C-D Valve):** No observed rules for LOW (C < D).

**Observations from H01:**
- The trajectory confirms the deltas for the tested valve-comparison cases.
- All changes are applied simultaneously, with levels clamped to ≥0.
- The final goal `[7,3,4,8]` was achieved using these rules, earning a reward of 1.

**Application Guidance:**
Use the above deltas when the corresponding comparison case matches the valve's assigned tanks. Unobserved cases (e.g., V1 in EQUAL) remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Effects from Trajectory H02

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL (A=B):** B increases by +1 (observed in step 1).  
  - **LOW (A < B):** B decreases by -1, D increases by +1 (observed in step 2).  

- **V3 (C-D):**  
  - **LOW (C < D):** D decreases by -1 (observed in step 4).  
  - **EQUAL (C=D):** A and B increase by +1, D decreases by -1 (observed in step 5).  

- **V2 (B-C):**  
  - **HIGH (B > C):** B and D decrease by -1 (observed in step 6).  

**Unresolved Cases:**  
- V1's **HIGH (A > B)** case, V2's **EQUAL/LOW (B=C or B < C)**, and V3's **HIGH (C > D)** scenarios remain untested in this trajectory.  

**Observations from H02:**  
- V1's actions align with EQUAL/LOW cases.  
- V3's EQUAL case involves unexpected changes to A/B, suggesting non-local effects.  
- V2's HIGH case reduces B and D, consistent with the goal state.  

**Note:** This trajectory confirms specific valve behavior but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Observed Skill for Valve Actions

**Supported Rules:**
- **V1 (A-B):**  
  - *LOW (A < B):* Decreases B by 1, increases D by 1.  
    *(Observed in steps 1, 3, 6 of trajectory H03.)*  
  - *EQUAL (A = B):* Increases B by 1, leaves others unchanged.  
    *(Observed in steps 5, 7 of H03.)*  
- **V3 (C-D):**  
  - *LOW (C < D):* Decreases D by 1.  
    *(Observed in step 2 of H03.)*  
- **V2 (B-C):**  
  - *LOW (B < C):* Increases D by 1.  
    *(Observed in step 4 of H03.)*  

**Unresolved Cases:**  
- **V1 (HIGH, A > B):** No evidence in H03.  
- **V2 (EQUAL, HIGH):** No evidence in H03.  
- **V3 (EQUAL, HIGH):** No evidence in H03.  

**Applicability:**  
The observed rules apply to the comparison cases and valves tested in H03. Other cases remain untested and cannot be generalized from this trajectory alone.  

**Trajectory Evidence:**  
- **H03:** Confirms changes for V1 (LOW, EQUAL), V3 (LOW), and V2 (LOW).  
- **No contradiction** in observed outcomes.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A & B):**
  - *LOW (A < B):* `[0, -1, 0, +1]` (e.g., step 2: A=4, B=6 → A < B → B decreases, D increases).
  - *HIGH (A > B):* `[+1, 0, -1, +1]` (e.g., steps 4–6: A=6, B=4 → A > B → A increases, C decreases, D increases).

- **V2 (B & C):**
  - *HIGH (B > C):* `[+1, -1, 0, -1]` (e.g., steps 3, 7–8: B=5, C=3 → B > C → A increases, B decreases, D decreases).

- **V3 (C & D):**
  - *EQUAL (C = D):* `[+1, +1, 0, -1]` (e.g., step 1: C=3, D=3 → C = D → A/B increase, D decreases).

**Unresolved Cases:**
- V1 when A == B (no observed steps).
- V2 when B < C (no observed steps).
- V3 when C ≠ D (no observed steps).

**Evidence:**
- Trajectory **H04** confirms the above rules via consistent delta vectors across steps.
- Unobserved scenarios (e.g., V1 in EQUAL case) remain untested but not ruled out. 

**Application:** Use these rules for future valve actions, but avoid assuming effects for unobserved comparison cases.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
In trajectory **H05**, the following valve behaviors are supported:  
- **V2 (B > C, HIGH):** Apply delta `[1, -1, 0, -1]`. Observed in steps 2 and 4 (before: [8,10,6,9] → after: [9,9,6,8]; before: [9,10,6,8] → after: [10,9,6,7]).  
- **V1 (A = B, EQUAL):** Apply delta `[0, +1, 0, 0]`. Observed in step 3 (before: [9,9,6,8] → after: [9,10,6,8]).  
- **V3 (C < D, LOW):** Apply delta `[0, 0, 0, -1]`. Observed in step 1 (before: [8,10,6,10] → after: [8,10,6,9]).  

Unresolved cases include other comparison cases for these valves (e.g., V1 for HIGH/LOW, V2 for EQUAL/LOW, V3 for HIGH/EQUAL). No evidence rules these out yet.  

This skill is derived from the observed transitions in **H05** and applies to the same instance.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Trajectory H06

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Evidence:* Steps 1 and 5 (before: [6,9,6,6] → after: [6,8,6,7]; before: [7,8,5,5] → after: [7,7,5,6]).

2. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, 0, 0, -1]`  
     *Evidence:* Step 2 (before: [6,8,6,7] → after: [6,8,6,6]).  
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Evidence:* Step 4 (before: [7,7,6,5] → after: [7,8,5,5]).

3. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[1, -1, 0, -1]`  
     *Evidence:* Step 3 (before: [6,8,6,6] → after: [7,7,6,5]).

**Unresolved Cases:**  
- **V1 HIGH (A > B)**, **V1 EQUAL (A = B)**, **V2 LOW (B < C)**, **V2 EQUAL (B = C)**, **V3 EQUAL (C = D)** are untested and remain possible.  
- No evidence rules out alternative behaviors for these cases.

**Applicability:**  
- The observed rules apply to the comparison cases and valves directly tested in H06.  
- Future tasks should verify these rules against new trajectories and test unobserved cases.  

**Cited Trajectory:** H06 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B):** When **A < B** (LOW), opening V1 decreases B by 1 and increases D by 1.  
  *Evidence from H07 steps 2 and 6: [4,7,8,9] → [4,6,8,11] and [4,6,8,14] → [4,5,8,15].*
- **V2 (B-C):** When **B < C** (LOW), opening V2 increases D by 1.  
  *Evidence from H07 steps 1–5: [4,7,8,9] → [4,7,8,10], [4,6,8,11] → [4,6,8,12], etc.*

**Unresolved Cases:**
- **V1 (A-B):** Effects for **A = B** (EQUAL) or **A > B** (HIGH) are untested.  
- **V2 (B-C):** Effects for **B = C** (EQUAL) or **B > C** (HIGH) are untested.  
- **V3 (C-D):** No observations involve V3 in this trajectory.

**Application:**  
Use the observed rules for V1 and V2 when their respective comparison cases (LOW) are confirmed. Avoid assuming effects for untested cases (EQUAL/HIGH) or other valves (V3).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H08:**
1. **V2 (B-C) EQUAL**: When B = C, opening V2 applies `[0, -1, 0, +1]` (e.g., step 1 and 3).
2. **V2 (B-C) LOW**: When B < C, opening V2 applies `[0, 0, 0, +1]` (e.g., step 7).
3. **V1 (A-B) HIGH**: When A > B, opening V1 applies `[1, 0, -1, +1]` (e.g., steps 2 and 5).
4. **V3 (C-D) LOW**: When C < D, opening V3 applies `[0, 0, 0, -1]` (e.g., step 4).

**Applicability:**
- These rules are confirmed by the observed changes in trajectory H08. For example, V2's EQUAL and LOW cases align with the recorded deltas, and V1's HIGH case matches the trajectory's steps.

**Unresolved Cases:**
- **V1 (A-B) EQUAL/LOW**: No data in the trajectory tests these cases.
- **V2 (B-C) HIGH**: No instance where B > C was observed during V2 activation.
- **V3 (C-D) EQUAL/HIGH**: Only the LOW case was tested; others remain unverified.

**Conclusion:**  
Apply the confirmed deltas for observed comparison cases (EQUAL/LOW for V2, HIGH for V1, LOW for V3). Avoid assuming rules for untested scenarios (e.g., V2 HIGH, V1 EQUAL/LOW, V3 EQUAL/HIGH). Trajectory H08 supports these specific changes but does not generalize to all possible states.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** Increases A by 1, decreases C by 1.  
     *Evidence:* Steps 6–8 (trajectory H09).  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Increases A by 1, decreases B by 1, decreases D by 1.  
     *Evidence:* Step 2 (trajectory H09).  
   - **EQUAL (B = C):** Decreases B by 1, increases D by 1.  
     *Evidence:* Step 4 (trajectory H09).  
   - **LOW (B < C):** Increases D by 1.  
     *Evidence:* Step 5 (trajectory H09).  

3. **V3 (C-D):**  
   - **LOW (C < D):** Decreases D by 1.  
     *Evidence:* Steps 1 and 3 (trajectory H09).  

**Unresolved Cases:**  
- **V1 (A-B):** Effects for EQUAL (A = B) or LOW (A < B) are untested.  
- **V3 (C-D):** Effects for HIGH (C > D) or EQUAL (C = D) are untested.  

**Application:** Use the observed rules for the tested comparison cases. Avoid assuming effects for untested scenarios (e.g., V3 in HIGH).
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
### Skill: Valve Action Patterns from Trajectory H10

**Observed Rules:**
1. **V3 (C-D) EQUAL → [A+1, B+1, C0, D-1]**  
   - Confirmed in step 1: C=4, D=4 (EQUAL) → [3→4, 8→9, 4→4, 4→3].

2. **V3 (C-D) HIGH → [A0, B+1, C-1, D0]**  
   - Confirmed in step 3: C=4, D=2 (HIGH) → [5→5, 4→5, 4→3, 2→2].

3. **V2 (B-C) HIGH → [A+1, B-1, C0, D-1]**  
   - Confirmed in step 2: B=9, C=4 (HIGH) → [4→5, 9→8, 4→4, 3→2].

4. **V1 (A-B) LOW → [A0, B-1, C0, D+1]**  
   - Confirmed in step 4: A=5, B=9 (LOW) → [5→5, 9→8, 3→3, 2→3].

**Unresolved Cases:**  
- No evidence for V1 (EQUAL or HIGH), V2 (EQUAL or LOW), or V3 (LOW) scenarios.  
- Cannot confirm if these rules apply universally; further testing required.

**Applicability:**  
- These rules apply to the observed conditions in trajectory H10.  
- Other possibilities remain untested and cannot be ruled out.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules from Trajectory H11

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Example:* In H11 Step 1, A=3, B=8 (LOW) → B decreases by 1, D increases by 1.

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[+1, -1, 0, -1]`  
     *Example:* In H11 Step 3, B=7, C=3 (HIGH) → A increases by 1, B decreases by 1, D decreases by 1.

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, 0, 0, -1]`  
     *Example:* In H11 Step 2, C=3, D=4 (LOW) → D decreases by 1.  
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Example:* In H11 Step 4, C=3, D=2 (HIGH) → B increases by 1, C decreases by 1.

**Unresolved Cases:**  
- No observations for **EQUAL** comparisons (e.g., V1 when A=B, V2 when B=C, V3 when C=D).  
- No data for **V1 HIGH** or **V2 LOW** cases.  

**Applicability:**  
- These rules apply to the observed comparison cases in H11.  
- Untested cases (e.g., EQUAL, unobserved HIGH/LOW for other valves) remain **unconfirmed** and may vary.  

**Note:** The trajectory does not rule out alternative rules for untested cases, but the observed transitions support the above deltas.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**
1. **V2 (B-C comparison):**  
   - **EQUAL (B = C):** `[0, -1, 0, +1]` (e.g., step 1: [4,6,6,4] → [4,5,6,5]).  
   - **LOW (B < C):** `[0, 0, 0, +1]` (e.g., step 2: [4,5,6,5] → [4,5,6,6]).  

2. **V3 (C-D comparison):**  
   - **EQUAL (C = D):** `[+1, +1, 0, -1]` (e.g., step 3: [4,5,6,6] → [5,6,6,5]).  

3. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step 4: [5,6,6,5] → [5,5,6,6]).  
   - **EQUAL (A = B):** `[0, +1, 0, 0]` (e.g., step 5: [5,5,6,6] → [5,6,6,6]).  

**Unresolved Cases:**  
- **V1 (A-B comparison):** No evidence for **HIGH (A > B)**.  
- **V2 (B-C comparison):** No evidence for **HIGH (B > C)**.  
- **V3 (C-D comparison):** No evidence for **HIGH (C > D)** or **LOW (C < D)**.  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H12. Other scenarios (e.g., HIGH comparisons) remain untested and require further validation.  

**Citations:**  
- Trajectory H12 steps 1–5 confirm the above rules for EQUAL/LOW comparisons.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**
1. **V1 (A-B Valve) in HIGH case (A > B):**  
   - **Delta:** `[+1, 0, -1, +1]`  
   - **Effect:** Increases A by 1, decreases C by 1, increases D by 1. B remains unchanged.  
   - **Evidence:** Steps 1, 5, 6 of H13.

2. **V2 (B-C Valve) in HIGH case (B > C):**  
   - **Delta:** `[+1, -1, 0, -1]`  
   - **Effect:** Increases A by 1, decreases B by 1, decreases D by 1. C remains unchanged.  
   - **Evidence:** Steps 2, 4 of H13.

3. **V3 (C-D Valve) in LOW case (C < D):**  
   - **Delta:** `[0, 0, 0, -1]`  
   - **Effect:** Decreases D by 1. All other tanks remain unchanged.  
   - **Evidence:** Step 3 of H13.

**Unresolved Cases:**  
- **V1 in EQUAL (A = B) or LOW (A < B):** No observations.  
- **V2 in EQUAL (B = C) or LOW (B < C):** No observations.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** No observations.  

**Constraints:**  
- Changes are applied simultaneously.  
- Negative levels are clamped to 0.  

**Note:** This trajectory confirms rules for specific valve-comparison pairs but does not rule out alternative behaviors for untested cases.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill: Valve Actions and Their Effects Based on Comparison Cases**

From trajectory **H14**, the following rules are supported:

- **V1 (A-B):**  
  - *When A is LOW (A < B):*  
    - **Delta:** `[0, -1, 0, +1]` (A unchanged, B -1, C unchanged, D +1).  
    - *Observed in step 1*: `[8,10,6,3]` → `[8,9,6,4]`.

- **V2 (B-C):**  
  - *When B is HIGH (B > C):*  
    - **Delta:** `[+1, -1, 0, -1]` (A +1, B -1, C unchanged, D -1).  
    - *Observed in step 4*: `[8,10,4,3]` → `[9,10,4,3]`.

- **V3 (C-D):**  
  - *When C is HIGH (C > D):*  
    - **Delta:** `[0, +1, -1, 0]` (A unchanged, B +1, C -1, D unchanged).  
    - *Observed in steps 2, 3, 6, 7*: e.g., `[8,9,6,4]` → `[8,10,5,4]`.  
  - *When C is EQUAL (C = D):*  
    - **Delta:** `[+1, +1, 0, -1]` (A +1, B +1, C unchanged, D -1).  
    - *Observed in step 5*: `[9,11,3,3]` → `[10,12,3,2]`.

**Untested Cases:**  
- V1’s effects when A is EQUAL or HIGH relative to B.  
- V2’s effects when B is EQUAL or LOW relative to C.  
- V3’s effects when C is LOW relative to D.  

These rules are derived from **H14**'s observed transitions. Other scenarios remain untested and may differ.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H15:**

1. **V1 (A-B Valve):**  
   - **HIGH (A > B):**  
     - Δ = `[+1, 0, -1, +1]`  
     - *Example:* Steps 1–3 (before: [4,2,4,3] → after: [5,2,3,4], etc.).  

2. **V2 (B-C Valve):**  
   - **HIGH (B > C):**  
     - Δ = `[+1, -1, 0, -1]`  
     - *Example:* Steps 4, 6 (before: [7,2,1,6] → after: [8,1,1,5], etc.).  
   - **EQUAL (B = C):**  
     - Δ = `[0, 0, 0, +1]`  
     - *Example:* Step 7 (before: [10,0,0,5] → after: [10,0,0,6]).  

3. **V3 (C-D Valve):**  
   - **LOW (C < D):**  
     - Δ = `[0, 0, 0, -1]`  
     - *Example:* Step 8 (before: [10,0,0,6] → after: [10,0,0,5]).  

**Unresolved Cases:**  
- V1's behavior for **EQUAL (A = B)** or **LOW (A < B)** is untested.  
- V2's behavior for **LOW (B < C)** is untested.  
- V3's behavior for **HIGH (C > D)** or **EQUAL (C = D)** is untested.  

**Applicability:**  
- The observed rules apply to the specific comparison cases seen in H15.  
- Other scenarios (e.g., V1 on EQUAL, V2 on LOW) require further evidence to confirm.  

**Evidence:**  
- Trajectory H15 confirms the rules for V1 (HIGH), V2 (HIGH, EQUAL), and V3 (LOW).  
- No contradictions found in the tested cases.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the provided data.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Delta Rules from Trajectory H16

**Supported Rules:**
- **V2 (B and C comparison):**  
  If **B > C** (HIGH), apply delta `[+1, -1, 0, -1]` to tanks A, B, C, D.  
  *Evidence:* Observed in steps 1–3 of H16, where V2 was opened repeatedly under HIGH (B > C) and consistently caused A+1, B-1, D-1.

- **V3 (C and D comparison):**  
  If **C > D** (HIGH), apply delta `[0, +1, -1, 0]` to tanks A, B, C, D.  
  *Evidence:* Observed in step 4 of H16, where V3 was opened under HIGH (C > D) and caused B+1, C-1.

**Unresolved Cases:**  
- No data exists for V2 in EQUAL (B = C) or LOW (B < C) cases.  
- No data exists for V3 in EQUAL (C = D) or LOW (C < D) cases.  
- No data confirms whether other valves (V1) follow similar logic.  

**Conclusion:**  
The trajectory confirms specific delta patterns for V2 (HIGH) and V3 (HIGH). Other scenarios remain untested and require further evidence.  

*Cited Trajectory:* H16 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Rules from Trajectory H17

**Supported Rules:**
1. **V1 (A-B)**:  
   - **Case**: A is LOW (A < B)  
   - **Delta**: `[0, -1, 0, +1]`  
     *Observed in step 3 of H17: B decreases by 1, D increases by 1.*  

2. **V2 (B-C)**:  
   - **Case**: B is HIGH (B > C)  
   - **Delta**: `[+1, -1, 0, -1]`  
     *Observed in steps 4–5 of H17: A increases by 1, B decreases by 1, D decreases by 1.*  

3. **V3 (C-D)**:  
   - **Case**: C is LOW (C < D)  
   - **Delta**: `[0, 0, 0, -1]`  
     *Observed in steps 1–2 of H17: D decreases by 1.*  

**Unresolved Cases:**  
- No evidence for other comparison cases (EQUAL, HIGH) for V1, V2, or V3.  
- No data on how these valves behave when their assigned tanks are equal or reversed.  

**Trajectory Evidence:**  
- **H17**: Confirms the above rules for specific comparison cases.  
- **Untested Possibilities**: Rules for other comparison cases (e.g., V1 when A ≥ B) remain unknown.  

**Conclusion:**  
Apply the observed deltas for the tested cases. Avoid assuming behavior for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Trajectory H18

**Supported Rules:**
- **V2 (B vs C = EQUAL):** Decreases B by 1, increases D by 1.  
  *Evidence:* Steps 1 and 6 of H18 (e.g., [3,6,6,3] → [3,5,6,4], [4,5,5,5] → [4,4,5,6]).
- **V1 (A vs B = LOW):** Decreases B by 1, increases D by 1.  
  *Evidence:* Steps 2 and 5 of H18 (e.g., [3,6,6,3] → [3,4,6,5], [4,6,5,4] → [4,5,5,5]).
- **V3 (C vs D = HIGH):** Increases B by 1, decreases C by 1.  
  *Evidence:* Step 3 of H18 ([3,4,6,5] → [3,5,5,5]).
- **V3 (C vs D = EQUAL):** Increases A and B by 1, decreases D by 1.  
  *Evidence:* Step 4 of H18 ([3,5,5,5] → [4,6,5,4]).

**Unresolved Cases:**
- **V1 (A vs B = HIGH or EQUAL):** No observations.
- **V2 (B vs C = HIGH or LOW):** No observations.
- **V3 (C vs D = LOW):** No observations.

**Conclusion:**  
The observed rules apply to the specific comparison cases in the trajectory. Other valve-comparison combinations remain untested and cannot be ruled out based on this evidence.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Observed Trajectory H19

**Supported Rules:**
- **V1 (A-B) in HIGH (A > B):** Applies delta [**+1, 0, -1, +1**]. Confirmed in steps 2, 4–7 (e.g., `[6,2,8,5]` → `[7,3,6,6]`).
- **V3 (C-D) in HIGH (C > D):** Applies delta [**0, +1, -1, 0**]. Confirmed in step 1 (e.g., `[6,2,8,5]` → `[6,3,7,5]`).
- **V2 (B-C) in LOW (B < C):** Applies delta [**0, 0, 0, +1**]. Confirmed in step 3 (e.g., `[7,3,6,6]` → `[7,3,6,7]`).

**Unresolved Cases:**
- **V1 (A-B) in LOW (A < B) or EQUAL (A = B):** Untested; no evidence rules out alternative deltas.
- **V2 (B-C) in HIGH (B > C) or EQUAL (B = C):** Untested; no evidence rules out alternative deltas.
- **V3 (C-D) in LOW (C < D) or EQUAL (C = D):** Untested; no evidence rules out alternative deltas.

**Observations:** The trajectory H19 confirms specific valve-comparison-case rules but does not exhaustively test all possibilities. The observed steps align with the derived rules, but untested scenarios (e.g., V1 in LOW) remain plausible.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Effects Based on Observed Trajectory

**Supported Rules:**

- **V1 (A-B valve)**:  
  - When **A > B (HIGH)**, the change vector is `[+1, 0, -1, +1]` (A increases, C decreases, D increases).  
  - *Observed in steps 2, 3, and 5 of trajectory H20.*

- **V2 (B-C valve)**:  
  - When **B == C (EQUAL)**, the change vector is `[0, -1, 0, +1]` (B decreases, D increases).  
  - When **B > C (HIGH)**, the change vector is `[+1, -1, 0, -1]` (A increases, B decreases, D decreases).  
  - *Observed in steps 1 and 7 of trajectory H20.*

- **V3 (C-D valve)**:  
  - When **C < D (LOW)**, the change vector is `[0, 0, 0, -1]` (D decreases).  
  - *Observed in steps 4 and 8 of trajectory H20.*

**Unresolved Cases:**

- **V1** has not been tested in **EQUAL** (A == B) or **LOW** (A < B) scenarios.  
- **V2** has not been tested in **LOW** (B < C) scenarios.  
- **V3** has not been tested in **EQUAL** (C == D) or **HIGH** (C > D) scenarios.  

**Evidence Context:**  
The trajectory H20 confirms the above rules for specific comparison cases. Other cases remain untested and cannot be ruled out based on this data alone. For example, V1's behavior in EQUAL/LOW or V2's behavior in LOW scenarios is unknown.  

**Application:**  
Use the supported rules for the observed cases. Avoid assuming behavior for untested cases.
</trajectory_skill>