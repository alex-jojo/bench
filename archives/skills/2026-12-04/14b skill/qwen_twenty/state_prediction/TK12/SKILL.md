<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
1. **V2 (B-C):**  
   - When **B ≤ C** (EQUAL or LOW), **C increases by 1** (confirmed in steps 2 and 3 of H01).  
   - *Untested:* Behavior when **B > C** (HIGH).  

2. **V3 (C-D):**  
   - When **C = D** (EQUAL), **C increases by 1** (step 1 of H01).  
   - When **C > D** (HIGH), **C decreases by 1** and **B increases by 1** (step 4 of H01).  
   - *Untested:* Behavior when **C < D** (LOW).  

3. **V1 (A-B):**  
   - When **A < B** (LOW), **A decreases by 1** and **C increases by 1** (step 5 of H01).  
   - *Untested:* Behavior when **A ≥ B** (EQUAL or HIGH).  

**Evidence:**  
- Trajectory H01 confirms these rules for the tested cases.  
- No evidence rules out alternative explanations for untested scenarios.  

**Unresolved Cases:**  
- V2’s effect when **B > C**.  
- V3’s effect when **C < D**.  
- V1’s effect when **A ≥ B**.  

**Note:** A single trajectory cannot establish universal rules; these are provisional observations.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Valve Actions

**Observed Rules:**
1. **V1 (A-B):** When A ≥ B (EQUAL/HIGH), opening V1 decreases A by 1 and leaves B unchanged.  
   - *Evidence:* Trajectory H02, Steps 1 and 4 (`[7,7,6,9]` → `[6,7,6,9]`, `[8,7,6,7]` → `[7,7,6,7]`).

2. **V2 (B-C):** When B > C (HIGH), opening V2 decreases B by 1 and leaves C unchanged.  
   - *Evidence:* Trajectory H02, Steps 3 and 5 (`[7,8,5,9]` → `[8,7,5,8]`, `[7,7,6,7]` → `[8,6,6,6]`).

3. **V3 (C-D):** When C = D (EQUAL), opening V3 increases C by 1 and leaves D unchanged.  
   - *Evidence:* Trajectory H02, Step 6 (`[8,6,6,6]` → `[8,6,7,6]`).

**Unresolved Cases:**
- No data on V1 behavior when A < B (LOW).  
- No data on V2 behavior when B ≤ C (EQUAL/LOW).  
- No data on V3 behavior when C < D (LOW) or C > D (HIGH).  

**Note:** Inconsistencies in tank changes for non-assigned tanks (e.g., A/B in V3 steps) suggest potential data errors, but rules are derived strictly from observed valve-tank interactions.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill: Valve Effects Based on Tank Comparisons**

- **V1 (A-B):** When A > B (HIGH), A decreases by 1, C increases by 1, D decreases by 1. *(Observed in step 3 of H03)*
- **V2 (B-C):** When B > C (HIGH), A increases by 1, B decreases by 1, D decreases by 1. *(Observed in steps 2, 4, 7 of H03)*
- **V3 (C-D):** 
  - When C < D (LOW), A increases by 1, B increases by 1, C decreases by 1. *(Observed in step 1 of H03)*
  - When C > D (HIGH), B increases by 1, C decreases by 1. *(Observed in step 5 of H03)*
- **Unresolved Cases:** EQUAL comparisons for V1, V2, and V3 have not been tested in this trajectory. 

This rule applies to the observed conditions in trajectory H03. Unresolved cases (EQUAL comparisons) remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Valve Operations

**Supported Rules:**
- **V1 (A-B):** When A < B (LOW), decrease A by 1.  
  *Observed in steps 2 and 6 (trajectory H04).*
- **V2 (B-C):** When B < C (LOW), increase C by 1 and decrease D by 1.  
  *Consistently observed in steps 3–5 (trajectory H04).*
- **V3 (C-D):** When C > D (HIGH), **may** increase B by 1 and decrease C by 1 (observed in steps 1 and 8), or decrease C by 1 alone (observed in step 7).  
  *Inconsistent behavior noted; further evidence required to confirm a fixed rule.*

