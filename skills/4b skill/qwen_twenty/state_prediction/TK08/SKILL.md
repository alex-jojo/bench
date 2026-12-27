<trajectory_skill id="H01">


**Skill Output:**  
The trajectory H01 establishes the following rules for valve changes:  
- **V1 (A/B):**  
  - **LOW (A < B):** Δ = [0, -1, 0, +1] (e.g., [3,4,4,5] → [3,3,4,6]).  
  - **EQUAL (A = B):** Δ = [ +1, -1, -1, 0 ] (e.g., [3,3,4,6] → [4,2,3,6]).  
- **V2 (B/C):**  
  - **HIGH (B > C):** Δ = [0, +1, -1, 0] (e.g., [3,3,2,7] → [2,4,1,7]).  
- **V3 (C/D):**  
  - **LOW (C < D):** Δ = [0, 0, -1, +1] (e.g., [4,2,3,6] → [3,3,2,7]).  

**Applicability:**  
- These rules are derived from the trajectory's steps, where each valve's action and comparison case directly determine the delta vector.  
- **Unresolved cases:**  
  - V1's **HIGH (A > B)** case is not tested in the trajectory.  
  - V2's **LOW (B < C)** and **EQUAL (B = C)** cases are untested.  
  - V3's **HIGH (C > D)** case is untested.  

**Evidence:**  
- The trajectory confirms the rules for V1 (LOW, EQUAL), V2 (HIGH), and V3 (LOW).  
- No contradictions in the steps, but untested scenarios (e.g., V1 HIGH) remain possible.  

**Conclusion:**  
The rules are supported by the trajectory's steps, but other comparison cases for valves are not validated. Future steps with untested scenarios may refine or contradict these rules.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill Output:**

Based on the trajectory, the following rules are supported for valve operations:

1. **V1 (A & B):**  
   - **Comparison: HIGH (B > A)** → Delta: `[0, -1, 0, 0]`  
     (e.g., when B > A, B decreases by 1, others unchanged.)

2. **V2 (B & C):**  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, -1, 0, 0]`  
     (e.g., when B = C, both B and A decrease by 1, C and D unchanged.)  
   - **Comparison: HIGH (C > B)** → Delta: `[0, 0, 0, 0]`  
     (e.g., when C > B, no changes occur.)

3. **V3 (C & D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, 0, -1]`  
     (e.g., when C > D, D decreases by 1, others unchanged.)

**Unresolved Cases:**  
- **V2 (B & C):** If B < C (LOW), no data exists to infer rules.  
- **V1 (A & B):** If B = A (EQUAL) or B < A (LOW), no data exists.  
- **V3 (C & D):** If C = D (EQUAL) or C < D (LOW), no data exists.  

**Evidence:**  
- Trajectory ID "H02" confirms the rules for V1 (HIGH), V2 (EQUAL, HIGH), and V3 (HIGH).  
- All changes are applied simultaneously, with tank levels clamped to zero if negative.  

**Conclusion:**  
The rules are validated for specific comparison cases in the trajectory, but other cases remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill Output:**

Based on the trajectory H03, the following rules are supported for valve operations:

1. **Valve V3**:
   - **Comparison: EQUAL (C = D)** → Delta vector: `[1, 0, 0, 0]` (A increases by 1, others unchanged).
   - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, -1, 1]` (A decreases by 1, C decreases by 1, D increases by 1).

2. **Valve V2**:
   - **Comparison: EQUAL (B = C)** → Delta vector: `[-1, 0, 0, 0]` (B decreases by 1, others unchanged).

3. **Valve V1**:
   - **Comparison: LOW (A < B)** → Delta vector: `[0, 0, 0, 0]` (no change).

**Unresolved Cases**:
- **High comparison cases** for all valves (e.g., V1: A > B, V2: B > C, V3: C > D) are not observed in the trajectory and cannot be inferred. These cases remain untested and may have different rules.

**Key Observations**:
- The delta vector for V3 in EQUAL case increases A by 1, which contradicts the valve's assigned tanks (C and D). This suggests a possible inconsistency in the problem setup or trajectory data.
- The delta vector for V2 in EQUAL case decreases B by 1, aligning with the valve's assigned tanks (B and C).
- The delta vector for V1 in LOW case results in no change, which may indicate a rule where the valve has no effect when the comparison is LOW.

**Conclusion**:
The supported rules are derived from the observed steps, but high comparison cases for all valves remain unresolved. The trajectory confirms specific rules for V3 (EQUAL and LOW), V2 (EQUAL), and V1 (LOW), while other scenarios require further evidence.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

**Supported Rules:**
1. **V1 (A, B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`  
     *Example:* When A=5, B=9 (LOW), B decreases by 1 (to 8), others unchanged.

