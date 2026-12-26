<trajectory_skill id="H01">


### Skill: Valve Action Rules from Trajectory H01

**Supported Rules:**

- **V1 (A-B):**
  - **HIGH (A > B):** Apply `[0, -1, +1, 0]` (observed in Step 3 of H01).
  - **EQUAL (A = B):** Apply `[+1, +1, 0, -1]` (observed in Step 5 of H01).

- **V2 (B-C):**
  - **EQUAL (B = C):** Apply `[-1, 0, 0, +1]` (observed in Step 1 of H01).
  - **LOW (B < C):** Apply `[-1, +1, -1, 0]` (observed in Step 4 of H01).

- **V3 (C-D):**
  - **LOW (C < D):** Apply `[0, -1, 0, 0]` (observed in Step 2 of H01).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **LOW (A < B)**.
- **V2 (B-C):** No evidence for **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **HIGH (C > D)** or **EQUAL (C = D)**.

**Applicability:**
These rules apply to the observed comparison cases in H01. Other cases require further testing. The trajectory confirms the effects of the tested conditions but does not rule out alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules from Trajectory H02:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[+1, +1, 0, -1]` (Steps 4-5: A,B↑1, D↓1).
  - **LOW (A < B):** `[0, -1, 0, 0]` (Step 3: B↓1).
- **V2 (B-C):**
  - **HIGH (B > C):** `[0, 0, -1, 0]` (Step 2: C↓1).
- **V3 (C-D):**
  - **EQUAL (C=D):** `[0, +1, +1, 0]` (Step 1: B↑1, C↑1).
  - **HIGH (C > D):** `[+1, -1, +1, 0]` (Step 6: A↑1, B↓1, C↑1).

**Applicability:**  
These rules apply when the specified valve is opened and the comparison case matches the observed conditions (e.g., V1 with A=B). 

**Unresolved Cases:**  
No evidence from H02 supports other comparison cases (e.g., V1 with A > B, V2 with B=C, V3 with C < D). Alternative explanations for these cases remain possible. 

**Note:** Trajectory H02 confirms these deltas but does not rule out other valve behaviors in untested scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Observed Valve Behavior Rules (Trajectory H03)

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - If A < B (LOW), B decreases by 1.  
   - *Observed in step 7*: A=2, B=9 → B becomes 8.  

2. **V2 (B-C comparison):**  
   - If B > C (HIGH), C decreases by 1.  
   - *Observed in steps 2–4*: B=10, C=9 → C decreases to 8, then 7, then 6.  

3. **V3 (C-D comparison):**  
   - If C == D (EQUAL), B increases by 1 and C increases by 1.  
     - *Observed in step 1*: C=8, D=8 → B=9→10, C=8→9.  
   - If C < D (LOW), B decreases by 1.  
     - *Observed in step 5*: C=6, D=8 → B=10→9.  

**Unresolved Cases:**  
- V2 behavior when B == C (EQUAL) or B < C (LOW).  
- V3 behavior when C > D (HIGH).  

**Evidence:**  
- All observed changes align with the rules above.  
- No conflicting data in this trajectory.  
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H04:**
- **V1 (A-B):**  
  - *If A > B (HIGH):*  
    `delta = [0, -1, +1, 0]`  
    (B decreases by 1, C increases by 1; A and D unchanged).  
  - *If A < B (LOW):* Untested.  
  - *If A = B (EQUAL):* Untested.  

- **V2 (B-C):**  
  - *If B < C (LOW):*  
    `delta = [-1, +1, -1, 0]`  
    (A decreases by 1, B increases by 1, C decreases by 1; D unchanged).  
  - *If B > C (HIGH):*  
    `delta = [0, 0, -1, 0]`  
    (C decreases by 1; A, B, D unchanged).  
  - *If B = C (EQUAL):* Untested.  

- **V3 (C-D):**  
  - *If C > D (HIGH):*  
    `delta = [+1, -1, +1, 0]`  
    (A increases by 1, B decreases by 1, C increases by 1; D unchanged).  
  - *If C < D (LOW):* Untested.  
  - *If C = D (EQUAL):* Untested.  

**Unresolved Cases:**  
- All EQUAL comparison cases (A=B, B=C, C=D) are untested in this trajectory.  
- No evidence for V1 or V3 behavior when their respective comparisons are LOW or EQUAL.  

**Observations from H04:**  
- The trajectory confirms the delta rules for V1 (HIGH), V2 (LOW and HIGH), and V3 (HIGH).  
- These rules align with the observed transitions in steps 1, 2, 4, 5, 6, 7, and 8.  

**Application Note:**  
Use the supported rules for their respective comparison cases. Avoid assuming behavior for untested cases (e.g., EQUAL comparisons).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action and Level Change Rules from Trajectory H05

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - If **EQUAL** (A = B), apply `[+1, +1, 0, 0]` (A and B increase by 1).  
   - *Evidence:* Step 1 of H05: `[2,2,2,5]` → `[3,3,2,4]`.

2. **V2 (B-C comparison):**  
   - If **HIGH** (B > C), apply `[0, 0, -1, 0]` (C decreases by 1).  
   - *Evidence:* Steps 2 and 4 of H05:  
     - Step 2: `[3,3,2,4]` → `[3,3,1,4]` (C = 2 → 1).  
     - Step 4: `[3,2,1,4]` → `[3,2,0,4]` (C = 1 → 0).

3. **V3 (C-D comparison):**  
   - If **LOW** (C < D), apply `[0, -1, 0, 0]` (B decreases by 1).  
   - *Evidence:* Step 3 of H05: `[3,3,1,4]` → `[3,2,1,4]` (B = 3 → 2).

**Unresolved Cases:**  
- No evidence for **V1** when A > B or A < B.  
- No evidence for **V2** when B = C or B < C.  
- No evidence for **V3** when C = D or C > D.  

**Limitations:**  
- Rules are specific to observed comparison cases in H05.  
- Other scenarios (e.g., V3 affecting C/D directly) are untested.  

**Trajectory ID:** H05.  
**Conclusion:** Apply observed deltas for the tested comparison cases, but avoid generalizing beyond them.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V2 (B-C) with EQUAL**: When B equals C, opening V2 decreases A by 1 and increases D by 1 (delta: [-1, 0, 0, +1]).  
  *Evidence: Trajectory H06, step 1 (before: [10,5,5,7] → after: [9,5,5,8]).*

- **V1 (A-B) with HIGH**: When A > B, opening V1 decreases B by 1 and increases C by 1 (delta: [0, -1, +1, 0]).  
  *Evidence: Trajectory H06, steps 2–3 (before: [9,5,5,8] → after: [9,4,6,8] and [9,3,7,8]).*

- **V3 (C-D) with LOW**: When C < D, opening V3 decreases B by 1 (delta: [0, -1, 0, 0]).  
  *Evidence: Trajectory H06, steps 4–5 (before: [9,3,7,8] → after: [9,2,7,8] and [9,1,7,8]).*

**Unresolved Cases:**
- Other comparison cases (e.g., V1 with EQUAL/LOW, V2 with HIGH/LOW, V3 with HIGH/EQUAL) are untested in this trajectory and cannot be ruled out.  
- No evidence exists for valve behavior outside the observed cases.  

**Applicability:**  
Apply the observed deltas only when the specific comparison case (HIGH, EQUAL, LOW) matches the pre-action state of the valve's connected tanks. All changes are applied simultaneously, and negative levels are clamped to zero.  

**Caveat:**  
A single trajectory cannot confirm universal rules. For example, V2's behavior during HIGH/LOW cases or V1's behavior during EQUAL/LOW cases remains unknown.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Behavior from Trajectory H07

**Observed Rules:**
- **V2 (B-C Valve):**
  - **LOW (B < C):**  
    Applies delta `[-1, +1, -1, 0]` to [A, B, C, D]. If A is 0, it remains 0 (clamped).  
    *Example:* Trajectory H07 steps 1–2 show this behavior.
  - **HIGH (B > C):**  
    Applies delta `[0, 0, -1, 0]`.  
    *Example:* Trajectory H07 step 6 confirms this when B=4, C=3.

- **V1 (A-B Valve):**  
  - **LOW (A < B):**  
    Applies delta `[0, -1, 0, 0]` (only B decreases by 1).  
    *Example:* Trajectory H07 steps 3–4 validate this.

**Unresolved Cases:**
- **V1 (EQUAL or HIGH):** Not tested in this trajectory.
- **V3 (C-D Valve):** No evidence in this trajectory.
- **V2 (EQUAL):** Not tested here.

**Conclusion:**  
Trajectory H07 confirms V2’s behavior in LOW and HIGH cases, and V1’s behavior in LOW. Other valve cases remain untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**
1. **V1 (A-B valve):**  
   - **If A < B (LOW):** Decrease B by 1.  
     *Evidence:* Step 2 (before [8,11,4,3] → after [8,10,4,3]) and Step 7 (before [8,10,0,3] → after [8,9,0,3]).

2. **V2 (B-C valve):**  
   - **If B > C (HIGH):** Decrease C by 1.  
     *Evidence:* Steps 3–6 (repeatedly lowering C from 4 → 3 → 2 → 1 → 0).

3. **V3 (C-D valve):**  
   - **If C = D (EQUAL):** Increase B and C by 1 each.  
     *Evidence:* Step 1 (before [8,10,3,3] → after [8,11,4,3]).

**Unresolved Cases:**  
- No evidence for V1 in EQUAL or HIGH cases.  
- No evidence for V2 in EQUAL or LOW cases.  
- No evidence for V3 in HIGH or LOW cases.  

**Applicability:**  
These rules apply to the observed comparison cases in H08. Other scenarios (e.g., V2 when B = C) remain untested.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
1. **V2 (B-C comparison):**  
   - **EQUAL (B == C):** `[-1, 0, 0, +1]` (A-1, D+1)  
   - **LOW (B < C):** `[-1, +1, -1, 0]` (A-1, B+1, C-1)  

2. **V1 (A-B comparison):**  
   - **HIGH (A > B):** `[0, -1, +1, 0]` (B-1, C+1)  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, -1, 0, 0]` (B-1)  