**Unresolved Cases:**
- **V3 (HIGH):** The effect on B and C is inconsistent across observations. The trajectory shows both B+1/C-1 and C-1 only, suggesting the rule is not yet fully determined.  
- **V1 (EQUAL/HIGH):** No observations in this trajectory for V1 when A = B or A > B.  
- **V2 (EQUAL/HIGH):** No observations for V2 when B = C or B > C.  

**Cited Trajectory:**  
- **H04:** Steps 1–8 confirm V1 (LOW), V2 (LOW), and partial V3 (HIGH) behaviors.  

**Conclusion:**  
The observed rules for V1 and V2 are robust, but V3's HIGH case requires further testing to resolve ambiguity. Alternative explanations for V3's behavior (e.g., context-dependent changes) remain possible.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects from Trajectory H05

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - When **A ≥ B** (HIGH or EQUAL), opening V1 decreases **A by 1** and leaves **B unchanged**.  
     - *Evidence:* Steps 3 and 4 of H05 (before: [5,4,4,4] → [4,4,5,3]; before: [4,4,5,3] → [3,4,5,3]).

2. **V3 (C-D Valve):**  
   - When **C = D** (EQUAL), opening V3 increases **C by 1** and leaves **D unchanged**.  
     - *Evidence:* Step 1 of H05 (before: [5,3,4,4] → [5,3,5,4]).  
   - When **C > D** (HIGH), opening V3 decreases **C by 1** and leaves **D unchanged**.  
     - *Evidence:* Step 2 of H05 (before: [5,3,5,4] → [5,4,4,4]).

**Unresolved Cases:**  
- **V1 (A-B Valve):** Effects for **A < B** (LOW) are untested.  
- **V3 (C-D Valve):** Effects for **C < D** (LOW) are untested.  
- **V2 (B-C Valve):** No observations in this trajectory.  

**Applicability:**  
These rules apply to the tested comparison cases in H05. Other scenarios require further testing.  

**Note:** A single trajectory does not establish universal rules (e.g., "V1 always decreases A when A ≥ B"). Alternative explanations (e.g., context-dependent changes) remain possible.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** If A < B (LOW), decrease A by 1 and increase C by 1.  
  *(Observed in steps 1, 4, 5 of trajectory H06.)*  
- **V2 (B-C):** If B > C (HIGH), decrease B by 1, increase A by 1, and decrease D by 1.  
  *(Observed in step 2 of trajectory H06.)*  
- **V3 (C-D):** If C < D (LOW), increase A and B by 1, and decrease C by 1.  
  *(Observed in step 3 of trajectory H06.)*  

**Applicability:**  
These rules apply when the specified valve is opened and the assigned tanks match the observed comparison (LOW/HIGH). All changes occur simultaneously.  

**Unresolved Cases:**  
- V1's effects for **HIGH** (A > B) or **EQUAL** (A = B) are untested.  
- V2's effects for **LOW** (B < C) or **EQUAL** (B = C) are untested.  
- V3's effects for **HIGH** (C > D) or **EQUAL** (C = D) are untested.  

**Evidence:**  
- Trajectory **H06** confirms the rules for the observed comparison cases.  
- No evidence rules out alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**  
- **V2 (B vs C):**  
  - **B HIGH (B > C):** Increases A by 1, decreases B by 1, decreases D by 1.  
    *Evidence:* Trajectory H07, steps 1 and 5 (before: [7,9,6,6] → after: [8,8,6,5]; before: [7,9,6,5] → after: [8,8,6,4]).  

- **V1 (A vs B):**  
  - **EQUAL (A = B):** Decreases A by 1, others unchanged.  
    *Evidence:* Trajectory H07, step 2 (before: [8,8,6,5] → after: [7,8,6,5]).  

- **V3 (C vs D):**  
  - **C HIGH (C > D):** Increases B by 1, decreases C by 1, others unchanged.  
    *Evidence:* Trajectory H07, steps 3 and 6 (before: [7,8,6,5] → after: [7,9,5,5]; before: [8,8,6,4] → after: [8,9,5,4]).  
  - **EQUAL (C = D):** Increases C by 1, others unchanged.  
    *Evidence:* Trajectory H07, step 4 (before: [7,9,5,5] → after: [7,9,6,5]).  

