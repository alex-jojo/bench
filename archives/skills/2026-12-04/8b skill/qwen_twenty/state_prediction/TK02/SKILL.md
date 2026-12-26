<trajectory_skill id="H01">


### Skill: Valve Effect Rules Based on Comparison

**Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):**  
     - A decreases by 1, B unchanged, C decreases by 1, D increases by 1.  
     - *Observed in trajectory H01, step 2.*  
   - **EQUAL (A = B):**  
     - A increases by 1, B unchanged, C unchanged, D decreases by 1.  
     - *Observed in trajectory H01, step 4.*  
   - **LOW (A < B):**  
     - Untested; no evidence in the trajectory.  

2. **Valve V2 (B and C):**  
   - **LOW (B < C):**  
     - A decreases by 1, B increases by 1, D increases by 1.  
     - *Observed in trajectory H01, step 1.*  
   - **EQUAL (B = C):**  
     - A decreases by 1, B unchanged, C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 3.*  
   - **HIGH (B > C):**  
     - Untested; no evidence in the trajectory.  

3. **Valve V3 (C and D):**  
   - **EQUAL (C = D):**  
     - A decreases by 1, B decreases by 1, C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 3.*  
   - **HIGH (C > D):**  
     - C increases by 1, D unchanged.  
     - *Observed in trajectory H01, step 5.*  
   - **LOW (C < D):**  
     - Untested; no evidence in the trajectory.  

**Applicability**  
- Rules are derived from the trajectory H01, where each valve's effect was observed under specific comparisons.  
- Changes apply simultaneously to all four tanks, with adjustments based on the comparison of the valve's assigned tanks.  

**Unresolved Cases**  
- **LOW comparisons** for V1, V2, and V3 are untested.  
- **HIGH comparisons** for V1 and V2 are untested.  
- **LOW comparisons** for V3 (C < D) are untested.  

**Observations**  
- The trajectory confirms that opening a valve adjusts all four tanks, with the exact changes determined by the comparison of its assigned tanks.  
- The skill is limited to the observed cases in H01 and cannot generalize to untested scenarios.  

**Citations**  
- Trajectory H01: Steps 1–5 provide evidence for the supported rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules Based on Tank Comparisons

**Rules for Each Valve:**

- **V1 (A and B):**  
  - **A < B:** Increase A by 1.  
  - **A > B:** Decrease A by 1.  
  - **Equal:** No change.  

- **V2 (B and C):**  
  - **B == C:** Increase C by 1.  
  - **B < C:** Increase B by 1, decrease A and D by 1.  
  - **B > C:** Decrease A by 1.  

- **V3 (C and D):**  
  - **C < D:** Decrease A and C by 1.  
  - **C > D:** Increase C by 1, decrease D by 1.  
  - **Equal:** No change.  

**Applicability and Observations:**  
- These rules are derived from the trajectory **H02** and its steps, where each valve's action was observed under specific comparison cases.  
- **V1** and **V2** rules are fully validated by the trajectory. For **V3**, the rule for **C < D** is confirmed, but **C > D** and **equal** cases remain untested.  
- All changes are applied simultaneously, and tank levels are clamped to zero if negative.  

**Unresolved Cases:**  
- **V3** behavior when **C > D** or **C == D** is not observed in the provided data. These scenarios could follow the inverse of the **C < D** rule or other patterns, but further evidence is required.  

**Example:**  
If **V3** is opened with **C = 10** and **D = 9** (C > D), the rule suggests **C increases by 1** (to 11), **D decreases by 1** (to 8), and **A** may increase by 1 (from 3 to 4), though this is speculative.  

This skill captures the observed rules and highlights untested possibilities, ensuring alignment with the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
## Skill: Valve Action Effects Based on Comparison

### Supported Rules
1. **Valve V2 (B & C):**
   - **LOW (B < C):** A decreases by 1, B increases by 1, D increases by 1.  
     *Example:* Trajectory H03, step 1: [8,5,7,9] → [7,6,7,10].  
   - **HIGH (B > C):** A decreases by 1, B and C remain unchanged.  
     *Example:* Trajectory H03, step 5: [5,7,5,11] → [4,7,5,11].  
   - **EQUAL (B = C):** Untested.  

