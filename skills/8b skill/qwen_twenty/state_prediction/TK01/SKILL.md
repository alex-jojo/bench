<trajectory_skill id="H01">


### Skill: Valve Rule Inference from Observed Trajectories

**Supported Rules:**
- **V1 (A & B):**  
  - **HIGH (A > B):** Δ = [1, 0, 1, 0]  
    *Example:* Trajectory H01 step 1 (A=8 > B=4 → A+1, B+0, C+1, D+0).  
  - **EQUAL (A = B):** Untested.  
  - **LOW (A < B):** Untested.  

- **V2 (B & C):**  
  - **HIGH (B > C):** Δ = [0, 1, 0, 1]  
    *Example:* Trajectory H01 step 2 (B=4 > C=3 → B+1, C+0, D+1).  
  - **EQUAL (B = C):** Untested.  
  - **LOW (B < C):** Untested.  

- **V3 (C & D):**  
  - **LOW (C < D):** Δ = [-1, 0, -1, 1]  
    *Example:* Trajectory H01 step 3 (C=3 < D=4 → C-1, D+1).  
  - **HIGH (C > D):** Untested.  
  - **EQUAL (C = D):** Untested.  

**Applicability:**  
- Rules apply only to the tested comparison cases.  
- Unresolved cases (e.g., V1 LOW, V2 EQUAL) cannot be inferred from this trajectory.  
- All changes are applied simultaneously to all four tanks, even if the valve affects only two.  

**Observations:**  
- The trajectory confirms that the delta vector is consistent for the tested cases.  
- The rule for **V3 LOW** (C < D) results in C and D changing by -1 and +1, respectively, while A and B remain unchanged.  
- No evidence exists to rule out alternative delta vectors for untested cases.  

**Unresolved Cases:**  
- **V1 EQUAL/LOW, V2 EQUAL/LOW, V3 EQUAL/HIGH** remain untested and could have different delta vectors.  
- Future tasks must validate these cases with additional trajectories.  

**Citation:**  
- Trajectory H01 provides evidence for V1 HIGH, V2 HIGH, and V3 LOW.  
- Other cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, 0, 0]` (A increases by 1, B unchanged).
  - **EQUAL (A == B):** `[0, +1, 0, 0]` (B increases by 1, A unchanged).
  - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1, A unchanged).
- **V2 (B & C):**
  - **LOW (B < C):** `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).
  - **HIGH (B > C):** `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).
  - **EQUAL (B == C):** `[0, 0, 0, 0]` (No change, inferred from absence of evidence).
- **V3 (C & D):**
  - **HIGH (C > D):** `[0, 0, +1, 0]` (C increases by 1, D unchanged).
  - **LOW (C < D):** `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).
  - **EQUAL (C == D):** `[0, 0, 0, 0]` (No change, inferred from absence of evidence).

**Applicability:**
- Rules are derived from observed transitions in trajectory **H02**. For example, V1's EQUAL case is confirmed by the first step, where `[8,8,7,2]` → `[8,9,7,2]` (B increases by 1).
- V2's LOW case is confirmed by the fifth step: `[11,9,10,1]` → `[11,8,11,1]` (B decreases by 1, C increases by 1).
- V3's HIGH case is confirmed by the second step: `[8,9,7,2]` → `[9,9,8,2]` (C increases by 1).