**Unresolved Cases:**  
- **V2 when B is LOW (B < C):** No evidence in this trajectory.  
- **V1 when A is HIGH or LOW:** Not observed here.  
- **V3 when C is LOW (C < D):** Not tested in this case.  

**Application:**  
Use the observed rules for the specific comparison cases encountered. For untested scenarios (e.g., V2 with B < C), assume alternative changes are possible unless ruled out by further evidence.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A vs B):**  
   - **HIGH (A > B):** Decrease A by 1, increase C by 1, decrease D by 1.  
     *(Observed in steps 1, 5)*  
   - **EQUAL (A = B):** Decrease A by 1.  
     *(Observed in step 7)*  

2. **V2 (B vs C):**  
   - **LOW (B < C):** Increase C by 1, decrease D by 1.  
     *(Observed in steps 2, 4)*  

3. **V3 (C vs D):**  
   - **HIGH (C > D):** Increase B by 1, decrease C by 1.  
     *(Observed in steps 3, 6)*  

**Unresolved Cases:**  
- **V1 (A < B):** No data; effect unknown.  
- **V2 (B > C or B = C):** No data; effect unknown.  
- **V3 (C < D or C = D):** No data; effect unknown.  

**Applicability:**  
The rules above apply strictly to the observed comparison states in trajectory **H08**. Other scenarios (e.g., V1 when A < B) remain untested and cannot be generalized from this data.  

**Evidence:**  
- Trajectory **H08** confirms the changes for the listed cases.  
- No contradictions in the observed transitions.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**  
1. **V2 (B-C comparison):**  
   - **LOW (B < C):** Apply `[0, 0, +1, -1]` (B/C unchanged, C+1, D-1).  
   - *Supported by trajectory H09 steps 1,5,6,7,8.*  

2. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Apply `[-1, 0, +1, -1]` (A-1, B/C/D unchanged, C+1, D-1).  
   - *Supported by H09 steps 2,3.*  

3. **V3 (C-D comparison):**  
   - **HIGH (C > D):** Apply `[0, +1, -1, 0]` (B+1, C-1, D unchanged).  
   - *Supported by H09 step 4.*  

**Unresolved Cases:**  
- **V2** (B-C: HIGH or EQUAL) and **V1** (A-B: EQUAL or LOW) and **V3** (C-D: EQUAL or LOW) have no observed effects.  
- **No evidence** rules out alternative effects for these untested cases.  

**Application:**  
Use the above rules when the pre-opening comparison matches the observed condition (e.g., V2 with B < C). For untested cases, avoid assumptions and treat as unknown.  

**Trajectory Evidence:**  
- H09 confirms the rules for the tested scenarios.  
- No conflicts detected in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H10:**

1. **V1 (A-B Pair):**  
   - **When A > B (HIGH):**  
     - A decreases by 1, B stays the same, C increases by 1, D decreases by 1.  
     *(Observed in step 1: [8,4,2,10] → [7,4,3,9])*  

2. **V2 (B-C Pair):**  
   - **When B > C (HIGH):**  
     - A increases by 1, B decreases by 1, C stays the same, D decreases by 1.  
     *(Observed in step 3: [8,5,2,9] → [9,4,2,8])*  

3. **V3 (C-D Pair):**  
   - **When C < D (LOW):**  
     - A increases by 1, B increases by 1, C decreases by 1, D stays the same.  
     *(Observed in steps 2 and 4: [7,4,3,9] → [8,5,2,9] and [9,4,2,8] → [10,5,1,8])*  

**Applicability & Unresolved Cases:**  
- These rules apply to the observed comparison states (HIGH for V1/V2, LOW for V3) in the trajectory.  
- **Untested possibilities** include:  
  - V1 behavior when A = B (EQUAL) or A < B (LOW).  
  - V2 behavior when B = C (EQUAL) or B < C (LOW).  
  - V3 behavior when C = D (EQUAL) or C > D (HIGH).  
- **No evidence** rules out alternative changes for untested cases.  

**Example:**  
If V1 is opened and A = B, the system might adjust levels differently (e.g., no change or a different distribution), but this remains unconfirmed.  

