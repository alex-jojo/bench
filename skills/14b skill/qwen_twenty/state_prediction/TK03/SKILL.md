<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H01:**
- **V2 (B-C comparison):**
  - **EQUAL (B = C):** A decreases by 1, C decreases by 1 (e.g., step 1: [8,8,8,7] → [7,8,7,7]).
  - **HIGH (B > C):** D increases by 1 (e.g., step 3: [6,8,6,7] → [6,8,6,8]).

- **V3 (C-D comparison):**
  - **EQUAL (C = D):** A decreases by 1, C decreases by 1 (e.g., step 2: [7,8,7,7] → [6,8,6,7]).
  - **LOW (C < D):** A decreases by 1, B increases by 1, C increases by 1 (e.g., step 4: [6,8,6,8] → [5,9,7,8]).

- **V1 (A-B comparison):**
  - **LOW (A < B):** B increases by 1, D decreases by 1 (e.g., step 5: [5,9,7,8] → [5,10,7,7]).

**Untested Possibilities:**
- **V2 (B-C comparison):** Effects for **LOW (B < C)** are untested.
- **V1 (A-B comparison):** Effects for **HIGH (A > B)** or **EQUAL (A = B)** are untested.
- **V3 (C-D comparison):** Effects for **HIGH (C > D)** are untested.

**Evidence-Based Constraints:**
- The observed changes align with the valve's assigned tanks and comparison states. For example, V2's effect on D during HIGH (B > C) and V3's effect on B during LOW (C < D) are consistent with the valve's role in balancing levels.
- Cases not observed (e.g., V2 LOW) cannot be ruled out due to limited data.

**Conclusion:**  
This skill captures the confirmed valve behavior for the tested comparison states in H01. Future actions should validate untested scenarios (e.g., V2 LOW, V1 HIGH/EQUAL, V3 HIGH) to refine the rules further.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules from Trajectory H02:**
1. **V3 (C-D) when HIGH (C > D):**  
   - **C decreases by 1**, **D remains unchanged**.  
   - *Evidence:* Steps 1–3 (C: 8→7→6→5, D: 4→4→4→4).

2. **V1 (A-B) when EQUAL (A = B):**  
   - **A increases by 1**, **B decreases by 1**.  
   - *Evidence:* Step 4 (A: 4→5, B: 4→3).

3. **V1 (A-B) when HIGH (A > B):**  
   - **A increases by 1**, **B remains unchanged**.  
   - *Evidence:* Step 6 (A: 4→5, B: 2→2).

4. **V2 (B-C) when LOW (B < C):**  
   - **B decreases by 1**, **C increases by 1**.  
   - *Evidence:* Step 5 (B: 3→2, C: 4→5).

**Untested Possibilities:**  
- V1 when LOW (A < B).  
- V2 when HIGH (B > C).  
- V3 when EQUAL (C = D) or LOW (C < D).  

**Applicability:**  
These rules apply to the specific comparison states observed in the trajectory. Other scenarios require further testing.  

**Unresolved Cases:**  
No evidence rules out alternative explanations for untested valve-comparison pairs. For example, V3 might behave differently if C ≤ D.  

**Trajectory ID:** H02.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), A increases by +1 and B remains unchanged.  
  *Evidence:* Steps 3–6 of H03 (before: [7,5,10,6] → [11,5,10,6] after 4 V1 actions).  

- **V2 (B-C):** When B < C (LOW), B decreases by -1 and C increases by +1.  
  *Evidence:* Step 1 of H03 (before: [8,6,10,6] → [7,5,11,6] after V2).  

- **V3 (C-D):** When C > D (HIGH), C decreases by -1 and D remains unchanged.  
  *Evidence:* Steps 2 and 7 of H03 (before: [7,5,11,6] → [7,5,10,6] and [11,5,10,6] → [11,5,9,6] after V3).  

**Unresolved Cases:**  
- No evidence for V1 when A = B or A < B.  
- No evidence for V2 when B = C or B > C.  
- No evidence for V3 when C = D or C < D.  

**Applicability:**  
These rules apply to the observed comparison states in H03. Other possibilities (e.g., EQUAL cases) remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Effect Rules from Trajectory H04