2. **V2 (B, C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, +1, -1, 0]`  
     *Example:* When B=8, C=2 (HIGH), B increases by 1 (to 9), C decreases by 1 (to 1).

3. **V3 (C, D):**  
   - **Comparison: LOW (C < D)** → Delta: `[0, 0, -1, +2]`  
     *Example:* When C=1, D=9 (LOW), C decreases by 1 (to 0), D increases by 2 (to 11).

**Unresolved Cases:**
- **V2 (HIGH):** In step 5, the delta vector `[ -1, +1, 0, 0 ]` contradicts the earlier rule. This suggests the delta may vary based on tank values, violating the problem's fixed rule assumption.
- **V3 (LOW):** Step 8 shows a delta `[0, 0, 0, +1]`, conflicting with step 4's `[0, 0, -1, +2]`. This indicates possible inconsistencies in the trajectory data or an unaccounted rule.

**Citations:**
- **Trajectory ID H04:** Steps 1, 2, 3, 4, 5, 8 provide evidence for the rules above.  
- **Observations:** The delta vectors are consistent for V1 and V2 in some cases but inconsistent for V3 and V2 in others.  

**Conclusion:** The rules derived from the trajectory are valid for the observed cases, but the inconsistency in V2 and V3's HIGH/LOW cases suggests unresolved possibilities. Further data or clarification is needed to confirm the fixed delta vectors.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill Output:**

Based on trajectory H05, the following rules are supported:

1. **V1 (A/B):**
   - **HIGH (A > B):** Delta [0, +1, 0, 0] (e.g., step 2: A=7→7, B=4→5).
   - **EQUAL (A = B):** Delta [+1, -1, 0, 0] (e.g., step 4: A=6→7, B=6→5).

2. **V2 (B/C):**
   - **HIGH (B > C):** Delta [0, 0, 0, 0] (e.g., step 3: B=6→6, C=2→2).

3. **V3 (C/D):**
   - **LOW (C < D):** Delta [-1, 0, -1, +1] (e.g., step 1: C=4→3, D=5→6).

**Unresolved Cases:**
- V1 **LOW (A < B)**: No data.
- V2 **EQUAL (B = C)** or **LOW (B < C)**: No data.
- V3 **EQUAL (C = D)** or **HIGH (C > D)**: No data.

**Evidence:**
- Step 1 (V3, LOW): Confirmed delta [-1, 0, -1, +1].
- Step 2 (V1, HIGH): Confirmed delta [0, +1, 0, 0].
- Step 4 (V1, EQUAL): Confirmed delta [+1, -1, 0, 0].
- Step 3 (V2, HIGH): Confirmed delta [0, 0, 0, 0].

**Unverified Possibilities:**
- V2's EQUAL/LOW cases could involve no change (like step 3), but no data to confirm.
- V3's EQUAL/HIGH cases remain untested. 

This skill applies the observed rules to future instances, while unresolved cases require further data.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Output:**

The observed trajectory establishes the following rules for valve **V2** and **V3**, based on the provided steps:

1. **Valve V2 (B, C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
     - This is confirmed in steps 2–5, where B increases and C decreases consistently when B > C.

2. **Valve V3 (C, D):**  
   - **Comparison Case: EQUAL (C = D)**  
     - Delta: `[0, 0, 0, 0]` (no change to C or D).  
     - However, the first step’s after state shows **A increases by 1** ([10,6,5,5] → [11,6,5,5]), which contradicts the problem’s assertion that only the specified valve’s tanks are affected. This suggests an **unresolved inconsistency** in the first step’s data, possibly due to an error or special case not covered by the general rule.

**Unverified Possibility:**  
The first step’s delta for **V3** (EQUAL comparison) includes an unexpected **+1 to A**, which is not part of V3’s assigned tanks (C, D). This could imply a hidden rule or data anomaly, but the evidence does not confirm this. The general rule for V3 (EQUAL → [0,0,0,0]) is supported by the rest of the trajectory, but the first step remains unexplained.

**Supported Rules:**  
- **V2 (B, C):** HIGH → B+1, C-1.  
- **V3 (C, D):** EQUAL → C+0, D+0.  

**Resolving Uncertainty:**  
The first step’s anomaly (A increasing with V3) is untested and not confirmed by subsequent steps, so it is preserved as an unresolved case. The rules for V2 are fully validated by the trajectory.
</trajectory_skill>

<trajectory_skill id="H07">


The skill output is derived from analyzing the provided trajectory, identifying consistent rules for valve actions and their associated comparison cases. Here's the structured interpretation:

---

### **Supported Rules**  
1. **V2 (B & C):**  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[-1, +1, -1, 0]`  
     - **Explanation:** When B > C, V2 increases B by 1 and decreases C by 1, while A and D remain unchanged (or A decreases by 1 in the first step, though this may indicate an unexplained anomaly).  