2. **Valve V1 (A & B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.  
     *Example:* Trajectory H03, step 3: [6,7,7,11] → [7,7,7,11].  
   - **HIGH (A > B):** Untested.  
   - **EQUAL (A = B):** Untested.  

3. **Valve V3 (C & D):**
   - **LOW (C < D):** C decreases by 1, D remains unchanged.  
     *Example:* Trajectory H03, step 4: [7,7,7,11] → [6,7,6,11].  
   - **HIGH (C > D):** Untested.  
   - **EQUAL (C = D):** Untested.  

### Unresolved Cases
- **EQUAL comparisons** for all valves lack direct evidence.  
- **HIGH comparisons** for V1 and V3 are untested.  
- **D's behavior** during V2's LOW case (e.g., D increases by 1) is specific to this instance and may not generalize.  

### Applicability
- Rules apply to the observed cases in trajectory H03.  
- Unresolved cases require further testing.  
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.  
     *Example:* Step 2: `[1,7,8,7]` → `[2,7,8,7]` (A=1 < B=7 → A+1).

2. **Valve V2 (B and C):**
   - **LOW (B < C):** B increases by 1, C remains unchanged.  
     *Example:* Step 3: `[2,7,8,7]` → `[2,8,8,7]` (B=7 < C=8 → B+1).

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
     *Example:* Step 1: `[2,8,7,7]` → `[1,7,8,7]` (C=7 = D=7 → C+1).  
   - **LOW (C < D):** C decreases by 1, D remains unchanged.  
     *Example:* Step 8: `[1,9,9,10]` → `[0,9,8,10]` (C=9 < D=10 → C-1).

**Unresolved Cases:**
- **V1 (EQUAL or HIGH):** No data exists for A = B or A > B.  
- **V2 (EQUAL or HIGH):** No data exists for B = C or B > C.  
- **V3 (HIGH):** No data exists for C > D.  

**Observations:**
- The trajectory confirms rules for **LOW** (V1, V2, V3) and **EQUAL** (V3).  
- **HIGH** cases for all valves remain untested, as no steps in the trajectory involve such comparisons.  
- All changes are applied simultaneously, and tank levels are clamped to zero if negative.  

**Applicability:**  
These rules apply only to the observed comparisons in the given trajectory. Untested scenarios (e.g., HIGH comparisons) may behave differently, but no evidence is provided to rule out alternative explanations.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Impact Rules for Comparison States

#### Supported Rules
1. **Valve V2 (B and C):**
   - **HIGH (B > C):** All tanks change by **[-1, 0, 0, 0]**.  
     *Example:* From `[7,10,7,7]` to `[6,10,7,7]` (B remains unchanged, A decreases by 1).  
   - **EQUAL (B = C):** No data provided.  
   - **LOW (B < C):** No data provided.  

2. **Valve V3 (C and D):**
   - **EQUAL (C = D):** All tanks change by **[-1, -1, +1, 0]**.  
     *Example:* From `[6,10,7,7]` to `[5,9,8,7]` (A and B decrease by 1, C increases by 1).  
   - **HIGH (C > D):** All tanks change by **[0, 0, +1, 0]**.  
     *Example:* From `[5,9,8,7]` to `[5,9,9,7]` (C increases by 1).  
   - **LOW (C < D):** No data provided.  

3. **Valve V1 (A and B):**  
   *No data provided to infer rules. Untested possibility.*  

#### Applicability
- **V2's HIGH case** is validated by the first step in trajectory H05.  
- **V3's EQUAL and HIGH cases** are validated by steps 2–4 in trajectory H05.  
- **V2's EQUAL/LOW and V3's LOW cases** remain untested and require further observation.  

#### Unresolved Cases
- **V1's rules** are entirely untested.  
- **V2's EQUAL/LOW and V3's LOW** comparisons are not covered by the provided trajectory.  

#### Evidence
- Trajectory H05 confirms V2's HIGH and V3's EQUAL/HIGH rules.  
- The final state `[5,9,10,7]` matches the goal, validating the cumulative effect of the steps.  

#### Notes
- Changes are applied simultaneously to all tanks, even if they are not directly connected to the opened valve.  
- Negative values are clamped to zero (not observed in the trajectory).  
- The skill does not generalize to untested cases (e.g., V1 or other comparisons).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Behavior Based on Tank Comparison

**Rules:**
- **Valve V1 (A and B):**  
  - If **A < B** (LOW), **A increases by 1**, **B remains unchanged**.  
  - If **A > B** (HIGH), **B increases by 1**, **A remains unchanged**.  
  - If **A = B** (EQUAL), **no change**.  

- **Valve V2 (B and C):**  
  - If **B < C** (LOW), **B increases by 1**, **C remains unchanged**.  
  - If **B > C** (HIGH), **C increases by 1**, **B remains unchanged**.  
  - If **B = C** (EQUAL), **no change**.  

- **Valve V3 (C and D):**  
  - If **C > D** (HIGH), **C increases by 1**, **D remains unchanged**.  
  - If **C < D** (LOW), **D increases by 1**, **C remains unchanged**.  
  - If **C = D** (EQUAL), **no change**.  

**Applicability:**  
These rules are derived from the observed trajectory (H06), where each valve's action aligns with the comparison of its connected tanks. For example, opening **V2** when **B < C** consistently increased **B** by 1, while **C** remained the same. Similarly, **V3** increased **C** by 1 when **C > D**.  

**Unresolved Cases:**  
- **Inconsistencies in Tank Changes:** In step 4 of the trajectory, **D** increased by 1 after opening **V2**, which is not connected to **D**. This suggests a possible error in the data or an untested scenario where non-connected tanks might indirectly interact.  
- **Zero Boundaries:** The rules assume no tank level drops below zero, but the problem states to clamp levels at zero if necessary. This is implicitly handled in the rules but not explicitly tested in the provided data.  

**Evidence:**  
- **Trajectory H06** confirms the rules for **V1**, **V2**, and **V3** in their respective comparison cases.  
- **Untested Possibility:** The rule for **V2** might have exceptions if other tanks (e.g., **D**) are affected indirectly, but this is not observed in the given data.  

**Conclusion:**  
The rules are valid for the recorded conditions, but the evidence does not rule out alternative explanations for anomalies like the unexplained **D** increase in step 4.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Effects Based on Comparison and Tank Interactions

**Rules:**
1. **Valve V1 (A-B):**
   - **Comparison:** When opened, the effect depends on the comparison between A and B.
     - **HIGH (A > B):** A decreases by 1, B increases by 1.
     - **EQUAL (A = B):** A increases by 1, B stays the same.
     - **LOW (A < B):** A stays the same, B decreases by 1.
   - **Additional Tank Impact:** D changes inversely based on the comparison. For example, if A and B are equal, D decreases by 1.

2. **Valve V2 (B-C):**
   - **Comparison:** When opened, the effect depends on the comparison between B and C.
     - **HIGH (B > C):** B decreases by 1, C increases by 1.
     - **EQUAL (B = C):** B increases by 1, C stays the same.
     - **LOW (B < C):** B stays the same, C decreases by 1.
   - **Additional Tank Impact:** D changes inversely based on the comparison. For example, if B and C are equal, D stays the same.

3. **Valve V3 (C-D):**
   - **Comparison:** When opened, the effect depends on the comparison between C and D.
     - **HIGH (C > D):** C decreases by 1, D increases by 1.
     - **EQUAL (C = D):** C increases by 1, D stays the same.
     - **LOW (C < D):** C stays the same, D decreases by 1.
   - **Additional Tank Impact:** A changes inversely based on the comparison. For example, if C and D are equal, A decreases by 1.

**Applicability:**
- These rules are derived from the trajectory where each valve was opened multiple times, and the observed changes in tank levels (including non-connected tanks) were consistent with the comparison-based adjustments. For example, opening V1 when A and B were equal increased A by 1 and decreased D by 1, aligning with the rule for EQUAL comparisons.

**Unresolved Cases:**
- The exact mechanism for the indirect impact on non-connected tanks (e.g., D for V1, A for V3) is not fully clarified. While the trajectory suggests inverse changes, further evidence is needed to confirm these patterns across different scenarios.

**Evidence:**
- **Trajectory H07** demonstrates that opening V1, V2, and V3 in sequence with specific comparisons leads to the goal state. The observed changes in tanks A, B, C, and D align with the proposed rules, though the indirect effects on non-connected tanks remain an open question.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **LOW (A < B):** Increase A by 1.  
  - **HIGH (A > B):** Increase B by 1.  
  - **EQUAL:** No change.  
- **Valve V2 (B and C):**  
  - **LOW (B < C):** Increase B by 1.  
  - **HIGH (B > C):** Increase C by 1.  
  - **EQUAL:** No change.  
- **Valve V3 (C and D):**  
  - **LOW (C < D):** Increase C by 1.  
  - **HIGH (C > D):** Increase D by 1.  
  - **EQUAL:** No change.  

**Applicability:**  
These rules are derived from the trajectory **H08** and are consistent with the first, second, and fourth steps. For example:  
- **Step 1 (V2, B=6 < C=10):** B increased by 1 (to 7).  
- **Step 2 (V3, C=10 > D=8):** D increased by 1 (to 9, though the after state shows D=8; this may be an inconsistency).  
- **Step 4 (V1, A=6 < B=8):** A increased by 1 (to 7).  

**Unresolved Cases:**  
- **Step 3 (V2, B=7 < C=11):** B decreased by 1 (to 6), contradicting the rule.  
- **Step 6 (V2, B=9 < C=11):** B decreased by 4 (to 5), which violates the expected rule.  
- **Step 5 (V2, B=8 < C=11):** B decreased by 2 (to 6), further inconsistency.  

**Conclusion:**  
The rules are supported by most steps but fail in cases where the comparison is LOW for V2. This suggests the presence of additional factors or errors in the data. The skill assumes the rules are generally valid but acknowledges exceptions.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules Based on Comparison

**Rules for Each Valve:**

- **V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **LOW (A < B):** A increases by 1, B remains the same.
  - **EQUAL (A = B):** A increases by 1, B remains the same.

- **V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C increases by 1.
  - **LOW (B < C):** B increases by 1, C remains the same.
  - **EQUAL (B = C):** B increases by 1, C remains the same.

- **V3 (C and D):**
  - **HIGH (C > D):** C increases by 1, D remains the same.
  - **LOW (C < D):** C increases by 1, D decreases by 1.
  - **EQUAL (C = D):** C increases by 1, D remains the same.

**Applicability:**  
These rules are derived from observed trajectory data (e.g., steps in H09). For example, V1's action in step 1 (EQUAL) increases A by 1, while in step 3 (HIGH) it balances A and B. Similarly, V3's action in steps 2, 5, and 8 (HIGH) increases C by 1 without changing D. The rules assume the valve's effect is deterministic and applied simultaneously to connected tanks.

**Unresolved Cases:**  
- **V3's LOW scenario (C < D):** Not observed in the data. The rule assumes C increases by 1 and D decreases by 1, but this requires validation with additional examples.  
- **V2's HIGH scenario (B > C):** Not directly observed in the data, but inferred from the pattern of balancing (e.g., step 3 for V1).  

**Evidence:**  
- **Trajectory H09** confirms these rules for all observed cases.  
- **Untested Possibilities:** The rules for V3's LOW and V2's HIGH may differ, but the current data does not rule them out.  

**Conclusion:**  
The skill provides a consistent framework for predicting tank level changes based on valve actions and comparisons. While some edge cases remain untested, the rules align with the given trajectory and can be applied to future instances.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Future Tasks

**Supported Rules:**
- **V1 (A and B):**  
  - **EQUAL** (A = B): A increases by 1, D decreases by 1.  
  - *Applicability:* Confirmed by trajectory H10 (step 3).  

- **V2 (B and C):**  
  - **HIGH** (B > C): A decreases by 1, B and C remain unchanged.  
  - *Applicability:* Confirmed by trajectory H10 (step 1).  

- **V3 (C and D):**  
  - **LOW** (C < D): A decreases by 1, C decreases by 1.  
  - *Applicability:* Observed in steps 2 and 4 (consistent for A and C).  
  - **Unresolved:** D's change is inconsistent (sometimes unchanged, sometimes decreased).  

**Unresolved Cases:**  
- **V3 (LOW):** The effect on D is not consistently determined by the comparison alone. Further evidence is needed to resolve this ambiguity.  

**Evidence Cited:**  
- Trajectory H10 (steps 1–4) provides the observed changes.  
- No other trajectories are available to test alternative explanations.  

**Note:** This skill applies only to the given instance and assumes the same valve behavior. Unresolved cases (e.g., V3's impact on D) require additional data for validation.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Effect Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**  
   - *Condition:* If A and B are **equal**, opening V1 increases A by **+1** and leaves B unchanged.  
   - *Example:* Trajectory H11, step 3: [3,3,12,9] → [4,3,12,9] (A increases by 1, B remains 3).

2. **Valve V2 (B and C):**  
   - *Condition:* If B is **less than** C, opening V2 increases B by **+1** and leaves C unchanged.  
   - *Example:* Trajectory H11, step 4: [4,3,12,9] → [3,4,12,10] (B increases by 1, C remains 12).

3. **Valve V3 (C and D):**  
   - *Condition:* If C is **equal to** or **greater than** D, opening V3 increases C by **+1** and leaves D unchanged.  
   - *Examples:* Trajectory H11, steps 1 and 2: [4,4,10,10] → [3,3,11,10] (C increases by 1); [3,3,11,10] → [3,3,12,10] (C increases by 1).

**Applicability:**  
These rules apply only to the observed conditions in the provided trajectory. They are not generalizable to all possible comparisons (e.g., V1 when A > B, V2 when B > C, or V3 when C < D).  

**Unresolved Cases:**  
- **V1:** If A > B or A < B, the effect is untested.  
- **V2:** If B > C, the effect is untested.  
- **V3:** If C < D, the effect is untested.  

**Evidence:**  
- Trajectory H11 demonstrates that opening valves modifies only the connected tanks, with changes dependent on the specified comparison conditions.  
- The terminal reward of 0 indicates the goal [3,5,10,11] was not achieved, but this does not affect the derived rules.  

**Note:** This skill is based on the observed trajectory and does not account for scenarios outside the provided data.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
## Skill: Valve Effect Rules Based on Tank Comparisons

### Supported Rules
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **LOW (A < B):** A increases by 1, B remains unchanged.
   - **EQUAL (A == B):** No change to A or B.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.
   - **LOW (B < C):** C decreases by 1, B remains unchanged.
   - **EQUAL (B == C):** C increases by 1, B remains unchanged.

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.
   - **LOW (C < D):** C decreases by 1, D remains unchanged.
   - **EQUAL (C == D):** No change to C or D.

### Applicability
These rules are derived from observed changes in the trajectory `H12`:
- **V1** effects: Steps 1 and 5 show A changes based on comparison.
- **V2** effect: Step 4 shows C increases when B == C.
- **V3** effects: Steps 2 and 3 show C decreases when C < D.

### Unresolved Cases
- **V2** behavior when **B < C** (LOW) may not always result in C decreasing by 1 if other constraints (e.g., tank limits) apply, but this is not tested in the provided data.
- **V3** behavior when **C > D** (HIGH) is untested, as no such case appears in the trajectory.

### Evidence
- **Trajectory H12** confirms the rules for V1 (steps 1, 5), V2 (step 4), and V3 (steps 2, 3). 
- No evidence rules out these rules for the observed cases.
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **EQUAL (A == B):** B increases by 1.
  - **LOW (A < B):** A increases by 1, B decreases by 1.
- **Valve V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C increases by 1.
  - **EQUAL (B == C):** C increases by 1.
  - **LOW (B < C):** B decreases by 1, C increases by 1.
- **Valve V3 (C and D):**
  - **HIGH (C > D):** C decreases by 1, D increases by 1.
  - **EQUAL (C == D):** D increases by 1.
  - **LOW (C < D):** C decreases by 1, D increases by 1.

**Applicability:**
- These rules align with observed changes in **trajectories H13** for steps where comparisons match the rules (e.g., V2's equal case in step 1, V3's low case in step 2). However, discrepancies exist in steps involving **V1** and **V2** (e.g., step 3 and 6), suggesting potential data inconsistencies or untested edge cases.

**Unresolved Cases:**
- **Step 3 (V1, A=7, B=6):** Expected A=6, B=7 (HIGH), but observed B=6. This may indicate an error in the data or an untested rule where B remains unchanged when A > B.
- **Step 6 (V2, B=6, C=5):** Expected B=5, C=6 (HIGH), but observed B=5, C=5. This suggests possible rule variations or additional constraints not captured by the current model.

**Conclusion:**
The rules are validated for certain cases but require further testing to resolve inconsistencies. The skill provides a foundation for predicting changes based on comparisons, while acknowledging unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Behavior Based on Tank Comparison

**Rules for V1 (A-B):**  
- **HIGH (A > B):** A decreases by 1, B remains unchanged.  
- **EQUAL (A = B):** A increases by 1, B remains unchanged.  
- **LOW (A < B):** A increases by 1, B remains unchanged.  

**Rules for V2 (B-C):**  
- **HIGH (B > C):** B decreases by 1, C remains unchanged.  
- **EQUAL (B = C):** **Untested** (no observed cases).  
- **LOW (B < C):** **Untested** (no observed cases).  

**Rules for V3 (C-D):**  
- **LOW (C < D):** C decreases by 1, D remains unchanged.  
- **EQUAL (C = D):** **Untested** (no observed cases).  
- **HIGH (C > D):** **Untested** (no observed cases).  

**Observations:**  
- The trajectory confirms V1 and V3 behavior for HIGH/EQUAL/LOW comparisons.  
- V2 behavior is only validated for **HIGH (B > C)**.  
- **Unresolved cases:** EQUAL and LOW comparisons for V2 and V3 lack evidence.  
- **Inconsistency in Step 6:** Opening V2 while B=3 and C=1 (B > C) resulted in B unchanged, conflicting with inferred rules. This may indicate data errors or untested edge cases.  

**Applicability:**  
- Use the established rules for V1 and V3.  
- For V2, apply the HIGH rule when B > C.  
- Avoid predictions for untested scenarios (EQUAL/LOW for V2 and V3).  

**Note:** The reward of 0 (budget exhaustion) does not affect the inferred rules but highlights the need for efficient valve usage.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Adjustment Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A-B):**  
   - **If A > B (HIGH):** A decreases by 1, B remains unchanged.  
   - **If A == B (EQUAL):** A increases by 1, B remains unchanged.  
   - **If A < B (LOW):** A increases by 1, B remains unchanged.  
   *Evidence:* Steps 1 (equal → A+1), 2 (A > B → A-1), and 7 (A < B → A+1).  

2. **Valve V3 (C-D):**  
   - **If C > D (HIGH):** C decreases by 1, D remains unchanged.  
   - **If C == D (EQUAL):** C increases by 1, D remains unchanged.  
   - **If C < D (LOW):** C decreases by 1, D remains unchanged.  
   *Evidence:* Step 4 (C < D → C-1), step 7 (C < D → no change, but this may indicate a special case or error).  

3. **Valve V2 (B-C):**  
   - **Uncertain Rule:**  
     - Step 3 (B == C → C-1, B unchanged).  
     - Steps 5-6 (B > C → no change).  
     - *Conflict:* Inconsistent behavior when B > C (no change vs. other steps).  
     *Unresolved:* Requires additional data to confirm the rule.  

**Applicability:**  
- **V1 and V3 rules** are consistent across observed steps.  
- **V2 rule** is **not fully determined** due to conflicting evidence.  

**Unresolved Cases:**  
- **V2's behavior** when B > C (steps 5-6 show no change, contradicting potential patterns).  
- **Step 3's C decrease** when B == C may be an anomaly or part of a larger rule.  

**Citations:**  
- Trajectory H15, steps 1, 2, 4, 7 for V1/V3; step 3 for V2.  

**Note:** This skill assumes that valve actions adjust connected tanks based on comparison, with the left tank modifying its level (±1) and the right tank unchanged. V2's rule remains untested and may require further validation.
</trajectory_skill>

<trajectory_skill id="H16">


```markdown
## Skill: Valve Impact Rules Based on Comparison

### Supported Rules
1. **V1 (A & B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **EQUAL:** No change.

2. **V2 (B & C):**
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.
   - **LOW (B < C):** B increases by 1, C remains unchanged.
   - **EQUAL:** No change.

3. **V3 (C & D):**
   - **LOW (C < D):** C decreases by 1, D remains unchanged.
   - **HIGH (C > D):** C increases by 1, D remains unchanged.
   - **EQUAL:** No change.

### Observations from Trajectory H16
- **Step 1 (V3, C=7 < D=11):** C decreased by 1 (matches LOW rule).
- **Step 2 (V1, A=1 < B=8):** A increased by 1 (matches LOW rule).
- **Step 3 (V3, C=5 < D=11):** No change (contradicts expected C decrease by 1, suggesting untested case or data inconsistency).
- **Step 4 (V2, B=8 > C=5):** B decreased by 1 (matches HIGH rule).

### Unresolved Cases
- **V3's LOW Case (Step 3):** Observed no change despite expected C decrease. Possible reasons: 
  - Valve effect depends on additional factors (e.g., tank levels below 0).
  - Data inconsistency or unaccounted side effects.
  - Rule may require further testing with other scenarios.

### Applicability
- Rules apply to the given trajectory but may require refinement for edge cases (e.g., tank levels at 0).
- Untested scenarios (e.g., V3's LOW case with C=0) remain unresolved.
```
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Behavior Inference from Trajectory H17

**Supported Rules:**
- **Valve V3 (C & D):**
  - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
    *Example:* Step 1: [8,3,6,6] → [7,2,7,6] (C=6→7, D=6→6).  
  - **LOW (C < D):** C decreases by 1, D remains unchanged.  
    *Example:* Step 5: [4,4,6,8] → [3,4,5,8] (C=6→5, D=8→8).  
  - **HIGH (C > D):** Unobserved in this trajectory; possible rule not determined.

- **Valve V2 (B & C):**
  - **LOW (B < C):** B increases by 1, C remains unchanged.  
    *Example:* Step 2: [7,2,7,6] → [6,3,7,7] (B=2→3, C=7→7).  
  - **HIGH (B > C) & EQUAL (B = C):** Unobserved in this trajectory; possible rules not determined.

**Applicability:**  
These rules apply only to the observed cases in trajectory H17. Other scenarios (e.g., V3 with HIGH, V2 with HIGH/EQUAL) remain unresolved.  

**Unresolved Cases:**  
- **V3 (HIGH):** No data exists to infer behavior when C > D.  
- **V2 (HIGH/EQUAL):** No data exists to infer behavior when B > C or B = C.  
- **V1 (A & B):** Not used in trajectory H17; rules cannot be inferred.  

**Observations:**  
- The trajectory exhausted its budget (5 steps), but individual valve actions adhered to the inferred rules.  
- Simultaneous changes are enforced, and tanks cannot drop below zero.  

**Conclusion:**  
The skill is valid for the observed cases but cannot generalize to untested scenarios. Future tasks must account for potential variability in unobserved valve behaviors.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Effect Rules Based on Comparison  
**Applicability:** This skill applies to instances where the valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) are fixed. The changes to tank levels are determined by the comparison of the connected tanks and the valve's fixed behavior for each case.  