**Observed Rules:**
1. **V1 (A-B):**  
   - When **A > B (HIGH)**, **A increases by 1**, **B remains unchanged**.  
   - *Evidence:* Steps 1–2 (A:11→12→13, B:7→7→7).

2. **V2 (B-C):**  
   - When **B > C (HIGH)**, **C increases by 1**, **B remains unchanged**.  
   - *Evidence:* Steps 3–4 (C:5→6→7, B:7→7→7).

3. **V3 (C-D):**  
   - When **C < D (LOW)**, **A decreases by 1**, **B increases by 1**, **C increases by 1**, **D remains unchanged**.  
   - *Evidence:* Steps 5–6 (A:13→12→11, B:7→8→9, C:5→6→7, D:7→7→7).

**Unresolved Cases:**  
- Other comparison outcomes (e.g., **EQUAL** for V1/V2, **HIGH** for V3) are untested in this trajectory.  
- No evidence for how valves behave when their assigned tanks are equal or inverted (e.g., **B < C** for V2).  

**Applicability:**  
These rules apply to the observed conditions in trajectory H04. Alternative explanations (e.g., different change patterns for untested cases) remain possible.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** When A is HIGH compared to B, opening V1 increases A by +1 and leaves B unchanged.  
  *Evidence:* Trajectory H05, Step 1: `[8,5,10,3]` → `[9,5,10,3]` (A=8 > B=5 → A+1).

- **V2 (B-C):** When B is LOW compared to C, opening V2 decreases B by -1 and increases C by +1.  
  *Evidence:* Trajectory H05, Step 2: `[9,5,10,3]` → `[8,4,11,3]` (B=5 < C=10 → B-1, C+1).

- **V3 (C-D):** When C is HIGH compared to D, opening V3 decreases C by -1 and leaves D unchanged.  
  *Evidence:* Trajectory H05, Steps 3–4: `[8,4,11,3]` → `[8,4,10,3]` → `[8,4,9,3]` (C=11 > D=3 → C-1).

**Applicability:**  
These rules apply to the observed comparison states in the trajectory. They are specific to the cases where the left tank (A/B/C) is HIGH, LOW, or EQUAL to the right tank (B/C/D) when the valve is opened.

**Unresolved Cases:**  
- No evidence for V1 when A is EQUAL or LOW to B.  
- No evidence for V2 when B is EQUAL or HIGH to C.  
- No evidence for V3 when C is EQUAL or LOW to D.  

