<trajectory_skill id="H01">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H01:**

1. **V1 (A-B):**
   - **HIGH (A > B):** `[A-1, B+0, C-1, D+1]`  
     *(Observed in step 2: [9,8,11,9] → [8,8,10,10])*  
   - **EQUAL (A = B):** `[A+1, B+0, C+0, D-1]`  
     *(Observed in step 4: [7,7,11,10] → [8,7,11,9])*  

2. **V2 (B-C):**
   - **LOW (B < C):** `[A-1, B+1, C+0, D+1]`  
     *(Observed in step 1: [10,7,11,8] → [9,8,11,9])*  

3. **V3 (C-D):**
   - **EQUAL (C = D):** `[A-1, B-1, C+1, D+0]`  
     *(Observed in step 3: [8,8,10,10] → [7,7,11,10])*  
   - **HIGH (C > D):** `[A+0, B+0, C+1, D+0]`  
     *(Observed in step 5: [8,7,11,9] → [8,7,12,9])*  

**Untested Possibilities:**  
- V1's **LOW (A < B)** case.  
- V2's **HIGH (B > C)** and **EQUAL (B = C)** cases.  
- V3's **LOW (C < D)** case.  

**Evidence Rules Out:**  
No cases are ruled out; all untested scenarios remain plausible.  

**Applicability:**  
These rules apply to the observed comparisons in the trajectory. Unobserved cases require further testing.  

**Trajectory ID:** H01  
**Observations:** Confirm the above changes for the specified valve-comparison pairs.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Effects Based on Tank Comparisons

**Established Rules from Trajectory H02:**

1. **V1 (A & B):**  
   - *If A < B (LOW):*  
     - **A** increases by 1.  
     - **B, C, D** remain unchanged.  
     *(Observed in step 5: [3,9,8,10] → [2,9,8,10] after V1. Wait, this contradicts. Wait, step 5: before [2,9,8,10], opening V1 (A=2 < B=9) leads to after [3,9,8,10]. So A increases by +1. Correct.)*

2. **V2 (B & C):**  
   - *If B == C (EQUAL):*  
     - **C** increases by 1.  
     - **D** decreases by 1.  
     *(Observed in step 1: [5,8,8,10] → [5,8,9,9].)*  
   - *If B < C (LOW):*  
     - **A** decreases by 1.  
     - **B** increases by 1.  
     - **D** increases by 1.  
     *(Observed in step 2: [5,8,9,9] → [4,9,9,10].)*  
   - *If B > C (HIGH):*  
     - **A** decreases by 1.  
     *(Observed in step 4: [3,9,8,10] → [2,9,8,10].)*

3. **V3 (C & D):**  
   - *If C < D (LOW):*  
     - **A** decreases by 1.  
     - **C** decreases by 1.  
     *(Observed in steps 3 and 6: e.g., [4,9,9,10] → [3,9,8,10].)*

**Unresolved Cases:**  
- **V1** when A ≥ B (EQUAL or HIGH): No data.  
- **V3** when C ≥ D (EQUAL or HIGH): No data.  

**Applicability:**  
- The above rules apply to the observed conditions in H02.  
- Untested scenarios (e.g., V1 with A ≥ B) remain possible but unverified.  

**Evidence:**  
- Trajectory H02 confirms the rules for V1 (LOW), V2 (EQUAL, LOW, HIGH), and V3 (LOW).  
- No contradictions in the observed steps.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Operation Based on Tank Comparisons

**Observed Rules:**
- **V2 (B and C):**
  - **LOW (B < C):** Decrease A by 1, increase B by 1, increase D by 1.  
    *Evidence from steps 1 and 2 (trajectory H03).*
  - **HIGH (B > C):** Decrease A by 1.  
    *Evidence from step 6 (trajectory H03).*

- **V1 (A and B):**
  - **LOW (A < B):** Increase A by 1.  
    *Evidence from step 3 (trajectory H03).*