**Applicability:**  
- These deltas apply when the specified valve is opened and the comparison matches the observed case (e.g., V2's EQUAL/LOW, V1's HIGH, V3's LOW).  
- **Untested Cases:** Rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (EQUAL/HIGH) are not confirmed here.  

**Evidence from H09:**  
- Steps 1–2 confirm V2's EQUAL case.  
- Steps 5–8 confirm V2's LOW case.  
- Step 3 confirms V1's HIGH case.  
- Steps 4, 6–7 confirm V3's LOW case.  

**Unresolved Cases:**  
- No evidence rules out alternative deltas for untested comparison cases.  
- Example: If V2 is opened when B > C (HIGH), the delta is unknown.  

**Conclusion:**  
Use the tested deltas for V1/V2/V3 in their observed comparison cases. Avoid assuming untested rules (e.g., V3's HIGH case).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Rules from Trajectory H10

**Supported Rules:**
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, 0, 0]` (B decreases by 1, others unchanged).  
    *Observed in step 1: [10,3,7,8] → [10,2,7,8].*
  - **EQUAL (C = D):** `[0, +1, +1, 0]` (B and C increase by 1).  
    *Observed in step 3: [10,1,8,8] → [10,2,9,8].*
  - **HIGH (C > D):** `[+1, -1, +1, 0]` (A and C increase by 1, B decreases by 1).  
    *Observed in step 4: [10,2,9,8] → [11,1,10,8].*

- **V1 (A-B comparison):**
  - **HIGH (A > B):** `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).  
    *Observed in step 2: [10,2,7,8] → [10,1,8,8].*