**Note:** These rules are provisional and derived from a single trajectory. Alternative explanations (e.g., different changes for untested comparisons) remain possible.
```
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Valve Actions in Trajectory H06

**Supported Rules (Observed Effects):**
- **V2 (B-C):** When B < C (LOW), open V2 to **decrease B by 1** and **increase C by 1**.  
  *(Observed in Step 1: [10,6,9,10] → [9,5,10,10])*  

- **V3 (C-D):**  
  - When C == D (EQUAL), open V3 to **decrease C by 1** and leave D unchanged.  
    *(Observed in Steps 2 and 5: [10,10] → [9,10])*  
  - When C < D (LOW), open V3 to **increase C by 1** and leave D unchanged.  
    *(Observed in Step 3: [9,10] → [10,10])*  

- **V1 (A-B):** When A > B (HIGH), open V1 to **increase A by 1** and leave B unchanged.  
  *(Observed in Step 4: [7,6] → [8,6])*  

**Unresolved Cases (Untested Possibilities):**  
- V1 behavior when A < B (LOW) or A == B (EQUAL).  
- V3 behavior when C > D (HIGH).  
- V2 behavior when B == C (EQUAL) or B > C (HIGH).  

**Evidence Source:**  
Trajectory H06 steps 1–5. No contradictions in observed rules. Other scenarios remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Valve Operations

**Supported Rules:**
1. **V1 (A-B):**  
   - If **A > B (HIGH)**, opening **V1** increases **A by 1** and leaves **B unchanged**.  
   - *Evidence:* Trajectory H07, steps 1 and 5 (before: [9,8,8,2] → [10,8,8,2]; before: [9,8,6,3] → [10,8,6,3]).

2. **V3 (C-D):**  
   - If **C > D (HIGH)**, opening **V3** decreases **C by 1** and leaves **D unchanged**.  
   - *Evidence:* Trajectory H07, step 4 (before: [9,8,7,3] → [9,8,6,3]).

3. **V2 (B-C):**  
   - If **B = C (EQUAL)**, opening **V2** decreases **C by 1** and leaves **B unchanged**.  
   - *Evidence:* Trajectory H07, step 2 (before: [10,8,8,2] → [9,8,7,2]).

**Unresolved Cases:**
- **V2 (B-C):** Effects when **B > C (HIGH)** or **B < C (LOW)** are untested in this trajectory. For example, step 6 (before: [10,8,6,3] → [10,8,6,4]) shows **D increasing** during V2 operation, which contradicts the expected effect of V2 (B-C only). This inconsistency may indicate a data error or unobserved rule.

**Applicability:**  
The rules apply to the observed comparisons and valve actions in H07. Unresolved cases (e.g., V2 in HIGH/LOW states) require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Effect Rules from Trajectory H08

**Supported Rules:**
- **V1 (A-B):**  
  - If **A > B (HIGH)**, opening V1 increases **A by +1**, others unchanged.  
  - *Evidence:* Step 3 (before [5,4,2,3] → after [6,4,2,3]), Step 5 (before [6,4,2,4] → after [7,4,2,4]).

- **V2 (B-C):**  
  - If **B > C (HIGH)**, opening V2 increases **D by +1**, others unchanged.  
  - *Evidence:* Step 4 (before [6,4,2,3] → after [6,4,2,4]), Step 7 (before [6,5,3,4] → after [6,5,3,5]).

- **V3 (C-D):**  
  - If **C < D (LOW)**, opening V3: **A-1, B+1, C+1, D 0**.  
    *Evidence:* Step 1 (before [7,3,2,3] → after [6,4,3,3]).  
  - If **C == D (EQUAL)**, opening V3: **A-1, B 0, C-1, D 0**.  
    *Evidence:* Step 2 (before [6,4,3,3] → after [5,4,2,3]).

**Unresolved Cases:**  
- No data on **V1** when A is **LOW** or **EQUAL** to B.  
- No data on **V2** when B is **EQUAL** or **LOW** to C.  
- No data on **V3** when **C > D (HIGH)**.  

**Applicability:**  
These rules apply to the observed comparison states in the trajectory. Unobserved cases remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Opens to increase **A by +1** and **B by -1** (e.g., Step 2, Step 4).
  - **HIGH (A > B):** Opens to increase **A by +1** with **B unchanged** (e.g., Step 5, Step 6).
- **V3 (C-D):**
  - **EQUAL (C = D):** Opens to decrease **C by -1** with **D unchanged** (e.g., Step 1).
  - **LOW (C < D):** Opens to increase **C by +1**, **decrease A by -1**, and **increase B by +1** (e.g., Step 3, Step 8).

**Applicability:**
- The above rules are supported by **trajectory H09**, where these patterns consistently applied to reach the goal. 
- **V1** adjustments depend on the **A-B comparison**, while **V3** adjustments depend on the **C-D comparison**. 

**Unresolved Cases:**
- **V3** effects for **HIGH (C > D)** are untested in this trajectory (no such comparison occurred).
- The **A and B changes** during **V3 (LOW)** might be specific to this trajectory’s context or an anomaly, as no prior evidence links V3 to A/B adjustments. Alternative explanations (e.g., unrelated valve interactions) remain possible.

**Caveat:** Single examples do not confirm universal rules. Further testing is needed for untested scenarios (e.g., V3 with HIGH, V2 effects).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve V2 Behavior Based on B-C Comparison

**Supported Rules:**
- **When V2 is opened and B = C (EQUAL):**  
  - **A** decreases by 1.  
  - **C** decreases by 1.  
  - **B** and **D** remain unchanged.  
  *(Observed in trajectory H10, step 1: [2,3,3,7] → [1,3,2,7].)*  

- **When V2 is opened and B > C (HIGH):**  
  - **D** increases by 1.  
  - **A**, **B**, and **C** remain unchanged.  
  *(Observed in trajectory H10, steps 2–4: [1,3,2,7] → [1,3,2,10].)*  

**Applicability:**  
This rule applies to any scenario where V2 is the only active valve and the comparison between B and C is EQUAL or HIGH.  

**Unresolved Cases:**  
- **B < C (LOW):** No evidence is available to determine the effect of opening V2 in this case. The trajectory does not include such a scenario.  

**Evidence Summary:**  
- Trajectory H10 confirms the above rules for EQUAL and HIGH comparisons.  
- Other possibilities (e.g., B < C) remain untested and require further observation.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Valve Operations

**Observed Rules (Supported by Trajectory H11):**  
1. **V2 (B=C → EQUAL):** Decrease A and C by 1.  
   - *Example:* Step 1: `[4,4,4,7]` → `[3,4,3,7]`.  

2. **V2 (B>C → HIGH):** Increase D by 1.  
   - *Example:* Step 2: `[3,4,3,7]` → `[3,4,3,8]`.  

3. **V3 (C<D → LOW):** Decrease A by 1, increase B and C by 1.  
   - *Example:* Step 3: `[3,4,3,8]` → `[2,5,4,8]`.  

4. **V1 (A<B → LOW):** Increase B by 1, decrease D by 1.  
   - *Example:* Step 4: `[2,5,4,8]` → `[2,6,4,7]`.  

**Unresolved Cases:**  
- No evidence for V2 (B < C → LOW), V1 (EQUAL/HIGH), or V3 (EQUAL/HIGH). These remain untested.  

**Applicability:**  
- The rules above apply to the observed comparison cases in H11. Other scenarios (e.g., V2 in LOW) require further testing.  

**Note:** A single trajectory cannot confirm universal rules; alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H12:**  
- **V1 (A & B):**  
  - If **A = B (EQUAL)**, A increases by 1, B decreases by 1.  
  - If **A > B (HIGH)**, A increases by 1, B remains unchanged.  
- **V2 (B & C):**  
  - If **B < C (LOW)**, B decreases by 1, C increases by 1.  
- **V3 (C & D):**  
  - If **C > D (HIGH)**, C decreases by 1, D remains unchanged.  

**Unresolved Cases:**  
- **V1** (LOW: A < B), **V2** (HIGH: B > C, EQUAL: B = C), **V3** (LOW: C < D, EQUAL: C = D) are untested and not ruled out.  

**Evidence:**  
- Trajectory H12 confirms the above rules via steps:  
  - Step 1 (V1, EQUAL): [3,3,8,2] → [4,2,7,2]  
  - Step 2 (V1, HIGH): [4,2,7,2] → [5,2,7,2]  
  - Step 5 (V2, LOW): [5,2,5,2] → [4,1,6,2]  
  - Steps 3–4 (V3, HIGH): [5,2,7,2] → [5,2,5,2]  

**Note:** This skill applies to the current instance but does not generalize beyond the observed comparisons and valve actions in H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill

**Observed Rules from Trajectory H13:**

1. **V1 (A-B):**
   - **EQUAL (A == B):** A increases by 1, B decreases by 1 (step 4: [4,4] → [5,3]).
   - **HIGH (A > B):** A increases by 1, B remains unchanged (step 6: [4,2] → [5,2]).
   - **LOW (A < B):** Untested.

2. **V2 (B-C):**
   - **LOW (B < C):** B decreases by 1, C increases by 1 (step 5: [3,5] → [2,6]).
   - **EQUAL (B == C):** Untested.
   - **HIGH (B > C):** Untested.

3. **V3 (C-D):**
   - **EQUAL (C == D):** C decreases by 1, D remains unchanged (steps 1 and 3: [7,7] → [6,7]; [7,7] → [6,7]).
   - **LOW (C < D):** C increases by 1, D remains unchanged (step 2: [6,7] → [7,7]).
   - **HIGH (C > D):** Untested.

**Unresolved Cases:**
- V1's effect when A < B.
- V2's effects when B == C or B > C.
- V3's effect when C > D.

**Evidence Rules Out:**
- No observed contradictions to the above rules in H13. All tested cases align with the described changes.

**Trajectory Cited:** H13 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V3 (C-D):**  
  - If **C = D (EQUAL)**, then **A-1, B0, C-1, D0** (e.g., Step 2, 6 of H14).  
  - If **C < D (LOW)**, then **B+1, C+1, A0, D0** (e.g., Step 5 of H14).  

- **V2 (B-C):**  
  - If **B > C (HIGH)**, then **D+1, A0, B0, C0** (e.g., Step 1, 7 of H14).  

- **V1 (A-B):**  
  - If **A < B (LOW)**, then **B+1, D-1, A0, C0** (e.g., Step 3 of H14).  

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H14. For example, V3’s EQUAL and LOW cases are confirmed, but **V3’s HIGH case (C > D)** and other valve-comparison states (e.g., V1’s EQUAL/HIGH, V2’s EQUAL/LOW) remain untested.  

**Unresolved Cases:**  
- No evidence exists for V1 when **A = B** or **A > B**.  
- No evidence for V2 when **B = C** or **B < C**.  
- No evidence for V3 when **C > D**.  

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparisons but does not rule out alternative effects for untested scenarios. Future actions should account for these limitations.  

**Trajectory Evidence:**  
- H14 Steps 1, 2, 3, 5, 6, 7 (observed changes).
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), opening V1 increases A by 1, leaves B unchanged.  
  *Evidence:* Steps 2–5 (trajectory H15), where A increased from 9→13 while B remained 8.
- **V2 (B-C):** When B < C (LOW), opening V2 decreases B by 1, increases C by 1.  
  *Evidence:* Step 6 (trajectory H15), B dropped from 8→7, C rose from 9→10.
- **V3 (C-D):** When C > D (HIGH), opening V3 decreases C by 1, leaves D unchanged.  
  *Evidence:* Steps 1 and 8 (trajectory H15), C dropped from 10→9 and 10→9, D remained 7.

**Untested Possibilities:**  
- V1 behavior when A = B or A < B.  
- V2 behavior when B = C or B > C.  
- V3 behavior when C = D or C < D.  

**Applicability:**  
These rules apply to the observed comparison states in trajectory H15. Other scenarios remain unresolved and require further testing.
</trajectory_skill>

<trajectory_skill id="H16">


```markdown
### Skill: Valve Effect Patterns from Trajectory H16

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **LOW (C < D):** Increases C by +1 (Step 1: [10,7,8,9] → [9,8,9,9]).
   - **EQUAL (C = D):** Decreases C by -1 (Step 2: [9,8,9,9] → [8,8,8,9]).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** Decreases A by -1 and C by -1 (Step 3: [8,8,8,9] → [7,8,7,9]).
   - **HIGH (B > C):** Increases D by +1 (Step 4: [7,8,7,9] → [7,8,7,10]).