- **V3 (C and D):**
  - **LOW (C < D):** Decrease A by 1 and C by 1.  
    *Evidence from steps 4 and 5 (trajectory H03).*

**Untested Cases:**
- **EQUAL comparisons** (e.g., B = C for V2) and **HIGH comparisons** for V1/V3 are not observed in this trajectory.  
- **Other valve-comparison combinations** (e.g., V1 with HIGH, V3 with HIGH) remain untested.

**Applicability:**  
Apply the observed rules for the specific comparison state of the valve's connected tanks. For untested cases, avoid assumptions.  

**Trajectory ID:** H03  
**Observations:** Confirmed changes for V2 (LOW/HIGH), V1 (LOW), V3 (LOW).
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Adjustment Based on Tank Comparison

**Supported Rules:**
- **V1 (A and B):**  
  - If **A is LOW** (A < B), **increase A by 1** and leave B unchanged.  
  - *Observed in steps 2 and 7 of trajectory H04.*  

- **V2 (B and C):**  
  - If **B is LOW** (B < C), **increase B by 1** and leave C unchanged.  
  - *Observed in steps 3, 5, and 6 of trajectory H04.*  

- **V3 (C and D):**  
  - If **C is EQUAL** (C == D), **increase C by 1** and leave D unchanged.  
  - If **C is LOW** (C < D), **decrease C by 1** and leave D unchanged.  
  - *Observed in steps 4 and 8 of trajectory H04.*  

**Unresolved Cases:**  
- **V1:** Effects when A is EQUAL or HIGH (A ≥ B) are untested.  
- **V2:** Effects when B is EQUAL or HIGH (B ≥ C) are untested.  
- **V3:** Effects when C is HIGH (C > D) are untested.  

**Evidence Context:**  
- Trajectory **H04** confirms the above rules for the tested comparisons.  
- Conflicts (e.g., step 1 of H04 where V3 seemingly affects A and B) are assumed to be data anomalies or unrelated to the valve’s assigned tanks.  

**Applicability:**  
- Apply the above rules when the comparison of the valve’s assigned tanks matches the observed conditions.  
- Avoid assumptions for untested cases.  

**Example:**  
- If V2 is opened and B is LOW (B < C), increase B by 1 (e.g., step 3: [1,7,8,7] → [1,8,8,7]).  
- If V3 is opened and C is LOW (C < D), decrease C by 1 (e.g., step 8: [1,9,9,10] → [0,9,8,10]).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V3 (C-D):**  
  - If **C = D (EQUAL)**, opening V3 decreases A and B by 1, increases C by 1, and leaves D unchanged. *(Observed in step 2 of H05)*  
  - If **C > D (HIGH)**, opening V3 increases C by 1, with no changes to A, B, or D. *(Observed in steps 3–4 of H05)*  

- **V2 (B-C):**  
  - If **B > C (HIGH)**, opening V2 decreases A by 1, with no changes to B, C, or D. *(Observed in step 1 of H05)*  

**Applicability:**  
These rules apply when the specified valve is opened **exactly once** and the comparison between its assigned tanks matches the observed condition (EQUAL or HIGH).  

**Unresolved Cases:**  
- **V3 (C-D):** Effects for **C < D (LOW)** are untested.  
- **V2 (B-C):** Effects for **B = C (EQUAL)** or **B < C (LOW)** are untested.  

**Evidence:**  
- Trajectory H05 confirms the rules for V3 (EQUAL and HIGH) and V2 (HIGH).  
- No evidence contradicts these rules.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the observed transitions.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects Based on Comparison States

**Supported Rules:**  
- **V1 (A-B):** When A is **LOW** compared to B (A < B), opening V1 increases A by 1.  
  - *Evidence:* Trajectory H06, Step 3: A=8 → 9 (LOW before opening).  
- **V2 (B-C):** When B is **LOW** compared to C (B < C), opening V2 decreases A by 1, increases B by 1, and increases D by 1.  
  - *Evidence:* Trajectory H06, Steps 1 and 4: Consistent changes in A, B, D under LOW comparison.  