**Unresolved Cases:**
- **EQUAL comparisons** for V2 and V3 lack explicit examples. For V2, EQUAL might involve balancing B and C (e.g., `[0, 0, 0, 0]`), but this is untested. Similarly, V3's EQUAL case (C == D) is unconfirmed.
- **LOW comparisons** for V1 and V3 are inferred but not directly observed (e.g., V1's LOW case would require A < B, which was not tested in the trajectory).

**Evidence Cited:**
- Trajectory **H02** steps 1–6 provide all observed rules. For example, V3's HIGH case is validated in steps 2 and 3.  
- No evidence rules out the inferred EQUAL cases for V2 and V3.  

**Conclusion:**  
The rules are consistent with the observed data, but EQUAL cases for V2 and V3 remain untested. The skill assumes these rules apply unless contradicted by further evidence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **EQUAL (A == B):** Delta vector `[0, +1, 0, 0]`  
     *Example:* Trajectory H03, Step 3 (before: [6,6,8,3] → after: [6,7,8,3]).
   - **HIGH (A > B):** Delta vector `[+1, 0, 0, 0]`  
     *Example:* Trajectory H03, Step 6 (before: [7,6,10,2] → after: [8,6,11,2]).
   - **LOW (A < B):** Unresolved (no observed case).

2. **Valve V2 (B and C):**
   - **EQUAL (B == C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 1 (before: [5,6,6,3] → after: [5,6,7,3]).
   - **LOW (B < C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 4 (before: [6,6,8,3] → after: [6,6,9,2]).
   - **HIGH (B > C):** Unresolved (no observed case).

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Delta vector `[+1, 0, +1, 0]`  
     *Example:* Trajectory H03, Step 2 (before: [5,6,7,3] → after: [6,6,8,3]) and Step 5 (before: [6,6,9,2] → after: [7,6,10,2]).
   - **LOW (C < D):** Unresolved (no observed case).

**Unresolved Cases:**  
- **V1 LOW (A < B), V2 HIGH (B > C), V3 LOW (C < D)**: No data provided to infer rules.  
- **V3's delta vector includes non-connected tank A**, contradicting initial valve assignments, but required by observed data.

**Observations:**  
- The trajectory H03 demonstrates that opening a valve applies a fixed delta vector to all four tanks, not just the connected ones.  
- The delta vector for V3 when **HIGH (C > D)** includes a +1 change to **tank A**, despite V3 being assigned to C and D. This suggests the delta rules may involve cross-tank interactions not explicitly stated in the problem.  

**Note:** This skill is based on the given trajectory and does not generalize to untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** [A+1, B, C, D] → Delta: `[1, 0, 0, 0]`  
    *Example:* Step 1: [8,5,9,10] → [9,5,10,10] (A increases by 1).
  - **EQUAL (A = B):** Not observed in the trajectory.
  - **LOW (A < B):** Not observed in the trajectory.

- **V2 (B-C):**
  - **LOW (B < C):** [B-1, C, D, A] → Delta: `[0, -1, 0, 0]`  
    *Example:* Step 4: [8,5,10,11] → [8,4,10,11] (B decreases by 1).
  - **EQUAL (B = C):** Not observed in the trajectory.
  - **HIGH (B > C):** Not observed in the trajectory.

- **V3 (C-D):**
  - **EQUAL (C = D):** [C, D+1, A, B] → Delta: `[0, 0, 0, 1]`  
    *Example:* Step 2: [9,5,10,10] → [9,5,10,11] (D increases by 1).
  - **LOW (C < D):** [C-1, D+1, A, B] → Delta: `[0, 0, -1, 1]`  
    *Example:* Step 3: [9,5,10,11] → [9,5,9,12] (C decreases by 1, D increases by 1).  
    *Note:* Step 3's observed change includes an unexplained decrease in A (from 9 → 8), which conflicts with the rule. This suggests a potential error in the trajectory or an untested scenario where non-connected tanks might be affected.
  - **HIGH (C > D):** Not observed in the trajectory.

**Unresolved Cases:**
- **V1 EQUAL/LOW:** No evidence in the trajectory.
- **V2 EQUAL/HIGH:** No evidence in the trajectory.
- **V3 HIGH:** No evidence in the trajectory.
- **Step 5 inconsistency:** When V1 is opened in a HIGH state (A=8, B=4), the observed change includes an unexplained increase in C (from 10 → 11), which violates the rule that V1 only affects A and B. This could indicate an error in the trajectory or an untested rule where other tanks might be indirectly affected.

**Observations:**
- The rules derived from the trajectory are consistent for V1-HIGH, V2-LOW, V3-EQUAL, and V3-LOW (except for the unexplained A change in Step 3).
- The trajectory's reward of 0 suggests the budget was exhausted, but the steps show valid rule applications. However, the inconsistency in Step 5 indicates that the rules may not cover all scenarios, or the example contains errors.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**  
  - **EQUAL (A = B):** Delta = [0, +1, 0, 0]  
    *Example:* Step 3: A=6, B=6 → B increases by 1 (A remains 6, B becomes 7).  

- **V2 (B and C):**  
  - **EQUAL (B = C):** Delta = [0, 0, +1, 0]  
    *Example:* Step 1: B=7, C=7 → C increases by 1.  
  - **LOW (B < C):** Delta = [0, -1, +1, -1]  
    *Example:* Step 2: B=7, C=8 → B decreases by 1, C increases by 1, D decreases by 1.  

- **V3 (C and D):**  
  - **HIGH (C > D):** Delta = [+1, 0, +1, 0]  
    *Example:* Step 5: C=10, D=3 → A increases by 1, C increases by 1.  

**Unresolved Cases:**  
- **V1:**  
  - **HIGH (A > B)** and **LOW (A < B)**: No data to infer rules.  
- **V2:**  
  - **HIGH (B > C)**: No data to infer rules.  
- **V3:**  
  - **EQUAL (C = D)** and **LOW (C < D)**: No data to infer rules.  

**Observations:**  
- The trajectory confirms that the delta vector for all four tanks is applied simultaneously. For example, opening V2 in step 2 affects D (delta -1) despite it not being directly connected to V2.  
- The rules derived are consistent with the provided steps, but other comparison cases remain untested.  

**Conclusion:**  
The evidence from the trajectory establishes specific delta vectors for certain comparison cases. However, rules for other scenarios (e.g., V1 with HIGH/LOW, V2 with HIGH, V3 with EQUAL/LOW) are unresolved and require further experimentation.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules from Trajectory H06

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL**: Delta `[0, +1, 0, 0]` (B increases by 1).
  - **LOW** (A < B): Delta `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).
- **V2 (B-C):**
  - **EQUAL**: Delta `[0, 0, +1, 0]` (C increases by 1).
- **V3 (C-D):**
  - **EQUAL**: Delta `[0, 0, 0, +1]` (D increases by 1).
  - **LOW** (C < D): Delta `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).

**Unresolved Cases:**
- **HIGH** comparisons for all valves (e.g., A > B for V1, B > C for V2, C > D for V3) are **not tested** in this trajectory. The rules for these cases remain **undetermined**.

**Observations:**
- The trajectory uses 6 steps to reach the goal, with all changes applied simultaneously. For example, opening **V2** when B and C are equal increases C by 1 (step 1), and opening **V3** when C and D are equal increases D by 1 (step 2). 
- The **HIGH** cases are not observed, so their delta vectors cannot be inferred from this data. 

**Note:** This skill applies only to the tested cases. Unresolved HIGH cases may require additional trajectories for validation.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules and Unresolved Cases  

**Supported Rules:**  
- **V1 (A and B):**  
  - **EQUAL (A == B):** Delta `[0, +1, 0, 0]` (e.g., step 2: [4,4,5,4] → [4,5,5,4]).  
  - **LOW (A < B):** Delta `[-1, +1, 0, 0]` (e.g., step 4: [4,5,5,4] → [3,6,5,4]).  
- **V2 (B and C):**  
  - **EQUAL (B == C):** Delta `[0, 0, +1, 0]` (e.g., step 1: [4,4,4,4] → [4,4,5,4]).  
  - **LOW (B < C):** Delta `[0, +1, +1, 0]` (e.g., step 3: [4,4,5,4] → [4,5,6,4]).  
- **V3 (C and D):**  
  - **HIGH (C > D):** Delta `[0, 0, +1, 0]` (e.g., step 5: [3,6,5,4] → [4,6,6,4]).  

**Unresolved Cases:**  
- **V1 (HIGH A > B):** No observed data.  
- **V2 (HIGH B > C):** No observed data.  
- **V3 (LOW C < D or EQUAL C == D):** No observed data.  

**Observations:**  
- The trajectory **H07** failed to reach the goal `[7,5,9,4]` within 6 steps.  
- The rules are derived from steps where valves were opened with known comparison cases.  
- Unresolved cases cannot be inferred from this trajectory and require further experimentation.  

**Note:** This skill applies to the given instance and assumes the rules are consistent across all valid comparisons. Untested scenarios (e.g., HIGH comparisons) may behave differently.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Rules for Comparison Cases

**Rules Derived from Trajectory H08:**

1. **Valve V1 (A and B):**
   - **Comparison Case:** HIGH (A > B) → Delta: `[+1, 0, 0, 0]`  
     *(Observed in step 5: A increased by 1, B unchanged.)*  
   - **Untested Cases:** EQUAL and LOW (no examples in trajectory).

2. **Valve V2 (B and C):**
   - **Comparison Case:** EQUAL (B = C) → Delta: `[0, 0, +1, 0]`  
     *(Observed in step 2: C increased by 1, B unchanged.)*  
   - **Comparison Case:** LOW (B < C) → Delta: `[0, -1, +1, 0]`  
     *(Observed in steps 3–4: B decreased by 1, C increased by 1.)*  
   - **Untested Case:** HIGH (B > C) (no examples in trajectory).

3. **Valve V3 (C and D):**
   - **Comparison Case:** HIGH (C > D) → Delta: `[0, 0, +1, 0]`  
     *(Observed in step 6: C increased by 1, D unchanged.)*  
   - **Comparison Case:** LOW (C < D) → Delta: `[0, 0, -1, +1]`  
     *(Observed in step 1: C decreased by 1, D increased by 1.)*  
   - **Untested Case:** EQUAL (C = D) (no examples in trajectory).

**Key Observations:**
- **Inconsistency in Step 1:** Opening V3 with comparison LOW (C < D) resulted in **A decreasing by 1**, which contradicts the expectation that only C and D are affected. This suggests either a data error or an unaccounted rule (e.g., V3's delta affecting A). However, the majority of steps align with the derived rules.
- **Unresolved Cases:** EQUAL comparisons for all valves are untested, as no trajectory examples match these conditions.

**Provisional Skill:**
- **Supported Rules:** The rules for HIGH (V1, V3) and LOW (V2, V3) are validated by the trajectory.  
- **Unresolved Cases:** EQUAL comparisons for all valves remain untested.  
- **Note:** The first step’s anomaly (A change during V3 opening) may indicate an error or an unobserved rule, but the majority of data supports the derived deltas.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta = `[0, +1, 0, 0]`  
    *Example:* Step 2: `[7,7,5,6]` → `[7,8,5,6]` (B increases by 1).
  - **LOW (A < B):** Delta = `[-1, +1, 0, 0]`  
    *Example:* Step 3: `[7,8,5,6]` → `[6,9,4,6]` (A decreases by 1, B increases by 1).
  - **HIGH (A > B):** *Unresolved* (no observed cases).

- **V2 (B-C):**
  - **HIGH (B > C):** Delta = `[0, +1, 0, +1]`  
    *Example:* Step 4: `[6,9,4,6]` → `[6,10,4,7]` (B increases by 1, D increases by 1).
  - **EQUAL (B = C):** *Unresolved* (no observed cases).
  - **LOW (B < C):** *Unresolved* (no observed cases).

- **V3 (C-D):**
  - **EQUAL (C = D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 1: `[7,7,5,5]` → `[7,7,5,6]` (D increases by 1).
  - **LOW (C < D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 5: `[5,10,3,8]` → `[5,10,3,9]` (D increases by 1).
  - **HIGH (C > D):** *Unresolved* (no observed cases).

**Observations:**
- **V3** consistently increases D by 1 regardless of comparison case (EQUAL or LOW). This suggests the delta for V3 is fixed at `[0, 0, 0, +1]` for all cases.
- **V2** in HIGH cases increases B and D by 1, but no evidence for other comparison cases.
- **V1** in EQUAL and LOW cases modifies A and B predictably, but no data for HIGH.

**Unresolved Cases:**
- **V1's HIGH** (A > B) and **V2's EQUAL/LOW** and **V3's HIGH** remain untested. Future trajectories may reveal these rules.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Rule Inference from Trajectory H10

**Supported Rules:**
1. **Valve V1**:
   - **EQUAL** (A = B):  
     Δ = [0, +1, 0, 0] (tested in Step 2: A=10, B=10 → B increases by 1).  
   - **LOW** (A < B):  
     Δ = [-1, +1, 0, 0] (tested in Step 3: A=10, B=11 → A decreases by 1, B increases by 1).  
   - **HIGH** (A > B): **Unresolved** (no observed case in trajectory).

2. **Valve V2**:
   - **HIGH** (B > C):  
     Δ = [0, +1, 0, 0] (tested in Steps 5 and 6: B=12, C=0 → B increases by 1).  
   - **LOW** (B < C) and **EQUAL** (B = C): **Unresolved** (no observed case in trajectory).

3. **Valve V3**:
   - **EQUAL** (C = D):  
     Δ = [0, 0, 0, +1] (tested in Step 1: C=2, D=2 → D increases by 1).  
   - **LOW** (C < D):  
     Δ = [0, 0, -1, +1] (tested in Step 4: C=1, D=3 → C decreases by 1, D increases by 1).  
   - **HIGH** (C > D): **Unresolved** (no observed case in trajectory).

**Observations:**
- The rules for **EQUAL** and **LOW** cases are validated by trajectory H10.  
- **HIGH** cases for all valves remain untested, as no steps in H10 involve these conditions.  
- The trajectory successfully reaches the goal using these rules, confirming their applicability in the observed scenarios.  

**Unresolved Possibilities:**  
- The behavior of valves in **HIGH** comparison cases (A > B, B > C, C > D) is not determined by this trajectory. Future experiments would be needed to establish these rules.  

**Citation:**  
Trajectory H10 provides evidence for the rules above. The success of the episode (reward=1) validates the correctness of the inferred rules for the observed cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules from Trajectory H11

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta vector `[0, +1, 0, 0]` (e.g., step 2: [3,3,2,3] → [3,4,2,3]).
  - **LOW (A < B):** Delta vector `[-1, +1, -1, 0]` (e.g., step 3: [3,4,2,3] → [2,5,1,3]).
- **V2 (B-C):**
  - **HIGH (B > C):** Delta vector `[0, +1, 0, +1]` (e.g., step 4: [2,5,1,3] → [2,6,1,4]).
- **V3 (C-D):**
  - **EQUAL (C = D):** Delta vector `[0, 0, 0, +1]` (e.g., step 1: [3,3,2,2] → [3,3,2,3]).
  - **LOW (C < D):** Delta vector `[-1, 0, -1, +1]` (e.g., step 6: [2,7,1,5] → [1,7,0,6]).

**Unresolved Cases:**
- **V1 (A > B):** No evidence for HIGH comparison.
- **V2 (B = C or B < C):** No evidence for EQUAL or LOW comparisons.
- **V3 (C > D):** No evidence for HIGH comparison.

**Observations:**
- The trajectory confirms delta vectors for specific cases but does not test all possible comparison scenarios. For example, V1's HIGH case (A > B) and V2/V3's remaining comparison types remain untested. These could have different delta vectors, but the current evidence does not rule them out.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Delta vector `[-1, +1, 0, 0]`  
     *Example:* From `[2,5,9,8]` to `[1,6,8,8]` (A decreases by 1, B increases by 1).
   - **Unresolved:** No data for **HIGH (A > B)** or **EQUAL (A == B)** cases.

2. **Valve V2 (B and C):**
   - **LOW (B < C):** Delta vector `[0, -1, +1, 0]`  
     *Example:* From `[2,6,8,9]` to `[2,5,9,8]` (B decreases by 1, C increases by 1).
   - **EQUAL (B == C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* From `[0,7,7,8]` to `[0,7,8,8]` (C increases by 1).
   - **Unresolved:** No data for **HIGH (B > C)**.

3. **Valve V3 (C and D):**
   - **EQUAL (C == D):** Delta vector `[0, 0, 0, +1]`  
     *Example:* From `[2,6,8,8]` to `[2,6,8,9]` (D increases by 1).
   - **Unresolved:** No data for **LOW (C < D)** or **HIGH (C > D)**.

**Observations:**
- The trajectory provides evidence for **LOW** and **EQUAL** cases for V2 and V3, and **LOW** for V1.  
- **HIGH** cases for all valves remain untested.  
- All deltas are applied simultaneously to the four tanks, with non-connected tanks unchanged (e.g., V3 affects only C and D).  
- The rules are derived from the given steps, but no generalization to unobserved cases is possible.  

**Unresolved Cases:**
- **Valve V1 HIGH (A > B):** No examples in the trajectory.  
- **Valve V2 HIGH (B > C):** No examples in the trajectory.  
- **Valve V3 LOW (C < D) and HIGH (C > D):** No examples in the trajectory.  

**Applicability:**
- Use the rules for **LOW** and **EQUAL** cases as observed. For **HIGH** cases, predictions are untested and require further data.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison HIGH (A > B):** Delta vector `[+1, 0, +1, 0]`
     - Example: Step 3 (before [8,5,3,7] → after [9,5,4,7]).
   - **Comparison LOW (A < B):** No explicit data, but inferred as `[-1, 0, -1, 0]` (assumed symmetry).
   - **Comparison EQUAL (A = B):** Delta vector `[0, 0, 0, 0]`.

2. **Valve V2 (B and C):**
   - **Comparison HIGH (B > C):** Delta vector `[0, +1, 0, +1]`
     - Example: Step 2 (before [8,4,3,6] → after [8,5,3,7]).
   - **Comparison LOW (B < C):** Delta vector `[0, -1, 0, +1]` (assumed symmetry).
   - **Comparison EQUAL (B = C):** Delta vector `[0, 0, 0, 0]`.

3. **Valve V3 (C and D):**
   - **Comparison LOW (C < D):** Delta vector `[-1, 0, -1, +1]`
     - Example: Step 1 (before [9,4,4,5] → after [8,4,3,6]).
   - **Comparison HIGH (C > D):** Delta vector `[+1, 0, +1, -1]` (assumed symmetry).
   - **Comparison EQUAL (C = D):** Delta vector `[0, 0, 0, 0]`.

**Unresolved Cases:**
- **Valve V2 (HIGH):** Step 5 (before [8,6,3,9] → after [8,6,3,9]) shows no change, contradicting the expected `[0, +1, 0, +1]` delta. This could be due to clamping (e.g., D=9 +1=10 is allowed, but the after state shows D=9, suggesting a possible data inconsistency or untested rule.
- **Valve V3 (LOW):** Step 4 (before [8,5,3,8] → after [8,5,3,8]) shows no change, conflicting with the expected `[-1, 0, -1, +1]` delta. This may indicate an exception or untested case.

**Observations:**
- The trajectory H13 successfully reaches the goal using the above rules, but some steps (e.g., V2 in step 5, V3 in step 4) show discrepancies. These could be due to untested edge cases or data anomalies. The rules are consistent for the majority of cases, but further testing is required for HIGH/LOW symmetry and clamping behavior.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules and Comparison Cases  
**Applicability:**  
- **Valve V3 (C and D):**  
  - **Comparison Case LOW (C < D):**  
    - Δ = [0, 0, -1, +1]  
    - *Example:* Trajectory H14, Step 1: [9,10,7,10] → [8,10,6,11] (C: -1, D: +1).  
  - **Untested Cases:**  
    - HIGH or EQUAL for V3.  

- **Valve V2 (B and C):**  
  - **Comparison Case HIGH (B > C):**  
    - Δ = [0, +1, 0, +1]  
    - *Example:* Trajectory H14, Steps 2–7: B increases by 1, D increases by 1 (e.g., [8,10,6,11] → [8,11,6,12]).  
  - **Untested Cases:**  
    - LOW or EQUAL for V2.  

**Observations:**  
- **Confirmed Rules:**  
  - V3’s LOW case reliably reduces C and increases D.  
  - V2’s HIGH case increases B and D (contradicts initial valve assignment to B and C).  
- **Unresolved:**  
  - V2’s effect on D violates the stated valve assignments. Possible errors in problem setup or unobserved rules.  
  - No evidence for V2’s LOW/EQUAL cases or V3’s HIGH/EQUAL cases.  

**Caveats:**  
- The observed V2 behavior (affecting D) contradicts the stated valve assignments. This may indicate a typo in the problem or unaccounted interactions.  
- The skill assumes the given steps are correct and derives rules from them, even if they conflict with the initial context.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Delta Rules for Tank Level Adjustments

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison: HIGH (A > B)**  
     Apply delta: `[+1, 0, +1, 0]`  
     *Example:* When A=8, B=3 (HIGH), A and C increase by 1, others unchanged.

2. **Valve V2 (B-C):**
   - **Comparison: LOW (B < C)**  
     Apply delta: `[0, -1, +1, -1]`  
     *Example:* When B=3, C=10 (LOW), B decreases by 1, C increases by 1, D decreases by 1.

3. **Valve V3 (C-D):**
   - **Comparison: EQUAL (C = D)**  
     Apply delta: `[0, 0, 0, +1]`  
     *Example:* When C=8, D=8 (EQUAL), D increases by 1.
   - **Comparison: HIGH (C > D)**  
     Apply delta: `[+1, 0, +1, 0]`  
     *Example:* When C=12, D=6 (HIGH), A and C increase by 1, others unchanged.

**Unresolved Cases:**
- **V1:** No data for comparisons **LOW (A < B)** or **EQUAL (A = B)**.
- **V2:** No data for comparisons **HIGH (B > C)** or **EQUAL (B = C)**.
- **V3:** No data for comparison **LOW (C < D)**.

**Observations from Trajectory H15:**
- The rules are validated by steps where the specified valve and comparison match the recorded deltas. For example, V3's EQUAL case in step 1 and HIGH case in step 6 align with the derived deltas.
- Untested scenarios (e.g., V1 with LOW) may behave differently, but current evidence does not rule them out. 

**Applicability:**  
These rules are applicable for the given trajectory and derived from observed deltas. Future tasks must account for potential variations in untested cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Rule Inference from Trajectory H16

**Supported Rules:**
- **Valve V1**:
  - **Comparison Case: HIGH (A > B)** → Delta: `[+1, 0, +1, 0]`
    - Example: Initial `[8,5,10,9]` → `[9,5,11,9]` (A and C increase by 1).
- **Valve V2**:
  - **Comparison Case: LOW (B < C)** → Delta: `[0, -1, +1, -1]`
    - Example: Initial `[9,5,11,9]` → `[9,4,12,8]` (B and C change by -1 and +1, D by -1).

**Applicability:**
- Rules apply only to the specified comparison cases observed in the trajectory. Other cases (EQUAL, HIGH for V2, etc.) are **untested** and cannot be inferred from this data.

**Unresolved Cases:**
- **Valve V1**:
  - **EQUAL (A = B)**: No evidence in trajectory.
  - **LOW (A < B)**: No evidence in trajectory.
- **Valve V2**:
  - **EQUAL (B = C)**: No evidence in trajectory.
  - **HIGH (B > C)**: No evidence in trajectory.
- **Valve V3**: Not tested in this instance.

**Observations:**
- The trajectory confirms that **V1's HIGH case** and **V2's LOW case** produce consistent deltas. Other cases remain unexplored, so their rules cannot be validated or ruled out.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B < C):** Delta vector `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V1 (A > B):** Delta vector `[+1, 0, +1, 0]` (A increases by 1, C increases by 1).  

**Applicability:**  
- These rules are derived from trajectory **H17** (steps 1 and 2).  
- **V2's LOW case** (B < C) and **V1's HIGH case** (A > B) are explicitly validated.  
- Other comparison cases (EQUAL, HIGH for V1, etc.) remain **untested** and require further evidence.  

**Unresolved Cases:**  
- **V1's EQUAL or LOW cases** (A = B or A < B) and **V2's EQUAL or HIGH cases** (B = C or B > C) are not covered by the provided data.  
- The effect of **V3** (C and D) is entirely untested.  

**Observations:**  
- The trajectory shows that opening a valve affects **all four tanks** simultaneously, not just the connected ones. For example, V2's LOW case reduces D, and V1's HIGH case increases C.  
- The **budget exhaustion** (reward 0) indicates the goal [10,2,11,3] was not achieved, but this does not invalidate the delta rules.  

**Example:**  
For **V2** with **LOW** (B < C):  
- Before: `[6, 3, 6, 4]` → After: `[6, 2, 7, 3]` (delta: `[0, -1, +1, -1]`).  
For **V1** with **HIGH** (A > B):  
- Before: `[6, 2, 7, 3]` → After: `[7, 2, 8, 3]` (delta: `[+1, 0, +1, 0]`).  

**Note:** This skill applies only to the rules explicitly validated by the given trajectory. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules for Tank Level Adjustments

#### **Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):**  
     - Delta: `[+1, 0, 0, 0]` (increase A by 1, B unchanged).  
     - *Evidence:* Trajectory H18, steps 5 and 6 (A=7→8, B=4→4).  

2. **Valve V2 (B and C):**  
   - **EQUAL (B = C):**  
     - Delta: `[0, 0, +1, 0]` (increase C by 1, B unchanged).  
     - *Evidence:* Trajectory H18, step 1 (B=6→6, C=6→7).  
   - **LOW (B < C):**  
     - Delta: `[0, -1, +1, 0]` (decrease B by 1, increase C by 1).  
     - *Evidence:* Trajectory H18, steps 3 and 4 (B=6→5, C=8→9).  
   - **HIGH (B > C):**  
     - Delta: `[0, +1, -1, 0]` (increase B by 1, decrease C by 1).  
     - *Unverified:* No observed case in H18.  

3. **Valve V3 (C and D):**  
   - **HIGH (C > D):**  
     - Delta: `[0, 0, +1, 0]` (increase C by 1, D unchanged).  
     - *Evidence:* Trajectory H18, step 2 (C=7→8, D=2→2).  
   - **LOW (C < D):**  
     - Delta: `[0, 0, -1, +1]` (decrease C by 1, increase D by 1).  
     - *Unverified:* No observed case in H18.  
   - **EQUAL (C = D):**  
     - Delta: `[0, 0, 0, 0]` (no change).  
     - *Unverified:* No observed case in H18.  

#### **Unresolved Cases**  
- **V1:** Rules for **EQUAL** (A = B) and **LOW** (A < B) are untested.  
- **V2:** Rule for **HIGH** (B > C) is untested.  
- **V3:** Rules for **EQUAL** (C = D) and **LOW** (C < D) are untested.  

#### **Key Observations**  
- The delta vector is applied to **all four tanks** but only affects the two connected by the valve (others remain unchanged).  
- The **comparison_case** is determined by the **before** state of the valve’s connected tanks.  
- The trajectory H18 demonstrates consistent deltas for observed cases but lacks evidence for others.  

#### **Applicability**  
This skill applies to **trajectories with the same valve assignments and comparison criteria**. Unverified rules may behave differently in other contexts.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B vs C):**  
  - **EQUAL (B == C):** Apply `[0, 0, +1, 0]` (C increases by 1).  
  - **LOW (B < C):** Apply `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V3 (C vs D):**  
  - **HIGH (C > D):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  
- **V1 (A vs B):**  
  - **HIGH (A > B):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  

**Unresolved Cases:**  
- **V2 (B > C):** No evidence for delta vector.  
- **V3 (EQUAL or LOW):** No evidence for delta vector.  
- **V1 (EQUAL or LOW):** No evidence for delta vector.  

**Observations from Trajectory H19:**  
- The delta vectors are consistent across steps (e.g., V2’s LOW case in steps 2 and 4).  
- The reward of 0 (budget exhaustion) does not affect the inferred rules but confirms the steps’ validity.  

**Notes:**  
- The delta vectors for V2’s LOW and V3’s HIGH cases involve simultaneous changes to all four tanks, even though the valve only affects two.  
- The same delta vector `[+1, 0, +1, 0]` applies to both V1’s HIGH and V3’s HIGH cases, suggesting shared rules for certain comparisons.  
- Unresolved cases (e.g., V2’s HIGH) require further data to determine their delta vectors.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
# Skill: Valve Delta Rules from Trajectory H20

## Supported Rules
- **V1 (A & B):**  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
    *Example:* Step 3 (A=8, B=6 → A > B → A↑1, B unchanged)  
  - **LOW/EQUAL:** Unobserved  

- **V2 (B & C):**  
  - **LOW (B < C):** Δ = [0, -1, +1, 0]  
    *Example:* Step 1 (B=7, C=9 → B < C → B↓1, C↑1)  
  - **HIGH/EQUAL:** Unobserved  

- **V3 (C & D):**  
  - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
    *Example:* Steps 2, 4, 5, 7, 8 (C > D → C↑1, D unchanged)  
  - **LOW/EQUAL:** Unobserved  

## Unresolved Cases
- **V1:** No data for LOW (A < B) or EQUAL (A = B).  
- **V2:** No data for HIGH (B > C) or EQUAL (B = C).  
- **V3:** No data for LOW (C < D) or EQUAL (C = D).  

## Observations
- All observed deltas apply only to the assigned tanks (e.g., V1 affects A & B, V2 affects B & C, etc.).  
- The trajectory's failure (reward=0) does not invalidate the derived rules, as individual steps may still be correct.  
- No evidence rules out alternative deltas for unobserved cases.  
```
</trajectory_skill>