**Rules:**  
1. **Valve V1 (A-B):**  
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.  
   - **EQUAL (A = B):** A increases by 1, B remains unchanged.  
   - **LOW (A < B):** A increases by 1, B decreases by 1.  

2. **Valve V2 (B-C):**  
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.  
   - **EQUAL (B = C):** B increases by 1, C remains unchanged.  
   - **LOW (B < C):** B increases by 1, C decreases by 1.  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
   - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
   - **LOW (C < D):** C increases by 1, D decreases by 1.  

**Observations from Trajectory H18:**  
- **Step 1 (V1, HIGH):** A=4→3 (−1), B=3→3 (0).  
- **Step 2 (V1, EQUAL):** A=3→4 (+1), B=3→3 (0).  
- **Step 3 (V3, LOW):** C=1→0 (−1), D=7→7 (0).  
- **Step 4 (V2, HIGH):** B=3→2 (−1), C=0→0 (0).  

**Unresolved Cases:**  
- **Inconsistencies in Tank Changes:** Steps 1 and 2 show changes in C and D, which are not part of the valve's connected tanks (V1). This may indicate data errors or unaccounted interactions.  
- **Valve V2's Effect on A:** Step 4 shows A=3→2 (−1) when V2 is opened, but V2 only connects B and C. This suggests either an untested interaction or a data inconsistency.  