**Trajectory Evidence:**  
- Confirmed via steps in H10 (ID: H10) with before/after comparisons.  
- Reward = 1 indicates goal achievement via these observed rules.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
### Skill: Valve Behavior from Trajectory H11

**Observed Rules:**
1. **V1 (A vs B):**
   - **HIGH (A > B):** A-1, B-0, C+1, D-1 (Observed in step 2 of H11).
   - **EQUAL (A = B):** A-1, B-0, C-0, D-0 (Observed in step 3 of H11).
   - **LOW (A < B):** A-1, B-0, C+1, D-0 (Observed in step 4 of H11).

2. **V3 (C vs D):**
   - **HIGH (C > D):** B+1, C-1, A-0, D-0 (Observed in step 1 of H11).

**Applicability:**
- These rules apply when the specified valve is opened and the comparison between its assigned tanks matches the observed conditions in H11.

**Unresolved Cases:**
- **V3 (C vs D):** No evidence for EQUAL (C = D) or LOW (C < D) cases. These remain untested and could yield different changes.
- **V2 (B vs C):** Not used in H11, so its behavior is entirely untested.

**Note:** The trajectory confirms specific valve behaviors but does not rule out alternative explanations for untested scenarios.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules from Trajectory H12:**

1. **V2 (B-C Valve):**
   - **HIGH (B > C):**  
     - A: +1  
     - B: -1  
     - C: 0  
     - D: -1  
     *(Observed in steps 1-2 of H12)*
   - **EQUAL (B = C):**  
     - A: 0  
     - B: 0  
     - C: +1  
     - D: 0  
     *(Observed in step 3 of H12)*
   - **LOW (B < C):**  
     - A: 0  
     - B: 0  
     - C: +1  
     - D: -1  
     *(Observed in step 4 of H12)*

2. **V3 (C-D Valve):**  
   - **LOW (C < D):**  
     - A: +1  
     - B: +1  
     - C: -1  
     - D: 0  
     *(Observed in step 5 of H12)*

**Applicability:**  
- These rules apply when the specified valve is opened **once** and the comparison between its assigned tanks matches the observed case (HIGH, EQUAL, LOW).  
- **Untested Possibilities:**  
  - V1 (A-B Valve) behavior for all comparison cases (no data in H12).  
  - V3 behavior for HIGH (C > D) or EQUAL (C = D) comparisons.  
  - V2 behavior for other scenarios (e.g., if B and C change dynamically during multi-step actions).  

**Unresolved Cases:**  
- No evidence rules out alternative explanations for V1 or untested V3 cases.  
- The observed V2 and V3 changes are specific to H12’s trajectory and may vary in other contexts.  

**Citations:**  
- Trajectory H12: Steps 1–5 confirm V2 and V3 changes under HIGH, EQUAL, and LOW comparisons.  
- Reward = 0 indicates the goal was not met, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Behavior from Trajectory H13

**Observed Rules:**
- **V1 (A-B):**  
  - When **EQUAL** (A = B), opening V1 decreases **A by 1** and leaves **B unchanged**.  
  - When **LOW** (A < B), opening V1 decreases **A by 1** and leaves **B unchanged**.  
  *(Tested in steps 3 and 6 of H13.)*

- **V3 (C-D):**  
  - When **HIGH** (C > D), opening V3 decreases **C by 1** and leaves **D unchanged**.  
  - When **EQUAL** (C = D), opening V3 increases **C by 1** and leaves **D unchanged**.  
  *(Tested in steps 1, 2, 4, and 5 of H13.)*

**Unresolved Cases:**  
- **V1 (A-B):** No data for **HIGH** (A > B) scenarios.  
- **V3 (C-D):** No data for **LOW** (C < D) scenarios.  

**Applicability:**  
These rules apply to the observed comparisons in H13. Other scenarios (e.g., V1 when A > B, V3 when C < D) are untested and require further evidence.  

**Citations:**  
- Trajectory H13 steps 1–6 confirm the above patterns.  
- The goal [6,10,6,4] was not reached, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules from Trajectory H14