**Unresolved Cases:**
- Rules for **V2** (B-C comparison) are **untested** in this trajectory.
- Other comparison cases for **V1** (EQUAL/LOW) and **V3** (untested scenarios) remain **unverified**.

**Evidence:**  
Trajectory H10 confirms the above rules for V1 and V3. No contradictions observed. Alternative explanations (e.g., valve-specific rules for other comparisons) are not ruled out but require further testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
1. **V1 (A-B)**: When **A > B** (HIGH), the change vector is `[0, -1, +1, 0]`.  
   - *Evidence*: Step 1: `[10,6,3,3]` → `[10,5,4,3]`.

2. **V2 (B-C)**: When **B > C** (HIGH), the change vector is `[0, 0, -1, 0]`.  
   - *Evidence*: Step 2: `[10,5,4,3]` → `[10,5,3,3]`.

3. **V3 (C-D)**:  
   - When **C = D** (EQUAL), the change vector is `[0, +1, +1, 0]`.  
     - *Evidence*: Step 3: `[10,5,3,3]` → `[10,6,4,3]`.  
   - When **C > D** (HIGH), the change vector is `[+1, -1, +1, 0]`.  
     - *Evidence*: Step 4: `[10,6,4,3]` → `[11,5,5,3]`.

**Unresolved Cases:**  
- Other comparison cases (e.g., **V1 (A < B)**, **V2 (B < C)**, **V3 (C < D)**) are untested in this trajectory.  
- No evidence supports or rules out alternative change vectors for these cases.