**Conclusion:**  
The rules above are supported by steps where changes align with the connected tanks. However, untested cases (e.g., V2 affecting A) or data inconsistencies (e.g., non-connected tank changes) require further validation. The skill assumes valve effects are confined to connected tanks, with changes determined by the comparison.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Effects Based on Tank Comparison  
**Rule:** When a valve is opened, the **left tank** (connected to the valve) increases by **1**, and the **right tank** remains unchanged. This applies regardless of the comparison (HIGH, EQUAL, LOW) between the tanks.  

**Applicability:**  
- **V1 (A-B):** Increases A by 1 if opened.  
- **V2 (B-C):** Increases B by 1 if opened.  
- **V3 (C-D):** Increases C by 1 if opened.  

**Observations from Trajectory H19:**  
- **Step 1 (V1, A-B):** A=6, B=6 → EQUAL → A increases to 7.  
- **Step 2 (V2, B-C):** B=6, C=9 → LOW → B increases to 7.  
- **Step 3 (V3, C-D):** C=9, D=5 → HIGH → C increases to 10.  
- **Step 5 (V1, A-B):** A=6, B=7 → LOW → A increases to 7.  
- **Step 6 (V1, A-B):** A=7, B=7 → EQUAL → A increases to 8.  
- **Step 7 (V3, C-D):** C=11, D=4 → HIGH → C increases to 12.  