2. **V3 (C & D):**  
   - **Comparison Case: LOW (C < D)**  
     - **Delta Vector:** `[-1, 0, -1, +1]` (first occurrence)  
     - **Delta Vector:** `[0, 0, -1, +1]` (second occurrence)  
     - **Note:** Inconsistent deltas for the same comparison case, suggesting potential data anomalies or alternative rules not captured by the problem's fixed-logic assumption.  

3. **V1 (A & B):**  
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** `[0, -1, 0, +1]`  
     - **Explanation:** When A < B, V1 decreases B by 1 and increases D by 1, while A and C remain unchanged.  

---

### **Unresolved Cases**  
- **V3's Delta Inconsistency:**  
  - For the same comparison case (C < D), the delta vector changes between steps. This contradicts the problem's assertion that each valve has a fixed delta for each comparison case. Possible explanations:  
    - **Data Error:** The trajectory may contain inconsistent or incorrect after-states.  
    - **Alternative Rule:** The delta might depend on additional factors (e.g., cumulative changes, tank-specific rules), which are not explicitly defined.  

- **V2's Fifth Step Anomaly:**  
  - When V2 is opened with B > C (before: [0,9,1,12]), the after-state remains unchanged. This suggests a delta of `[0,0,0,0]`, conflicting with the previously derived rule for HIGH comparison.  

---

### **Key Observations**  
- **Trajectory ID H07:**  
  - The sequence of valve openings (V2 → V3 → V3 → V1 → V2 → V1) successfully reaches the goal state `[0,8,1,13]` with a reward of 1, indicating correct application of rules.  
  - The final step (V1 opened with A < B) confirms the delta rule for V1, but the fifth step (V2 opened with B > C) fails to apply the expected delta, highlighting a potential inconsistency in the data.  

- **Unverified Possibilities:**  
  - The delta for V3 under LOW comparison may vary based on tank values, violating the problem's fixed-logic premise.  
  - The fifth step's zero delta for V2 under HIGH comparison could imply a special condition or data error.  

---

### **Conclusion**  
The rules for V1 and V2 are consistently supported by the trajectory, but V3's behavior under LOW comparison remains unresolved. The skill output reflects the derived rules and highlights the need for further validation of the trajectory data to resolve inconsistencies.
</trajectory_skill>

<trajectory_skill id="H08">


The supported rules for the valves and comparison cases, derived from the trajectory, are:

- **V1**:
  - **LOW (A < B)**: `[0, -1, 0, +1]` (A and B unchanged, D increases by 1).
  - **EQUAL (A = B)**: `[+1, -1, 0, 0]` (A increases by 1, B decreases by 1).
  - **HIGH (A > B)**: `[0, +1, 0, 0]` (B increases by 1).

- **V2**:
  - **LOW (B < C)**: `[0, -1, 0, 0]` (B decreases by 1).

- **V3**:
  - **HIGH (C > D)**: `[0, 0, 0, -1]` (D decreases by 1).

These rules are confirmed by the trajectory steps. Unresolved cases include:
- **V2** with **EQUAL (B = C)** or **HIGH (B > C)**.
- **V3** with **EQUAL (C = D)** or **LOW (C < D)**.

No evidence exists to determine these untested scenarios, leaving them as possibilities. The trajectory only covers specific cases, so generalizations beyond these remain speculative.
</trajectory_skill>