**Observed Rules:**
- **V1 (A-B):**  
  - If **A ≤ B** (EQUAL or LOW), **A decreases by 1** and **B stays**.  
    - *Evidence*: Steps 1, 3, 4 (before: [4,4], [3,5], [2,5] → after: A-1, B-0).  

- **V3 (C-D):**  
  - If **C > D** (HIGH), **C decreases by 1** and **D stays**.  
    - *Evidence*: Step 2 (before: [10,9] → after: C-1, D-0).  

- **V2 (B-C):**  
  - If **B < C** (LOW), **C increases by 1** and **B stays**.  
    - *Evidence*: Step 5 (before: [5,11] → after: C+1, B-0; note: D-1 may be a data anomaly).  

**Unresolved Cases:**  
- **V1 (HIGH):** No observed case where **A > B**.  
- **V3 (EQUAL/LOW):** No observed cases where **C = D** or **C < D**.  
- **V2 (EQUAL/HIGH):** No observed cases where **B = C** or **B > C**.  

**Untested Possibilities vs. Ruled Out:**  
- The observed rules **do not exclude** alternative effects for untested comparisons (e.g., V1 HIGH might involve B increasing).  
- The **anomaly in Step 5** (D-1) is unresolved and may indicate a data inconsistency or unaccounted rule.  

**Applicability:**  
- Apply the observed rules only when the comparison matches the tested conditions.  
- Avoid assuming effects for untested comparisons.  

**Trajectory Evidence:**  
- *H14*: Steps 1–5 validate the rules for V1 (A ≤ B), V3 (C > D), and V2 (B < C).  
- *Unresolved*: No evidence for other comparison states.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), A decreases by 1, C increases by 1, D decreases by 1. B remains unchanged.  
  *Evidence from H15 steps 1 and 3.*  
- **V2 (B-C):** When B < C (LOW), C increases by 1, D decreases by 1. A and B remain unchanged.  
  *Evidence from H15 step 4.*  
- **V3 (C-D):** When C > D (HIGH), B increases by 1, C decreases by 1. A and D remain unchanged.  
  *Evidence from H15 steps 5–8.*  

**Unresolved Cases:**  
- Effects for V1 in EQUAL or LOW comparisons, and V2/V3 in other comparison states (e.g., EQUAL, HIGH for V2) are **untested** in this trajectory.  
- No evidence rules out alternative behaviors for unobserved cases.  

**Applicability:**  
These rules apply to the observed conditions in H15. Other scenarios require further testing.  

**Example:**  
In H15, opening V1 when A > B caused A to decrease and D to decrease, consistent with the observed rule.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When opening **V1**, compare **A** and **B**:  
- **HIGH** (A > B): Decrease **A** by 1, increase **C** by 1, decrease **D** by 1 (clamp to 0 if negative).  
- **EQUAL** (A = B): Decrease **A** by 1.  
- **LOW** (A < B): Decrease **A** by 1, increase **C** by 1.  

**Evidence:**  
- Trajectory **H16** confirms this behavior:  
  - Steps 1–2 (A=5,3 → 4,3 → 3,3): HIGH → A-1, C+1, D-1.  
  - Step 3 (A=3, B=3): EQUAL → A-1.  
  - Step 4 (A=2, B=3): LOW → A-1, C+1.  

**Unresolved:**  
- No evidence for other valves (V2/V3) or different comparison scenarios for V1.  
- D’s behavior in LOW cases (no change) is inferred from H16 but not tested elsewhere.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Patterns from Trajectory H17

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Increases C by 1 (e.g., [2,7,2,2] → [2,7,3,2]).
   - **HIGH (C > D):** Increases B by 1, decreases C by 1 (e.g., [2,7,3,2] → [2,8,2,2]).

2. **V1 (A-B comparison):**
   - **LOW (A < B):** Decreases A by 1, increases C by 1 (e.g., [2,8,2,2] → [1,8,3,2]).

**Unresolved Cases:**
- **V3 (C-D comparison):** No evidence for **LOW (C < D)** or other interactions.
- **V1 (A-B comparison):** No evidence for **HIGH (A > B)** or **EQUAL (A = B)**.
- **V2 (B-C comparison):** No observed actions or comparisons.