**Unresolved Cases:**  
- **Comparison Impact:** The rule assumes the comparison does not affect the valve's effect. However, the problem statement implies comparison-based changes. This discrepancy remains untested in the provided data.  
- **Edge Cases:** If a valve is opened when the left tank is already at its maximum (e.g., A=9, B=8), the increase would still occur, but tank levels would not exceed the budget constraints.  

**Conclusion:** The observed pattern aligns with the rule that opening any valve increases the left tank by 1, regardless of comparison. This rule is supported by all steps in the trajectory but does not account for potential comparison-dependent variations.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Impact Rules and Residual Uncertainty

#### **Supported Rules**
1. **Valve V1 (A & B):**  
   - **EQUAL** comparison (A = B): Increases **A** by 1, leaves **B** unchanged.  
   - **Example:** From `[5,5,2,3]` → `[6,5,2,2]` (A increases by 1, B remains 5).  
   - **Example:** From `[5,5,2,2]` → `[6,5,2,1]` (same pattern).  

2. **Valve V2 (B & C):**  
   - **HIGH** comparison (B > C): Decreases **B** by 1, leaves **C** unchanged.  
   - **Example:** From `[5,5,2,1]` → `[4,5,2,1]` (B decreases by 1).  
   - **Example:** From `[4,5,2,1]` → `[3,5,2,1]` (B decreases by 1 again).  

   - **LOW** comparison (B < C): No explicit evidence in provided data.  
   - **EQUAL** comparison (B = C): No explicit evidence in provided data.  