<trajectory_skill id="H09">


The supported rules are derived from the provided trajectory, where each valve's effect is determined by the comparison between its assigned tanks before opening.  

**Rules:**  
- **V1 (A, B):**  
  - **HIGH (A > B):** Delta [0, +1] (A unchanged, B increases by 1).  
  - **Unresolved:** No evidence for EQUAL or LOW cases.  

- **V2 (B, C):**  
  - **LOW (B < C):** Delta [-1, 0] (B decreases by 1, C unchanged).  
  - **Unresolved:** No evidence for HIGH or EQUAL cases.  

- **V3 (C, D):**  
  - **LOW (C < D):** Delta [0, 0, -1, +1] (C decreases by 1, D increases by 1).  
  - **Unresolved:** No evidence for HIGH or EQUAL cases.  

**Unresolved Cases:**  
- Other comparison cases (HIGH, EQUAL) for all valves are not tested in the trajectory.  
- The rules for V1, V2, and V3 in non-LOW (for V2/V3) or non-HIGH (for V1) comparisons remain unverified.  

**Evidence:**  
- V1's HIGH case is confirmed by steps 4 and 5.  
- V2's LOW case is confirmed by steps 1–3, 6, and 8.  
- V3's LOW case is confirmed by step 7.  

**Untested Possibilities:**  
- Valves may behave differently in HIGH or EQUAL comparisons (e.g., V2 in HIGH could have a different delta).  
- The trajectory does not include cases where tanks are equal (EQUAL) for any valve.  

This skill is based on the observed data and cannot generalize beyond the tested cases.
</trajectory_skill>

<trajectory_skill id="H10">


The skill derived from the trajectory identifies specific delta vectors for valve actions based on comparison cases.  

**Supported Rules:**  
- **V2 (B & C) in EQUAL case:** Delta vector `[-1, -1, 0, 0]` (A and B decrease by 1, C and D unchanged).  
- **V2 (B & C) in LOW case:** Delta vector `[0, -1, 0, 0]` (B decreases by 1, others unchanged).  
- **V3 (C & D) in HIGH case:** Delta vector `[-1, 0, 0, -1]` (A and D decrease by 1, C unchanged).  

**Unresolved Cases:**  
- **V2 in HIGH case (B > C):** No data to infer rules.  
- **V3 in LOW case (C < D):** No data to infer rules.  

**Observations:**  
- The delta for V2 in EQUAL and LOW cases consistently affects B and A, suggesting a pattern unrelated to valve assignments.  
- V3's HIGH case delta impacts A and D, which are not assigned to V3, indicating potential unexplained rules.  

**Conclusion:**  
The trajectory confirms rules for specific valve-comparison pairs but leaves other cases untested. Future steps require additional data to resolve unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Output:**  
The trajectory provides evidence for the following rules:  

1. **V1 (A/B):**  
   - **HIGH (A > B):** Delta [0, +1, 0, 0] (observed in step 1).  
   - **LOW (A < B):** Delta [0, -1, 0, 0] (observed in step 4).  
   - **EQUAL (A = B):** Untested; no data.  

2. **V2 (B/C):**  
   - **HIGH (B > C):** Delta [0, +1, -1, 0] (observed in step 3).  
   - **LOW (B < C) or EQUAL:** Untested; no data.  

3. **V3 (C/D):**  
   - **LOW (C < D):** Delta [0, 0, -1, +1] (observed in step 2).  
   - **HIGH (C > D) or EQUAL:** Untested; no data.  

**Unresolved Cases:**  
- V1's EQUAL case, V2's LOW/EQUAL, and V3's HIGH/EQUAL remain untested.  
- The trajectory’s reward of 0 indicates the goal [5,3,0,9] was not reached, but individual steps followed correct delta rules (e.g., V1 HIGH, V3 LOW, V2 HIGH, V1 LOW).  

**Supported Rules:**  
- V1's HIGH/LOW deltas are confirmed.  
- V2's HIGH delta and V3's LOW delta are confirmed.  
- No contradictions in the observed steps.  