**Trajectory Context:**
- Trajectory H17 used V3 (twice EQUAL, twice HIGH) and V1 (once LOW), but failed to reach the goal [0,9,3,2] within budget. The observed rules align with the transitions but do not guarantee success in other scenarios. Alternative explanations for untested cases remain possible. 

**Conclusion:**  
Apply the tested rules for V1 and V3 in their respective comparison states, but avoid assuming outcomes for untested valve-comparison pairs.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill: Valve Operation Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - If **A > B (HIGH)**, then:  
     - A decreases by 1  
     - B remains same  
     - C increases by 1  
     - D decreases by 1  
   *(Observed in H18 steps 1 and 2)*

2. **V3 (C-D):**  
   - If **C > D (HIGH)**, then:  
     - B increases by 1  
     - C decreases by 1  
     - A and D remain same  
   - If **C = D (EQUAL)**, then:  
     - C increases by 1  
     - A, B, and D remain same  
   *(Observed in H18 steps 3 and 4)*

3. **V2 (B-C):**  
   - If **B > C (HIGH)**, then:  
     - A increases by 1  
     - B decreases by 1  
     - D decreases by 1  
     - C remains same  
   *(Observed in H18 step 6)*

**Applicability:**  
- These rules apply **only when the comparison between the valve's assigned tanks matches the observed condition (HIGH, EQUAL, or LOW)**.  
- **Untested cases:**  
  - V1 when A < B (LOW)  
  - V2 when B < C (LOW) or B = C (EQUAL)  
  - V3 when C < D (LOW)  

**Unresolved Cases:**  
- No evidence rules out alternative effects for untested comparison states (e.g., V1 LOW).  
- The trajectory does not confirm whether changes are deterministic or context-dependent beyond the observed conditions.  

**Evidence Source:**  
- Trajectory H18 (steps 1–6) confirms the rules for the observed comparison states.  
- The goal was not reached (reward 0), but the steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
- **V1 (A-B):** If A < B (LOW), apply [-1, 0, +1, 0].  
- **V2 (B-C):** If B < C (LOW), apply [0, 0, +1, -1].  
- **V3 (C-D):** If C > D (HIGH), apply [0, +1, -1, 0].  

**Observations from H19:**  
- These rules are confirmed by the trajectory's steps (e.g., V1 LOW, V2 LOW, V3 HIGH).  
- All changes align with the observed before/after states.  

**Unresolved Cases:**  
- Other comparison outcomes (e.g., V1 HIGH/EQUAL, V2 HIGH/EQUAL, V3 LOW/EQUAL) are untested and remain possible.  
- No evidence rules out alternative effects for these unobserved cases.  

**Applicability:**  
- Apply the above rules when the specified comparison matches the observed condition.  
- Avoid assuming effects for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Effects Based on Tank Comparisons

**Established Rules from Trajectory H20:**

1. **V2 (B-C comparison):**  
   - **When B is LOW compared to C** (B < C):  
     - **Changes:** `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).  
     - Observed in steps 1, 3, 4, 6, 7.  

2. **V3 (C-D comparison):**  
   - **When C is HIGH compared to D** (C > D):  
     - **Changes:** `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
     - Observed in steps 2, 5.  

3. **V1 (A-B comparison):**  
   - **When A is LOW compared to B** (A < B):  
     - **Changes:** `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).  
     - Observed in step 8.  

**Unresolved Cases:**  
- **V1:** Effects for **EQUAL** (A = B) or **HIGH** (A > B) comparisons are untested.  
- **V2:** Effects for **EQUAL** (B = C) or **HIGH** (B > C) comparisons are untested.  
- **V3:** Effects for **EQUAL** (C = D) or **LOW** (C < D) comparisons are untested.  

**Applicability:**  
The observed rules apply strictly to the comparison states seen in the trajectory. Other scenarios remain unconfirmed and require further testing. The trajectory’s failure to reach the goal does not invalidate these rules, as individual steps were executed correctly.  

**Cited Trajectory:**  
- **H20:** Steps 1–8 confirm the above rules for specific comparison cases.
</trajectory_skill>