**Unresolved Cases:**
- **V3 (HIGH, C > D):** No observed effect in H16. Could involve other tank changes (e.g., D).
- **V1 (A-B comparison):** Not tested in H16. Effects unknown.

**Constraints:**
- Changes are deterministic per valve/comparison state.
- Unobserved cases remain speculative (e.g., V3's HIGH state).
```

**Evidence:**
- Trajectory H16 Steps 1–4 confirm the above rules for V2 and V3.
- No conflicting data in the provided steps.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects Based on Comparison States

**Observed Rules:**
1. **V1 (A-B)**: When A < B (LOW), B increases by **+1** and D decreases by **-1**.  
   - *Evidence*: Trajectory H17 steps 1 and 4.  
2. **V2 (B-C)**: When B > C (HIGH), D increases by **+1**.  
   - *Evidence*: Trajectory H17 steps 2, 3, and 5.  

**Unresolved Cases:**
- **V1**: Effects for A = B (EQUAL) or A > B (HIGH) are untested.  
- **V2**: Effects for B < C (LOW) or B = C (EQUAL) are untested.  
- **V3**: No actions involving V3 were observed in this trajectory.  

**Applicability:**  
- Apply the observed changes for V1 (LOW) and V2 (HIGH) when their respective comparisons match.  
- Avoid assuming effects for untested comparison states (e.g., V1 in HIGH, V2 in LOW).  

**Trajectory Context:**  
- Trajectory H17 demonstrates consistent application of the observed rules but did not reach the goal, indicating the rules are correct for the tested cases but may require additional steps for full task completion.  

**Note:** A single trajectory cannot confirm or refute rules for untested scenarios (e.g., V1 in HIGH). Alternative explanations for unobserved cases remain possible.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Behavior Based on Comparison States

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL (A=B):** Apply `[+1, -1, -1, 0]` to tanks A, B, C, D.  
  - **HIGH (A > B):** Apply `[+1, 0, 0, 0]` to tanks A, B, C, D.  
- **V2 (B-C):**  
  - **LOW (B < C):** Apply `[-1, -1, +1, 0]` to tanks A, B, C, D. However, if this would cause B < 0, clamp B to 0.  

**Applicability:**  
- These rules are derived from the trajectory `H18`, where V1 and V2 were opened under specific comparison states.  
- **V3 (C-D)** is untested in this instance and has no observed behavior.  

**Unresolved Cases:**  
- **V1 (A-B):** No observed behavior for **LOW (A < B)**.  
- **V2 (B-C):** No observed behavior for **EQUAL (B=C)** or **HIGH (B > C)**.  
- **V3 (C-D):** No steps involving V3 in the trajectory.  

**Evidence:**  
- Trajectory `H18` confirms the rules for V1 (EQUAL, HIGH) and V2 (LOW).  
- The clamping rule for B in V2’s LOW case is inferred from step 4 (B=0, no further decrease).  

**Untested Possibilities:**  
- Whether V1’s LOW case would apply `[0, +1, +1, 0]` (symmetric to EQUAL).  
- Whether V2’s EQUAL case would apply `[0, 0, 0, 0]` (no change).  
- V3’s behavior under any comparison.  

This skill captures the observed patterns and acknowledges untested scenarios, preserving alternative explanations.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve-Driven Water Level Adjustment

**Observed Rules:**
- **V1 (A & B):**  
  - If **A < B (LOW)**: Increase B by 1, decrease D by 1.  
  - *Untested:* A > B (HIGH) or A = B (EQUAL).  

- **V2 (B & C):**  
  - If **B = C (EQUAL)**: Decrease A and C by 1.  
  - If **B > C (HIGH)**: Increase D by 1.  
  - *Untested:* B < C (LOW).  

- **V3 (C & D):**  
  - If **C = D (EQUAL)**: Decrease A and C by 1.  
  - If **C < D (LOW)**: Decrease A by 1, increase B and C by 1.  
  - *Untested:* C > D (HIGH).  

**Applicability:**  
Apply the above changes based on the comparison of the assigned tanks (left vs. right) **before** opening the valve. All changes occur **simultaneously**. If a level would drop below zero, set it to zero.  

**Unresolved Cases:**  
- No evidence for V2 (B < C) or V3 (C > D).  
- Trajectory H19 confirms the observed rules but does not test other scenarios.  

**Example from H19:**  
- Step 1: V2 (B=8, C=8 → EQUAL) → [A-1, C-1].  
- Step 5: V3 (C=6, D=9 → LOW) → [A-1, B+1, C+1].  
- Step 7: V1 (A=0, B=9 → LOW) → [B+1, D-1].  

**Note:** This skill is derived from the observed trajectory and does not generalize beyond the tested cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A and B):** When **A is LOW** compared to B (A < B), opening V1 **increases B by 1**.  
  - *Evidence:* Trajectory H20 steps 4 and 6 (before: [0,9,5,6] → after: [0,10,5,5]; before: [0,10,4,4] → after: [0,11,4,4]).

- **V3 (C and D):**  
  - If **C is EQUAL** to D (C = D), opening V3 **decreases C by 1**.  
    - *Evidence:* Trajectory H20 steps 1 and 3 (before: [2,8,6,6] → after: [1,8,5,6]; before: [0,9,6,6] → after: [0,9,5,6]).  
  - If **C is LOW** compared to D (C < D), opening V3 **increases C by 1**.  
    - *Evidence:* Trajectory H20 step 2 (before: [1,8,5,6] → after: [0,9,6,6]).

**Unresolved Cases:**
- **V2 (B and C):** No consistent rule is established for when **B is HIGH** compared to C (B > C). In trajectory H20, opening V2 in this state sometimes had **no effect** (step 7: [0,11,4,5] → [0,11,4,5]) and once **increased D by 1** (step 8: [0,11,4,5] → [0,11,4,6]). This inconsistency suggests further testing is needed to determine V2's behavior in this scenario.

**Applicability:**  
The rules for V1 and V3 apply to their respective comparison states based on the observed trajectory. V2's behavior remains unverified for the HIGH case and should be tested in isolation to confirm.
</trajectory_skill>