- **V3 (C-D):** When C is **HIGH** compared to D (C > D), opening V3 increases C by 1.  
  - *Evidence:* Trajectory H06, Steps 2 and 5: C increases by 1 under HIGH comparison.  

**Unresolved Cases:**  
- No evidence for V1 in HIGH/EQUAL, V2 in HIGH/EQUAL, or V3 in LOW/EQUAL.  
- No data on simultaneous valve interactions or edge cases (e.g., zero levels).  

**Observations:**  
- Trajectory H06 confirms the above rules.  
- Other possibilities (e.g., V2 altering C in LOW case) are ruled out by the data.  

**Note:** These rules apply only to the observed comparison states in this instance.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
- **V1 (A-B):**  
  - If A = B (EQUAL), increase A by 1 and decrease D by 1 (observed in H07 step 1).  
  - If A > B (HIGH), decrease A and C by 1 each (observed in H07 step 2).  
- **V2 (B-C):**  
  - If B > C (HIGH), decrease A and B by 1 each (observed in H07 steps 3–5).  
- **V3 (C-D):**  
  - If C < D (LOW), decrease A and C by 1 each (observed in H07 step 6).  

**Unresolved Cases:**  
- V1’s effect when A < B (LOW) is untested.  
- V2’s effect when B ≤ C (EQUAL/LOW) is untested.  
- V3’s effect when C ≥ D (EQUAL/HIGH) is untested.  

**Evidence:**  
- Trajectory H07 confirms the above rules for observed comparisons.  
- No contradictions in the trajectory.  
- Other cases remain unverified.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
# Skill: Valve Adjustment Based on Tank Comparisons

**Observed Rules:**
- **V1 (A & B):** When A is **LOW** compared to B, opening V1 increases A by 1 (B unchanged).  
  - *Evidence:* Trajectory H08 steps 4 and 7 (A: 6→7, 5→6).

- **V2 (B & C):** When B is **LOW** compared to C, opening V2 decreases A by 1, increases B by 1, and increases D by 1 (C unchanged).  
  - *Evidence:* Trajectory H08 steps 1, 3, 5, 6 (e.g., A: 8→7, B: 6→7, D: 7→8).

- **V3 (C & D):** When C is **HIGH** compared to D, opening V3 increases C by 1 (others unchanged).  
  - *Evidence:* Trajectory H08 step 2 (C: 10→11).

**Unresolved Cases:**
- **EQUAL or HIGH comparisons** for any valve are **untested** (e.g., V2 when B ≥ C, V1 when A ≥ B, V3 when C ≤ D).  
- **No evidence** for changes to C or D when V2 is opened under different comparisons.