**Outcome Note:**  
The trajectory did not reach the goal `[10,4,1,3]` (reward = 0), despite following the observed rules. This suggests the sequence of valve actions may not align with the goal, or additional steps are required.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**  
- **V1 (A-B):**  
  - *LOW (A < B):* `[0, -1, 0, 0]` (decrease B by 1).  
  - *EQUAL (A = B):* `[1, 1, 0, -1]` (increase A/B by 1, decrease D by 1).  
- **V2 (B-C):**  
  - *EQUAL (B = C):* `[-1, 0, 0, +1]` (decrease A by 1, increase D by 1).  
  - *LOW (B < C):* `[-1, +1, -1, 0]` (decrease A/C by 1, increase B by 1).  
- **V3 (C-D):**  
  - *LOW (C < D):* `[0, -1, 0, 0]` (decrease B by 1).  

**Unresolved Cases:**  
- No evidence for **V1 HIGH (A > B)**, **V2 HIGH (B > C)**, or **V3 EQUAL/HIGH** scenarios.  
- These cases remain untested and cannot be inferred from this trajectory.  

**Applicability:**  
- Rules apply only to the comparison states observed in **H12**.  
- Other trajectories may require re-evaluation of untested cases.  

**Citation:**  
- Trajectory `H12` provides evidence for the above rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply `[0, +1, +1, 0]` (B and C increase by 1).
   - **HIGH (C > D):** Apply `[+1, -1, +1, 0]` (A +1, B -1, C +1).
   - **LOW (C < D):** Unobserved; no evidence.

2. **V2 (B-C comparison):**
   - **HIGH (B > C):** Apply `[0, 0, -1, 0]` (C decreases by 1).
   - **EQUAL/LOW:** Unobserved.

3. **V1 (A-B comparison):**
   - **LOW (A < B):** Apply `[0, -1, 0, 0]` (B decreases by 1).
   - **HIGH/EQUAL:** Unobserved.

**Unresolved Cases:**
- V1 (HIGH/EQUAL), V2 (EQUAL/LOW), V3 (LOW) remain untested in this trajectory. No evidence rules them out, but they cannot be confirmed. 

**Evidence:**
- Trajectory H13 confirms the above rules via steps 1–6. For example, step 1 (V3 EQUAL) and step 4 (V3 HIGH) align with the observed deltas. Step 2 (V2 HIGH) and step 6 (V1 LOW) also match. 

**Applicability:**
- Use these rules for the observed cases. For untested scenarios, assume unknown behavior unless further data is available.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Effects from Trajectory H14

**Supported Rules:**
- **V2 (B-C comparison):**
  - **LOW (B < C):** A decreases by 1, B increases by 1, C decreases by 1, D unchanged.  
    *Observed in steps 1, 5.*
  - **EQUAL (B = C):** A decreases by 1, D increases by 1.  
    *Observed in steps 2, 6.*

- **V3 (C-D comparison):**
  - **LOW (C < D):** B decreases by 1.  
    *Observed in steps 3, 4, 7.*

**Unresolved Cases:**
- **V1 (A-B comparison):** No actions or observations involving V1 in this trajectory.
- **V2 (HIGH, C < B):** Not tested; no instances where B > C.
- **V3 (EQUAL, C = D) or HIGH (C > D):** Not tested; only observed LOW case for V3.