**Note:** A single example (e.g., V1 HIGH) does not prove a general rule. Untested cases may have different deltas, but the evidence here only supports the observed rules.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**  
Based on the trajectory H12, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **Comparison Case LOW (A < B):** Delta = [0, -1, 0, +1].  
     - Example: Step 2 (before [5,8,3,1] → after [5,7,3,2]).  
   - **Comparison Case EQUAL (A = B):** Delta = [1, -1, -1, 0].  
     - Example: Step 5 (before [6,6,3,3] → after [7,5,2,3]).  

2. **Valve V3 (C/D):**  
   - **Comparison Case HIGH (C > D):** Delta = [-1, 0, 0, -1].  
     - Example: Step 1 (before [6,8,3,2] → after [5,8,3,1]).  
   - **Comparison Case EQUAL (C = D):** Delta = [1, 0, 0, 0].  
     - Example: Step 4 (before [5,6,3,3] → after [6,6,3,3]).  

**Unresolved Cases:**  
- **Valve V2 (B/C):** No data in the trajectory to determine its rules.  
- **Valve V1 (HIGH comparison):** No evidence for A > B scenarios.  
- **Valve V3 (LOW comparison):** No evidence for C < D scenarios.  

**Evidence Rules Out:**  
- **V1 with HIGH comparison (A > B):** No observed cases to confirm or deny behavior.  
- **V3 with LOW comparison (C < D):** No observed cases to confirm or deny behavior.  

**Notes:**  
The delta vectors are applied to all four tanks simultaneously, even if the valve only connects to two tanks. This approach aligns with the trajectory’s step 4, where V3’s delta [1, 0, 0, 0] affects all tanks. The skill is derived solely from the provided trajectory and does not assume external rules.
</trajectory_skill>

<trajectory_skill id="H13">


The supported rules for the instance are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks based on the comparison case between its controlled tanks. 

**Rules:**
- **V1 (A/B):**
  - **LOW (A < B):** Delta `[0, -1, 0, +1]` (A unchanged, B decreases by 1, D increases by 1).
  - **EQUAL (A = B):** Delta `[+1, -1, -1, 0]` (A increases by 1, B decreases by 1, C decreases by 1).
- **V2 (B/C):**
  - **EQUAL (B = C):** Delta `[-1, -1, 0, 0]` (A and B decrease by 1).
  - **LOW (B < C):** Delta `[0, 0, 0, 0]` (no change).
- **V3 (C/D):**
  - **EQUAL (C = D):** Delta `[+1, 0, 0, 0]` (A increases by 1).

**Unresolved Cases:**
- **V1** in **HIGH (A > B)**: No data in the trajectory.
- **V2** in **HIGH (B > C)**: No data.
- **V3** in **HIGH (C > D)**: No data.
- **V2** in **EQUAL** (step 5) has a delta of `[0, 0, 0, 0]`, which contradicts the earlier rule for EQUAL (step 1), but this is an exception not covered by the given data.

**Evidence:**
- Trajectory ID: **H13**. Steps 1–6 validate the rules for V1 (LOW/EQUAL), V2 (EQUAL/LOW), and V3 (EQUAL). The discrepancy in V2's EQUAL case (step 5) suggests an exception not captured by the rules. 

**Conclusion:** The rules are supported by the trajectory's steps, but other comparison cases remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill Output:**

Based on the provided trajectory, the following rules are supported for the valves and comparison cases:

1. **V2 (B and C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[-1, +1, -1, 0]`  
     - Applies to all four tanks.  
     - Verified in steps 1, 2, and 4.  

2. **V3 (C and D):**  
   - **Comparison Case: LOW (C < D)**  
     - Delta: `[-1, 0, -1, +1]`  
     - Applies to all four tanks.  
     - Verified in step 3.  

3. **V1 (A and B):**  
   - **Comparison Case: LOW (A < B)**  
     - Delta: `[0, -1, 0, 0]`  
     - Applies to all four tanks.  
     - Verified in step 5.  

**Unresolved Case:**  
Step 6 (before: `[1,8,0,7]`, valve: `V2`, after: `[1,8,0,7]`) contradicts the rule for V2 in HIGH. Applying the delta `[-1, +1, -1, 0]` would change A to 0, B to 9, C to -1 (→ 0), and D to 7, but the after state remains unchanged. This suggests either an error in the trajectory or an untested possibility where the delta for V2 in HIGH is not fixed.  

**Supported Rules:**  
- The rules for V2 in HIGH, V3 in LOW, and V1 in LOW are consistent with the trajectory.  
- The inconsistency in step 6 indicates that further evidence is needed to resolve the rule for V2 in HIGH.  

**Citation:**  
- Trajectory ID: `H14`  
- Observations: Steps 1, 2, 3, 5 confirm the rules, while step 6 highlights an unresolved case.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
### Skill: Valve Rules and Delta Vectors

**Supported Rules:**
- **V3 (C, D)**:  
  - **LOW** (C < D): Delta `[ -1, 0, -1, +1 ]`  
- **V2 (B, C)**:  
  - **HIGH** (B > C): Delta `[ -1, +1, -1, 0 ]`  
- **V1 (A, B)**:  
  - **HIGH** (A > B): Delta `[ 0, +1, 0, 0 ]`  
  - **LOW** (A < B): Delta `[ 0, -1, 0, +1 ]`  

**Applicability:**
- All rules are validated by trajectory steps (e.g., V3 LOW in steps 1–3, V2 HIGH in step 6, V1 HIGH/LOW in steps 4 and 7).  
- No conflicting deltas observed for the same valve/comparison case.  

**Unresolved Cases:**
- **V1 (A, B)**:  
  - **EQUAL** (A = B): No evidence. Delta could be `[ 0, 0, 0, 0 ]` (zero change) or other values.  
- **V2 (B, C)**:  
  - **EQUAL** (B = C): No evidence. Delta could be `[ 0, 0, 0, 0 ]` or other values.  
- **V3 (C, D)**:  
  - **EQUAL** (C = D): No evidence. Delta could be `[ 0, 0, 0, 0 ]` or other values.  

**Evidence-Based Rules:**
- The delta vectors for V3 LOW, V2 HIGH, and V1 HIGH/LOW are fixed and consistent with the trajectory.  
- No other rules are supported by the provided data.  

**Untested Possibilities:**
- Rules for **EQUAL** comparisons (e.g., V1 EQUAL, V2 EQUAL, V3 EQUAL) remain unverified.  
- The delta for V1 HIGH/LOW could vary if the comparison is based on different tank pairs (e.g., B > A instead of A > B).  

**Conclusion:**
The trajectory confirms the delta vectors for specific valves and comparison cases. However, **EQUAL** comparisons and other untested scenarios require further evidence.  
```
</trajectory_skill>

<trajectory_skill id="H16">


Based on the trajectory H16, the rules for the valves are as follows:

- **V1 (A and B)**:  
  - **HIGH** (A > B): Delta `[0, +1, 0, 0]` (observed in step 2: `[4,2,3,10] → [4,3,3,10]`).  

- **V2 (B and C)**:  
  - **EQUAL** (B = C): Delta `[-1, -1, 0, 0]` (observed in step 1: `[5,3,3,10] → [4,2,3,10]`).  
  - **LOW** (B < C): Delta `[-1, 0, 0, 0]` (observed in step 3: `[4,2,3,10] → [3,2,3,10]`).  

- **V3 (C and D)**:  
  - **LOW** (C < D): Delta `[0, 0, -1, +1]` (observed in step 4: `[3,2,3,10] → [2,2,2,11]`).  

**Unresolved Cases**:  
- **V1**: No data for **EQUAL** (A = B) or **LOW** (A < B).  
- **V2**: No data for **HIGH** (B > C).  
- **V3**: No data for **EQUAL** (C = D) or **HIGH** (C > D).  

The trajectory confirms these rules for the observed cases but leaves other scenarios untested.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
### Skill Output

**Supported Rules:**
- **V1 (LOW):** Delta [0, -1, 0, +1] (observed in step 1 of H17: A=4 < B=6 → LOW)
- **V1 (EQUAL):** Delta [0, 0, 0, 0] (observed in step 4 of H17: A=3 = B=3 → EQUAL)
- **V3 (HIGH):** Delta [-1, 0, 0, -1] (observed in steps 2 and 5 of H17: C=8 > D=5 → HIGH)
- **V2 (HIGH):** Delta [0, -1, 0, 0] (observed in step 3 of H17: B=5 < C=8 → HIGH)

**Unresolved Cases:**
- **V1 (HIGH):** No evidence (A > B not tested in H17)
- **V3 (LOW):** No evidence (C < D not tested in H17)
- **V2 (LOW):** No evidence (B < C not tested in H17)

**Trajectory:** H17  
**Observations:**  
- Steps 1, 2, 3, 4, 5 confirm rules for V1 (LOW, EQUAL), V3 (HIGH), and V2 (HIGH).  
- No data for HIGH cases of V1, LOW cases of V3, or LOW cases of V2.  
- All deltas applied simultaneously, with max(0, before[i] + delta[i]) for tank levels.  
- Unresolved cases require further testing to infer rules.
```
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
Based on trajectory H18, the following rules are supported:  
- **V1**:  
  - **EQUAL** (A=B): [1, -1, 0, 0]  
  - **HIGH** (A>B): [0, +1, 0, 0]  
  - **LOW** (A<B): [0, -1, 0, 0]  
- **V2** (B>C): [-1, -1, 0, 0]  
- **V3** (C<D): [0, 0, 0, +2]  

These rules apply to the observed comparison cases in the trajectory. Unresolved cases include other comparison scenarios for V2 (e.g., B=C, B<D) and V3 (e.g., C=D, C>D), as well as other V1 cases not tested. The trajectory confirms consistency for the tested rules but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill Output:**

Based on the trajectory H19, the following rules are supported:

1. **V1 (A and B):**  
   - **Comparison Case: LOW (A < B)**  
     - Delta vector: `[0, -1, 0, +1]`  
     - Example: When A=6, B=7 (LOW), A remains 6, B decreases to 6, D increases by 1.

2. **V2 (B and C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta vector: `[0, +1, -1, 0]`  
     - Example: When B=7, C=2 (HIGH), B increases to 7, C decreases to 1.

3. **V3 (C and D):**  
   - **Comparison Case: LOW (C < D)**  
     - Delta vector: `[0, 0, -1, +1]`  
     - Example: When C=3, D=7 (LOW), C decreases to 2, D increases to 8.

**Unresolved Cases:**  
- **V1's delta for LOW** includes an unexpected +1 for D, which is not assigned to V1. This suggests a potential inconsistency in the rules, though the trajectory data supports this delta vector for the given steps.  
- **V2's delta for HIGH** varies between `[0, +1, -1, 0]` and `[0, 0, 0, 0]` in different steps, indicating a possible error in the trajectory or an untested rule.  

**Evidence from Trajectory H19:**  
- Steps 1, 2, 3, 4, 6, and 7 confirm the delta vectors for V1, V2, and V3.  
- The inconsistency in V2's delta for HIGH (step 5) highlights an untested possibility, as the evidence does not fully support a fixed rule for all cases.  

**Conclusion:**  
The rules derived from the trajectory are consistent for V3 and V2 in most cases, but V1's delta includes an unexplained change for D, and V2's delta for HIGH is inconsistent. These unresolved cases require further data to confirm or refine the rules.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill Output:**  
The trajectory demonstrates the following rules for valve actions when the comparison case is **HIGH** (left tank > right tank):  

1. **V1 (A/B):**  
   - **Comparison_case:** HIGH (B > A).  
   - **Delta:** [0, -1, 0, 0].  
   - **Applicability:** Activated when B > A (e.g., [7,10,4,6] → [7,9,4,6]).  

2. **V2 (B/C):**  
   - **Comparison_case:** HIGH (B > C).  
   - **Delta:** [0, +1, -1, 0].  
   - **Applicability:** Activated when B > C (e.g., [9,8,6,5] → [8,9,5,5]).  

3. **V3 (C/D):**  
   - **Comparison_case:** HIGH (D > C).  
   - **Delta:** [0, 0, -1, +1].  
   - **Applicability:** Activated when D > C (e.g., [7,8,4,7] → [6,8,3,8]).  

**Unresolved Cases:**  
- Rules for **EQUAL** or **LOW** comparison cases are not tested in this trajectory.  
- No evidence exists for how valves behave when the left tank is equal to or less than the right tank.  

**Evidence Cited:**  
- Trajectory ID: `H20`.  
- All steps use **HIGH** comparison cases, confirming the above rules.  
- No contradictions in the observed deltas for the tested cases.  

**Notes:**  
- The rules apply only to the **HIGH** comparison case as observed.  
- Other cases (EQUAL/LOW) require additional data to infer.
</trajectory_skill>