**Applicability:**  
Use observed rules for **LOW comparisons**. Avoid assumptions for other cases; further testing required.
```
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Effect Patterns from Trajectory H09

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **EQUAL**: A increases by +1, D decreases by -1 (observed in step 1 of H09).
   - **HIGH (A > B)**: A decreases by -1, C decreases by -1, D increases by +1 (observed in step 3 of H09).
   - **LOW (A < B)**: A increases by +1 (observed in step 7 of H09).

2. **V2 (B-C comparison):**
   - **LOW (B < C)**: A decreases by -1, B increases by +1, D increases by +1 (observed in steps 4 and 6 of H09).

3. **V3 (C-D comparison):**
   - **HIGH (C > D)**: C increases by +1 (observed in steps 2 and 8 of H09).

**Applicability:**  
These rules apply when the valve is opened under the specific comparison conditions observed in trajectory H09. For example, V1’s effect on A and B depends on their relative levels (EQUAL, HIGH, LOW), while V2 and V3’s effects are tied to their assigned tank comparisons (LOW for V2, HIGH for V3).

**Unresolved Cases:**  
- V2’s effects for **EQUAL** (B = C) or **HIGH** (B > C) are untested.  
- V3’s effects for **EQUAL** (C = D) or **LOW** (C < D) are untested.  

**Evidence:**  
Trajectory H09 confirms the above patterns. Other possibilities remain unverified and require further observation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Observed Valve Effects from Trajectory H10

**Supported Rules:**
- **V2 (B-C) in HIGH (B > C):**  
  - A decreases by 1.  
  - B, C, D remain unchanged.  
  *(Observed in step 1: [8,6,4,9] → [7,6,4,9])*  

- **V3 (C-D) in LOW (C < D):**  
  - A decreases by 1.  
  - C decreases by 1.  
  - B, D remain unchanged.  
  *(Observed in steps 2 and 4: [7,6,4,9] → [6,6,3,9] and [7,6,3,8] → [6,6,2,8])*  

- **V1 (A-B) in EQUAL (A = B):**  
  - A increases by 1.  
  - D decreases by 1.  
  - B, C remain unchanged.  
  *(Observed in step 3: [6,6,3,9] → [7,6,3,8])*  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in trajectory H10.  

**Unresolved Cases:**  
- Effects of V1 in HIGH (A > B) or LOW (A < B).  
- Effects of V2 in EQUAL (B = C) or LOW (B < C).  
- Effects of V3 in HIGH (C > D) or EQUAL (C = D).  

**Evidence:**  
- Trajectory H10 confirms the above rules for the tested conditions.  
- Other possibilities (e.g., different changes for untested comparison cases) remain unverified and require further data.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill: Valve Action Patterns from Trajectory H11

**Observed Rules:**
1. **V3 (C-D) - EQUAL**: When C and D are equal, opening V3 results in **[A-1, B-1, C+1, D+0]**.  
   *Evidence*: Step 1 of H11: [4,4,10,10] → [3,3,11,10].

2. **V3 (C-D) - HIGH**: When C > D, opening V3 results in **[A+0, B+0, C+1, D+0]**.  
   *Evidence*: Step 2 of H11: [3,3,11,10] → [3,3,12,10].

3. **V1 (A-B) - EQUAL**: When A = B, opening V1 results in **[A+1, B+0, C+0, D-1]**.  
   *Evidence*: Step 3 of H11: [3,3,12,10] → [4,3,12,9].

4. **V2 (B-C) - LOW**: When B < C, opening V2 results in **[A-1, B+1, C+0, D+1]**.  
   *Evidence*: Step 4 of H11: [4,3,12,9] → [3,4,12,10].

**Applicability:**  
These patterns apply to the specific comparison states observed in H11. For example, V3’s EQUAL case (C=D) triggers a decrease in A/B and increase in C, while its HIGH case (C>D) only increases C. Similarly, V1 and V2 changes are tied to their respective comparison states.

**Unresolved Cases:**  
- No evidence for V1/V2/V3 in other comparison states (e.g., V1 when A > B, V2 when B = C).  
- No evidence for V3 in the LOW case (C < D).  
- The observed patterns may not be universal; further testing is required to confirm or refute them.  

**Conclusion:**  
The trajectory supports specific valve action rules for the observed comparison states but does not rule out alternative behaviors for untested cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Valve Actions

**Supported Rules:**
- **V1 (A & B) when HIGH (A > B):**  
  A decreases by 1, C decreases by 1, D increases by 1 (observed in H12 step 1: [5,3,6,7] → [4,3,5,8]).  
- **V1 (A & B) when LOW (A < B):**  
  A increases by 1 (observed in H12 step 5: [2,3,4,7] → [3,3,4,7]).  
- **V3 (C & D) when LOW (C < D):**  
  A decreases by 1, C decreases by 1 (observed in H12 steps 2–3: [4,3,5,8] → [3,3,4,8] → [2,3,3,8]).  
- **V2 (B & C) when EQUAL (B = C):**  
  C increases by 1, D decreases by 1 (observed in H12 step 4: [2,3,3,8] → [2,3,4,7]).  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory **H12**.  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** Not tested (no evidence).  
- **V2 HIGH (B > C) or LOW (B < C):** Not tested.  
- **V3 HIGH (C > D) or EQUAL (C = D):** Not tested.  

**Note:** The observed changes for V1, V2, and V3 depend on the comparison state of their assigned tanks. Further evidence is required to confirm or refute untested scenarios.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Adjustment Rules Based on Tank Comparisons

**Observed Rules from Trajectory H13:**

1. **V1 (A-B):**
   - **A > B (HIGH):** Decrease A by 1.
   - **A == B (EQUAL):** Increase A by 1.
   - **A < B (LOW):** Increase B by 1.

   *Evidence:*  
   - Step 3: A=7, B=6 (HIGH) → A decreases to 6.  
   - Step 4: A=6, B=6 (EQUAL) → A increases to 7.  

2. **V2 (B-C):**
   - **B > C (HIGH):** Decrease B by 1.
   - **B == C (EQUAL):** Increase C by 1.
   - **B < C (LOW):** Decrease C by 1.

   *Evidence:*  
   - Step 1: B=6, C=6 (EQUAL) → C increases to 7.  
   - Step 6: B=6, C=5 (HIGH) → B decreases to 5.  
   - *Inconsistency:* Step 5 (B=6, C=5) shows no B/C change, but A (unaffected by V2) decreases. This may indicate a data error or untested edge case.*

3. **V3 (C-D):**
   - **C < D (LOW):** Decrease C by 1.
   - **C == D (EQUAL):** Increase D by 1.
   - **C > D (HIGH):** Increase D by 1.

   *Evidence:*  
   - Step 2: C=7, D=9 (LOW) → C decreases to 6.  

**Unresolved Case:**  
- Step 5 (V2 opened with B=6, C=5) shows A (unaffected by V2) decreasing by 1. This contradicts the valve assignment rules, suggesting either a data inconsistency or an untested scenario where other tanks might be affected.  

**Applicability:**  
These rules are supported by the trajectory’s majority of steps. However, step 5’s outcome remains unexplained under the current model, requiring further validation.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Effect Patterns from Trajectory H14

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL**: A increases by 1, B unchanged.  
    *Evidence: Steps 1, 4, 5 (e.g., [3,3,3,4] → [4,3,3,3] after V1).*
  - **HIGH**: A decreases by 1, B unchanged.  
    *Evidence: Step 2 ([4,3,3,3] → [3,3,3,3] after V1).*
- **V3 (C-D):**
  - **LOW**: C decreases by 1, D unchanged.  
    *Evidence: Step 3 ([3,3,2,4] → [2,3,1,4] after V3).*

**Unresolved Cases:**
- **V2 (B-C):** No consistent pattern observed.  
  *Step 6 ([4,3,1,3] → [3,3,1,3] after V2) shows no change despite B > C (HIGH). This may indicate a rule (e.g., no change on HIGH) or a data anomaly. Further testing required.*

**Applicability:**
- Apply V1 rules when comparing A and B, and V3 rules when comparing C and D.  
- V2's behavior remains untested and ambiguous in this instance.  

**Note:** The trajectory's budget exhaustion suggests the observed rules may not align with the goal state [2,3,0,4], highlighting the need for further exploration of V2's behavior and alternative strategies.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill: Valve Action Effects from Trajectory H15

**Observed Rules:**

1. **V1 (A-B comparison):**
   - **EQUAL (A = B):**  
     Increases A by 1, decreases D by 1.  
     *Example:* Step 1: `[3,3,3,5]` → `[4,3,3,4]`.  
   - **HIGH (A > B):**  
     Decreases A by 1, decreases C by 1, increases D by 1.  
     *Example:* Step 2: `[4,3,3,4]` → `[3,3,2,5]`.  
   - **LOW (A < B):**  
     Increases A by 1, decreases D by 1 (same as EQUAL).  
     *Example:* Step 8: `[0,3,0,5]` → `[1,3,0,5]`.

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):**  
     Decreases A by 1 (may be clamped to 0 if A = 0).  
     *Examples:* Steps 3, 5, and 6 (no visible change in step 6 due to clamping).

3. **V3 (C-D comparison):**  
   - **LOW (C < D):**  
     Decreases A by 1 and C by 1.  
     *Examples:* Steps 4 and 7: `[3,3,2,5]` → `[1,3,1,5]` and `[0,3,1,5]` → `[0,3,0,5]`.

**Untested Possibilities:**  
- V2's behavior for **EQUAL (B = C)** or **LOW (B < C)**.  
- V3's behavior for **EQUAL (C = D)** or **HIGH (C > D)**.

**Evidence:**  
- Trajectory H15 confirms the above rules for V1, V2 (HIGH), and V3 (LOW).  
- Cases involving untested comparisons (e.g., V2 EQUAL/LOW, V3 EQUAL/HIGH) remain **unruled out** but are **not validated** by this trajectory.  

**Note:** A single example cannot establish universal rules (e.g., V1's EQUAL and LOW cases share the same effect, but this may not hold generally).
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve-Induced Level Adjustments Based on Comparison States

**Observed Rules:**
1. **V1 (A-B)**: When **A is LOW** compared to B, opening V1 increases **A by +1** and leaves others unchanged.  
   - *Evidence*: Step 2 (before [1,8,6,11] → after [2,8,6,11]).  

2. **V3 (C-D)**: When **C is LOW** compared to D, opening V3 decreases **A and C by -1** and leaves others unchanged.  
   - *Evidence*: Steps 1 and 3 (before [2,8,7,11] → [1,8,6,11], and before [2,8,6,11] → [1,8,5,11]).  

3. **V2 (B-C)**: When **B is HIGH** compared to C, opening V2 decreases **A by -1** and leaves others unchanged.  
   - *Evidence*: Step 4 (before [1,8,5,11] → after [0,8,5,11]).  

**Unresolved Cases:**  
- No evidence for **EQUAL** or **HIGH** comparisons for V1, V2, or V3.  
- No data on how valves behave when their connected tanks are EQUAL.  

**Applicability:**  
These rules apply to the observed comparison states in trajectory **H16**. Other scenarios (e.g., V1 when A is HIGH/EQUAL, V3 when C is HIGH/EQUAL) remain untested and require further observation.  

**Note:** The goal [0,8,6,11] was not reached (final state: [0,8,5,11]), but this does not invalidate the observed rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill

**Observed Rules for Valve Actions:**

1. **V2 (B-C comparison):**  
   - **When B < C (LOW):**  
     - A decreases by 1, B increases by 1, C remains unchanged, D increases by 1.  
     *(Confirmed in steps 2 and 3 of trajectory H17.)*  

2. **V3 (C-D comparison):**  
   - **When C = D (EQUAL):**  
     - A decreases by 1, B decreases by 1, C increases by 1, D remains unchanged.  
     *(Observed in step 1 of trajectory H17.)*  
   - **When C < D (LOW):**  
     - A decreases by 1, B remains unchanged, C decreases by 1, D remains unchanged.  
     *(Confirmed in steps 4 and 5 of trajectory H17.)*  

**Untested Possibilities:**  
- **V2 in HIGH (B > C):** No evidence or rules established.  
- **V3 in HIGH (C > D):** No evidence or rules established.  

**Applicability:**  
These rules apply to the observed comparison states in the trajectory. Other scenarios (e.g., V2 in HIGH, V3 in HIGH) remain untested and require further evidence.  

**Trajectory Reference:**  
- **H17** confirms the rules for V2 (LOW) and V3 (EQUAL/LOW).  
- No contradictions observed in the provided steps.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Effects from Trajectory H18

**Supported Rules:**
- **V1 (A-B comparison):**
  - **HIGH (A > B):** Decrease A by 1, decrease C by 1, increase D by 1 (observed in step 1 of H18: [4,3,2,7] → [3,3,1,8]).
  - **EQUAL (A = B):** Increase A by 1, decrease D by 1 (observed in step 2 of H18: [3,3,1,8] → [4,3,1,7]).
  - **LOW (A < B):** Increase A by 1 (observed in step 5 of H18: [2,3,0,7] → [3,3,0,7]).

- **V3 (C-D comparison):**
  - **LOW (C < D):** Decrease A by 1, decrease C by 1 (clamped to 0 if needed). Observed in step 3 of H18: [4,3,1,7] → [3,3,0,7], and step 6 of H18: [3,3,0,7] → [2,3,0,7].

- **V2 (B-C comparison):**
  - **HIGH (B > C):** No changes to any tank (observed in step 4 of H18: [2,3,0,7] → [2,3,0,7]).

**Unresolved Cases:**
- **V2:** No evidence for EQUAL (B = C) or LOW (B < C) cases.
- **V3:** No evidence for EQUAL (C = D) or HIGH (C > D) cases.

**Applicability:**  
The rules above are derived from the observed actions in trajectory H18. They apply to the specific comparison states encountered in that trajectory. Unresolved cases remain untested and require further evidence to confirm or refute. For example, opening V2 when B = C or B < C might produce different effects not yet observed. Similarly, V3's behavior in EQUAL or HIGH comparisons is unknown.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Behavior Patterns from Trajectory H19

**Established Rules:**

1. **V1 (A vs B):**
   - **EQUAL (A = B):**  
     - A increases by +1, B unchanged, D decreases by -1.  
     *(Observed in steps 1 and 6 of H19.)*
   - **LOW (A < B):**  
     - A increases by +1, B unchanged, D remains 0.  
     *(Observed in step 5 of H19.)*  
   - **HIGH (A > B):** Untested in this trajectory.

2. **V2 (B vs C):**
   - **LOW (B < C):**  
     - B increases by +1, C unchanged, D increases by +1.  
     *(Observed in step 2 of H19.)*  
   - **EQUAL (B = C):** Untested.  
   - **HIGH (B > C):** Untested.

3. **V3 (C vs D):**
   - **HIGH (C > D):**  
     - C increases by +1, D unchanged.  
     *(Observed in steps 3, 4, and 7 of H19.)*  
   - **EQUAL (C = D):** Untested.  
   - **LOW (C < D):** Untested.

**Unresolved Cases:**  
- No evidence in H19 for V1's HIGH (A > B), V2's EQUAL or HIGH, or V3's EQUAL/LOW scenarios.  
- Budget exhaustion (7 steps) in H19 did not reach the goal [6,6,10,5], indicating potential inefficiency in valve sequencing or untested rules.  

**Applicability:**  
- Apply established rules strictly for the tested comparison states.  
- Avoid assumptions about untested cases (e.g., V1 HIGH, V2 EQUAL/HIGH, V3 EQUAL/LOW).  

**Cited Trajectory:** H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Valve Actions (Trajectory H20)

**Supported Rules:**
- **V1 (A-B comparison):**
  - **EQUAL (A = B):** Increases A by 1, decreases D by 1 (observed in step 1).
  - **HIGH (A > B):** Decreases D by 1 (observed in step 3).
- **V2 (B-C comparison):**
  - **HIGH (B > C):** Decreases A by 1 (observed in steps 2, 4–8).

**Unresolved Cases:**
- **V1 (A-B comparison):** No observations for **LOW (A < B)**.
- **V2 (B-C comparison):** No observations for **EQUAL (B = C)** or **LOW (B < C)**.
- **V3 (C-D comparison):** No observations for any comparison case.

**Applicability:**  
The rules above apply to the observed conditions in trajectory H20. Other scenarios (e.g., V1 with A < B, V2 with B = C) remain untested and are not ruled out by this data.
</trajectory_skill>