**Evidence:**
- Trajectory H14 confirms the above rules for V2 (LOW/EQUAL) and V3 (LOW).  
- Other scenarios (e.g., V1, V2 HIGH, V3 EQUAL/HIGH) remain untested and cannot be inferred from this data.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Rules from Observed Trajectory H15

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - If **A < B (LOW)**, apply delta `[0, -1, 0, 0]` (decrease B by 1).  
   - Observed in steps 1, 2, 7.  

2. **V2 (B-C comparison):**  
   - If **B < C (LOW)**, apply delta `[-1, +1, -1, 0]` (decrease A and C by 1, increase B by 1).  
   - Observed in steps 3, 5, 6.  

3. **V3 (C-D comparison):**  
   - If **C > D (HIGH)**, apply delta `[+1, -1, +1, 0]` (increase A and C by 1, decrease B by 1).  
   - Observed in steps 4, 8.  

**Unresolved Cases:**  
- **V1 (EQUAL, HIGH):** No data from this trajectory.  
- **V2 (EQUAL, HIGH):** No data from this trajectory.  
- **V3 (EQUAL, LOW):** No data from this trajectory.  

**Observations:**  
- The trajectory confirms the delta rules for **V1-LOW**, **V2-LOW**, and **V3-HIGH**.  
- Other cases (e.g., V1 when A ≥ B) remain untested and cannot be inferred from this data.  

**Caveat:**  
- A single trajectory cannot establish universal rules (e.g., "V1 always reduces B by 1 when A < B"). Alternative explanations (e.g., different deltas for unobserved cases) are possible.  

**Trajectory ID:** H15.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
1. **V1 (A-B):**  
   - When **A < B** (LOW), opening V1 decreases **B by 1** (delta: `[0, -1, 0, 0]`).  
   - *Untested:* Effects when A > B (HIGH) or A = B (EQUAL).  

2. **V2 (B-C):**  
   - When **B > C** (HIGH), opening V2 decreases **C by 1** (delta: `[0, 0, -1, 0]`).  
   - When **B = C** (EQUAL), opening V2 decreases **A by 1** and increases **D by 1** (delta: `[-1, 0, 0, +1]`).  
   - *Untested:* Effects when B < C (LOW).  

**Evidence:**  
- Trajectory H16 confirms these rules for V1 (LOW) and V2 (HIGH, EQUAL).  
- No evidence rules out alternative explanations for untested cases (e.g., V1 in HIGH/EQUAL or V2 in LOW).  

**Unresolved Cases:**  
- V1's behavior in HIGH/EQUAL comparisons.  
- V2's behavior in LOW comparisons.  

**Applicability:**  
Use the observed rules for the tested scenarios. For untested cases, avoid assumptions and treat as unknown.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Rules from Trajectory H17

**Supported Rules:**
- **V3 (C-D Valve):**
  - **EQUAL (C=D):** `[0, +1, +1, 0]` (e.g., step 1: B and C increase, A and D unchanged).
  - **HIGH (C>D):** `[1, -1, +1, 0]` (e.g., steps 2 and 4: A increases, B decreases, C increases, D unchanged).
- **V2 (B-C Valve):**
  - **HIGH (B>C):** `[0, 0, -1, 0]` (e.g., step 3: C decreases, others unchanged).
- **V1 (A-B Valve):**
  - **HIGH (A>B):** `[0, -1, +1, 0]` (e.g., step 5: B decreases, C increases, others unchanged).

**Applicability:**
- These rules apply when the specified valve's assigned tanks match the observed comparison (HIGH, EQUAL, or LOW) in the `before` state.
- Changes are applied simultaneously across all four tanks, with levels clamped to ≥0.

**Unresolved Cases:**
- **Untested Possibilities:** 
  - V3 with **LOW (C<D)** or **EQUAL** (if other scenarios exist).
  - V2 with **LOW (B<C)** or **EQUAL**.
  - V1 with **LOW (A<B)** or **EQUAL**.
- **No evidence** rules out these cases, but they remain unconfirmed due to lack of trajectory data.

**Observations from H17:**
- The trajectory consistently applied the above rules, but failed to reach the goal `[12,6,10,5]` within the budget. For example, step 5 (V1 action) increased C to 8, but B dropped to 7, diverging from the goal’s B=6. This suggests the rules are valid but insufficient for the goal under the given constraints.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Observed Trajectory H18