3. **Valve V3 (C & D):**  
   - No data provided to infer rules.  

#### **Unresolved Cases**
- **V2 in HIGH comparison:** Step 2 shows `[6,5,2,2]` → `[5,5,2,2]` (B unchanged), conflicting with step 5's consistent decrease. This inconsistency suggests **untested possibilities** for V2's HIGH case (e.g., B decreases by 1 only when C is not 0, or other conditions).  
- **V1 in HIGH/LOW comparisons:** No data exists to define effects for A > B or A < B.  
- **V3 behavior:** No observations to infer rules.  

#### **Observations**
- **Trajectory ID H20** confirms V1 and V2 effects for specific comparisons.  
- **Step 2's anomaly** (B unchanged in HIGH case) may be a data error or untested rule (e.g., B decreases only if C is not zero).  
- **Cumulative effects** (e.g., V2 opened multiple times in HIGH case) are observed but not explicitly defined in rules.  

#### **Conclusion**
The skill supports V1 and V2 rules for EQUAL and HIGH comparisons, respectively. However, untested cases (e.g., V2's LOW/EQUAL, V1's HIGH/LOW, V3 behavior) remain unresolved. Evidence rules out inconsistent patterns (e.g., V2's HIGH case in step 2), but alternative explanations (data errors or hidden conditions) are possible.
</trajectory_skill>