**Supported Rules:**
1. **V1 (A-B Valve):**
   - **EQUAL (A=B):** `[+1, +1, 0, -1]`  
     *(Observed in step 1: A=4, B=4 → A and B increase, D decreases.)*
   - **HIGH (A > B):** `[0, -1, +1, 0]`  
     *(Observed in steps 4 and 5: A > B → B decreases, C increases.)*

2. **V3 (C-D Valve):**
   - **HIGH (C > D):** `[+1, -1, +1, 0]`  
     *(Observed in steps 2 and 3: C > D → A increases, B decreases, C increases.)*

3. **V2 (B-C Valve):**
   - **LOW (B < C):** `[-1, +1, -1, 0]`  
     *(Observed in step 6: B=1 < C=12 → A decreases, B increases, C decreases.)*

**Applicability:**
- Rules apply when the valve's assigned tanks match the observed comparison case (e.g., V1 acts on A and B, V2 on B and C, V3 on C and D).
- **Unresolved Cases:** Other comparison cases (e.g., V1's LOW, V2's EQUAL/HIGH, V3's EQUAL/LOW) are untested in this trajectory and cannot be ruled out.

**Evidence:**
- Trajectory H18 confirms the rules above for the observed cases.
- No contradictions in the applied deltas (e.g., step 5: V1 HIGH case matches `[0,-1,1,0]` → B=2→1, C=11→12).  
- Final state `[6,2,11,3]` did not reach the goal `[6,4,10,2]`, but individual steps followed the rules.  

**Unresolved Possibilities:**
- Alternative explanations exist for untested cases (e.g., V2 might behave differently if B=C or B > C).  
- This trajectory does not confirm or refute rules for these scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Effects from Observed Trajectory H19

**Observed Rules from Trajectory H19:**
- **V2 (B-C valve):** When **B < C (LOW)**, the change vector is `[-1, +1, -1, 0]`.  
  *Evidence:* Step 1: `[4,2,10,6]` → `[3,3,9,6]`.  
- **V3 (C-D valve):** When **C > D (HIGH)**, the change vector is `[+1, -1, +1, 0]`.  
  *Evidence:* Steps 2, 3, 5, 6: e.g., `[3,3,9,6]` → `[4,2,10,6]`.  
- **V1 (A-B valve):** When **A > B (HIGH)**, the change vector is `[0, -1, +1, 0]`.  
  *Evidence:* Steps 4, 7: e.g., `[5,1,12,6]` → `[5,0,12,6]`.

**Unresolved Cases:**  
- **V1** and **V2** have untested comparison cases (EQUAL, LOW/HIGH not observed).  
- **V3** has untested cases (EQUAL, B < C).  

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparison cases but does not rule out alternative explanations for untested scenarios. Apply the observed rules cautiously and prioritize testing unconfirmed cases.  

**Trajectory ID:** H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
1. **V1 (A-B)**:  
   - **HIGH (A > B)**: Delta = `[0, -1, +1, 0]`  
     *Observed in steps 2 and 7 (e.g., [9,4,4,7] → [9,3,5,7]).*

2. **V2 (B-C)**:  
   - **EQUAL (B == C)**: Delta = `[-1, 0, 0, +1]`  
     *Observed in step 1 (e.g., [10,4,4,6] → [9,4,4,7]).*  
   - **LOW (B < C)**: Delta = `[-1, +1, -1, 0]`  
     *Observed in steps 3 and 6 (e.g., [9,3,5,7] → [8,4,4,7]).*

3. **V3 (C-D)**:  
   - **LOW (C < D)**: Delta = `[0, -1, 0, 0]`  
     *Observed in steps 4, 5, and 8 (e.g., [8,4,4,7] → [8,3,4,7]).*

**Unresolved Cases:**
- **V1**: No evidence for EQUAL (A == B) or LOW (A < B) scenarios.  
- **V2**: No evidence for HIGH (B > C) scenarios.  
- **V3**: No evidence for EQUAL (C == D) or HIGH (C > D) scenarios.  

**Trajectory ID**: `H20`  
**Observations**: Confirmed rules for V1 (HIGH), V2 (EQUAL/LOW), and V3 (LOW). Other cases remain untested.
</trajectory_skill>