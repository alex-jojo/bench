<trajectory_skill id="H01">


### Skill: Valve Delta Rules from Trajectory H01

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** [-1, 0, -1, +1]  
    *Example:* Step 2 (initial [9,8,11,9] → [8,8,10,10]).
  - **EQUAL (A = B):** [+1, 0, 0, -1]  
    *Example:* Step 4 (initial [7,7,11,10] → [8,7,11,9]).
- **V2 (B-C):**
  - **LOW (B < C):** [-1, +1, 0, +1]  
    *Example:* Step 1 (initial [10,7,11,8] → [9,8,11,9]).
- **V3 (C-D):**
  - **EQUAL (C = D):** [-1, -1, +1, 0]  
    *Example:* Step 3 (initial [8,8,10,10] → [7,7,11,10]).
  - **HIGH (C > D):** [0, 0, +1, 0]  
    *Example:* Step 5 (initial [8,7,11,9] → [8,7,12,9]).

**Unresolved Cases:**
- **V1 (A < B):** No evidence.
- **V2 (B = C or B > C):** No evidence.
- **V3 (C < D):** No evidence.

**Applicability:**  
These rules apply to the comparison cases observed in the trajectory. Other cases remain untested and could vary based on hidden rules. For example, if V1 is opened with **LOW (A < B)**, the delta vector is unknown. Similarly, V2's **EQUAL (B = C)** or **HIGH (B > C)** cases and V3's **LOW (C < D)** case are not covered by the provided data. 

**Evidence:**  
Trajectory H01 confirms the rules for the specified cases, but does not rule out alternative deltas for unresolved scenarios. Thus, the skill is limited to the observed cases.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules**  
- **V1 (A vs B):**  
  - **LOW (A < B):** Delta = `[+1, 0, 0, 0]` (confirmed in step 5: A increased by 1).  
- **V2 (B vs C):**  
  - **LOW (B < C):** Delta = `[-1, +1, 0, +1]` (step 2: B increased, D increased).  
  - **EQUAL (B == C):** Delta = `[0, 0, +1, -1]` (step 1: C increased, D decreased).  
  - **HIGH (B > C):** Delta = `[-1, 0, 0, 0]` (step 4: A decreased).  
- **V3 (C vs D):**  
  - **LOW (C < D):** Delta = `[-1, 0, -1, 0]` (steps 3 and 6: A and C decreased).  

**Unresolved Cases**  
- **V1 EQUAL/HIGH (A == B or A > B):** No evidence from trajectory H02.  
- **V2 EQUAL/HIGH (B == C or B > C):** Only EQUAL is confirmed; HIGH is inferred but not tested.  
- **V3 EQUAL/HIGH (C == D or C > D):** Only LOW is confirmed; others are untested.  

**Observations**  
- Trajectory **H02** demonstrates consistent delta patterns for the tested cases.  
- All changes are applied simultaneously, and negative values are clamped to 0 (e.g., step 3: C decreased to 8).  
- The final state matches the goal `[2,9,7,10]`, validating the rules' applicability.  

**Note:** Untested scenarios (e.g., V1 HIGH) may behave differently but are not ruled out by this evidence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Delta Rules from Trajectory H03

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [1, 0, 0, 0]  
    *Example:* Step 3 (before [6,7,7,11] → after [7,7,7,11]).  
  - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [-1, +1, 0, +1]  
    *Examples:* Steps 1–2 (before [8,5,7,9] → [7,6,7,10]; [7,6,7,10] → [6,7,7,11]).  
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
    *Example:* Step 6 (before [5,7,5,11] → [4,7,5,11]).  
  - **Unresolved:** No data for EQUAL (B = C).

- **V3 (C-D):**  
  - **LOW (C < D):** Δ = [-1, 0, -1, 0]  
    *Examples:* Steps 4–5–7 (before [7,7,7,11] → [6,7,6,11]; [6,7,6,11] → [5,7,5,11]; [4,7,5,11] → [3,7,4,11]).  
  - **Unresolved:** No data for HIGH (C > D) or EQUAL (C = D).

**Unresolved Cases:**  
- All valves have untested rules for EQUAL comparisons.  
- No evidence confirms whether deltas for EQUAL cases follow patterns (e.g., zero changes or symmetric adjustments).  

**Key Observations:**  
- The trajectory shows consistent delta vectors for observed cases (e.g., V2’s LOW and HIGH).  
- The goal was achieved within the budget, validating the rules used in the steps.  
- No contradictions in the data, but other scenarios (EQUAL comparisons) remain untested.  

**Example Evidence:**  
- Step 3 (V1, LOW): A increased by 1, others unchanged.  
- Step 6 (V2, HIGH): A decreased by 1, B and C unchanged.  
- Step 7 (V3, LOW): A and C decreased by 1, others unchanged.  

This skill applies to the specific rules derived from H03 and does not generalize to untested cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules and Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison Case: LOW (A < B)** → Delta: `[+1, 0, 0, 0]`  
     *Example: Step 2 (before [1,7,8,7] → after [2,7,8,7])*  
   - **Comparison Case: HIGH (A > B)** → Delta: `[-1, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: EQUAL (A = B)** → Delta: `[0, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*

2. **Valve V2 (B-C):**
   - **Comparison Case: LOW (B < C)** → Delta: `[0, +1, 0, +1]`  
     *Example: Step 5 (before [0,7,9,8] → after [0,8,9,9])*  
     *Note: Step 3 (before [2,7,8,7] → after [1,8,8,8]) appears inconsistent, suggesting possible edge cases or untested scenarios.*  
   - **Comparison Case: HIGH (B > C)** → Delta: `[0, -1, 0, -1]`  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: EQUAL (B = C)** → Delta: `[0, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*

3. **Valve V3 (C-D):**
   - **Comparison Case: EQUAL (C = D)** → Delta: `[-1, -1, +1, 0]`  
     *Example: Step 1 (before [2,8,7,7] → after [1,7,8,7])*  
     *Step 4 (before [1,8,8,8] → after [0,7,9,8]) confirms consistency.*  
   - **Comparison Case: HIGH (C > D)** → Delta: `[-1, -1, 0, +1]`  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: LOW (C < D)** → Delta: `[-1, -1, 0, -1]`  
     *Unobserved in trajectory, but implied by symmetry.*

**Unresolved Cases:**
- **Valve V2 in LOW case (Step 3):** The delta `[ -1, +1, 0, +1 ]` conflicts with the rule `[0, +1, 0, +1]`. This inconsistency suggests either an untested scenario (e.g., A and D levels influence the delta) or a data anomaly.  
- **Valve V2 in HIGH case:** No observed examples to validate the implied rule.  
- **Valve V1 in HIGH/EQUAL cases:** No observed examples to validate rules.  

**Observations:**
- The trajectory confirms consistent delta vectors for V3 in EQUAL and V1 in LOW.  
- V2 in LOW shows partial consistency but requires further testing.  
- All deltas are applied to all four tanks, even if non-connected tanks are not logically affected.  

**Caveats:**  
- The skill assumes symmetry for unobserved cases (e.g., HIGH/LOW for other valves).  
- Step 3’s V2 delta may reflect an edge case or error, requiring validation.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V2 (B and C):**
   - **HIGH (B > C):** Delta = [-1, 0, 0, 0]  
     *Example:* Trajectory H05, Step 1: B=10 > C=7 → A decreases by 1, others unchanged.

2. **Valve V3 (C and D):**
   - **EQUAL (C = D):** Delta = [-1, -1, +1, 0]  
     *Example:* Trajectory H05, Step 2: C=7 = D=7 → A and B decrease by 1, C increases by 1.
   - **HIGH (C > D):** Delta = [0, 0, +1, 0]  
     *Example:* Trajectory H05, Steps 3–4: C=8 > D=7 → C increases by 1, others unchanged.

**Unresolved Cases:**
- **Valve V2 (LOW: B < C):** No observed data to determine delta.
- **Valve V3 (LOW: C < D):** No observed data to determine delta.
- **Valve V1:** No steps involving V1 in this trajectory.

**Observations:**
- The trajectory H05 demonstrates that opening V3 in EQUAL case reduces A and B (possibly due to indirect tank interactions), while HIGH cases increment C. V2's HIGH case uniquely affects A, suggesting tank-specific rules.  
- No evidence rules out other possibilities for unresolved cases, as they were not tested in this instance.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **V1 (A and B):**  
  - **LOW (A < B):** Delta = [1, 0, 0, 0]  
    *Example:* Trajectory step 3 (before [8,9,12,9] → after [9,9,12,9]).  
  - **Untested:** HIGH (A > B) or EQUAL (A = B).

- **V2 (B and C):**  
  - **LOW (B < C):** Delta = [-1, +1, 0, +1]  
    *Example:* Trajectory steps 1 and 4 (before [9,8,11,8] → [8,9,11,9]; before [9,9,12,9] → [8,10,12,10]).  
  - **Untested:** HIGH (B > C) or EQUAL (B = C).

- **V3 (C and D):**  
  - **HIGH (C > D):** Delta = [0, 0, +1, 0]  
    *Example:* Trajectory steps 2 and 5 (before [8,9,11,9] → [8,9,12,9]; before [8,10,12,10] → [8,10,13,10]).  
  - **Untested:** LOW (C < D) or EQUAL (C = D).

**Observations:**
- All deltas are applied to **all four tanks** (A, B, C, D) simultaneously, even though the valve only affects two tanks.  
- The comparison case determines the delta vector for the valve.  
- **Unresolved Cases:** The rules for HIGH or EQUAL comparisons for V1, V2, and V3 are not tested in this trajectory.  

**Caveats:**  
- This skill applies only to the comparison cases explicitly observed in the provided trajectory.  
- Other scenarios (e.g., V2 with HIGH or EQUAL) may behave differently, but the evidence does not rule them out.  

**Example Cited:**  
Trajectory ID "H06" demonstrates V2's LOW delta and V3's HIGH delta, confirming their rules.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules from Trajectory H07

**Supported Rules:**

1. **Valve V1**  
   - **Comparison: EQUAL (A = B)**  
     - Delta vector: `[+1, 0, 0, -1]`  
     - *Effect*: Increases tank A by 1, decreases tank D by 1.  
   - **Comparison: HIGH (A > B)**  
     - Delta vector: `[-1, 0, -1, +1]`  
     - *Effect*: Decreases tanks A and C by 1, increases tank D by 1.  

2. **Valve V2**  
   - **Comparison: HIGH (B > C)**  
     - Delta vector: `[-1, 0, 0, 0]`  
     - *Effect*: Decreases tank A by 1.  

3. **Valve V3**  
   - **Comparison: LOW (C < D)**  
     - Delta vector: `[-1, 0, -1, 0]`  
     - *Effect*: Decreases tanks A and C by 1.  

**Unresolved Cases:**  
- **V1 LOW (A < B)** and **V2 LOW (B < C)**: No evidence from trajectory H07.  
- **V3 EQUAL (C = D)**: No evidence.  
- **V3 HIGH (C > D)**: No evidence.  

**Observations:**  
- The rules are derived from the specific steps in trajectory H07.  
- The delta vectors for V1 and V3 include non-connected tank changes (e.g., D for V1, A for V3), which may reflect unexplained system behavior.  
- The rule for V2 (HIGH) only affects tank A, suggesting a possible dependency on tank A's state.  

**Note:** This skill applies only to the conditions tested in H07. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
1. **Valve V1 (A & B):**  
   - **LOW (A < B):** Delta = [ +1, 0, 0, 0 ]  
     *Example:* Step 4 (A=6, B=8 → A+1, B=8).  

2. **Valve V2 (B & C):**  
   - **LOW (B < C):** Delta = [ -1, +1, 0, +1 ]  
     *Example:* Step 1 (B=6, C=10 → B+1, C=10, A-1, D+1).  
   - **HIGH (B > C):** Untested (no data).  
   - **EQUAL (B = C):** Untested (no data).  

3. **Valve V3 (C & D):**  
   - **HIGH (C > D):** Delta = [ 0, 0, +1, 0 ]  
     *Example:* Step 2 (C=10, D=8 → C+1, D=8).  
   - **LOW (C < D):** Untested (no data).  
   - **EQUAL (C = D):** Untested (no data).  

**Observations:**  
- The trajectory H08 successfully reaches the goal by applying the known deltas for LOW and HIGH cases.  
- **Unresolved Cases:** Rules for EQUAL comparisons and HIGH/LOW cases for other valves (e.g., V2's HIGH, V3's LOW) remain untested.  
- **Critical Dependency:** The delta vector for each valve is applied to **all four tanks** simultaneously, regardless of the valve's direct connection.  

**Caveats:**  
- This skill is limited to the cases explicitly covered in the trajectory. Other scenarios may require additional data.  
- The delta for V2 in LOW case increases D by +1, which is counterintuitive but consistent with the observed results.  

**Trajectory ID Reference:** H08 (steps 1, 2, 4, 5, 6, 7).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Tank Level Changes

#### **Supported Rules**
1. **Valve V1**:
   - **EQUAL (A = B)**:  
     Delta vector: `[+1, 0, 0, -1]`  
     *Example*: Initial `[4,4,5,3]` → `[5,4,5,2]` (A↑1, D↓1).
   - **HIGH (A > B)**:  
     Delta vector: `[-1, 0, -1, +1]`  
     *Example*: Initial `[5,4,6,2]` → `[4,4,5,3]` (A↓1, C↓1, D↑1).
   - **LOW (A < B)**:  
     Delta vector: `[0, 0, 0, 0]`  
     *Example*: Initial `[3,6,6,5]` → `[3,6,6,5]` (no change).

2. **Valve V2**:
   - **LOW (B < C)**:  
     Delta vector: `[-2, +1, -1, +2]`  
     *Example*: Initial `[5,4,6,2]` → `[3,5,5,4]` (A↓2, B↑1, C↓1, D↑2).
   - **EQUAL (B = C)**:  
     Delta vector: `[0, 0, 0, 0]`  
     *Example*: Initial `[2,6,6,5]` → `[2,6,6,5]` (no change).

3. **Valve V3**:
   - **HIGH (C > D)**:  
     Delta vector: `[0, 0, +1, 0]`  
     *Example*: Initial `[5,4,5,2]` → `[5,4,6,2]` (C↑1).

#### **Unresolved Cases**
- **Valve V2 HIGH (B > C)**: No observed examples.  
- **Valve V3 EQUAL (C = D)** and **LOW (C < D)**: No observed examples.  
- **Valve V1 HIGH** and **LOW** cases may have inconsistent behavior (e.g., step 8 shows no change for V3 HIGH, conflicting with step 2).

#### **Observations**
- The rules are consistent for observed cases but cannot generalize to untested scenarios.  
- Step 8 (V3 HIGH) shows no change, contradicting step 2's delta vector, suggesting potential data inconsistencies or unaccounted constraints (e.g., clamping or hidden rules).  
- All changes are applied simultaneously to all four tanks, even if the valve affects only two.  

#### **Caveats**
- Unresolved cases (e.g., V2 HIGH) require further evidence.  
- The delta vector for V3 HIGH may vary under specific conditions (e.g., clamping to zero).  

This skill applies to the given trajectory but cannot guarantee correctness for all possible valve-comparison combinations.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
1. **V2 (B and C) when HIGH (B > C):**  
   - Delta vector: `[-1, 0, 0, 0]`  
   - *Example:* Trajectory `H10` step 1: B=6, C=4 → B > C → A decreases by 1, others unchanged.

2. **V3 (C and D) when LOW (C < D):**  
   - Delta vector: `[-1, 0, -1, 0]`  
   - *Example:* Trajectory `H10` step 2: C=4, D=9 → C < D → A and C decrease by 1, others unchanged.

3. **V1 (A and B) when EQUAL (A = B):**  
   - Delta vector: `[1, 0, 0, -1]`  
   - *Example:* Trajectory `H10` step 3: A=6, B=6 → A = B → A increases by 1, D decreases by 1.

**Unresolved Cases:**
- **V2 (B and C):**  
  - No data for comparison `EQUAL` or `LOW`.  
- **V3 (C and D):**  
  - No data for comparison `HIGH` or `EQUAL`.  
- **V1 (A and B):**  
  - No data for comparison `HIGH` or `LOW`.  

**Observations:**  
- The trajectory `H10` successfully reaches the goal via a sequence of valve openings, confirming the validity of the observed rules.  
- The delta vectors apply simultaneously to all four tanks, even for valves connected to only two.  
- Unresolved cases (e.g., V1 with HIGH/LOW) cannot be inferred from the given data.  

**Caveats:**  
- A single trajectory does not establish universal rules. Other scenarios may yield different deltas.  
- The delta for V1 in EQUAL case may not generalize to other instances.  

This skill is applicable only to the observed cases and must be extended cautiously to other scenarios.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V3:**
   - **EQUAL (C = D):** Delta = `[-1, -1, +1, 0]`  
     *Example:* Initial `[4,4,10,10]` → After `[3,3,11,10]` (C increases by 1, A/B decrease by 1).
   - **HIGH (C > D):** Delta = `[0, 0, +1, 0]`  
     *Example:* Initial `[3,3,11,10]` → After `[3,3,12,10]` (C increases by 1, D unchanged).

2. **Valve V1:**
   - **EQUAL (A = B):** Delta = `[+1, 0, 0, -1]`  
     *Example:* Initial `[3,3,12,10]` → After `[4,3,12,9]` (A increases by 1, D decreases by 1).

3. **Valve V2:**
   - **LOW (B < C):** Delta = `[0, +1, 0, +1]`  
     *Example:* Initial `[4,3,12,9]` → After `[3,4,12,10]` (B increases by 1, D increases by 1).

**Unresolved Cases:**
- **Valve V3 LOW (C < D):** No evidence provided to determine the delta vector.
- **Valve V1 HIGH (A > B) and LOW (A < B):** No observed examples.
- **Valve V2 EQUAL (B = C) and HIGH (B > C):** No observed examples.

**Observations:**
- The trajectory confirms that deltas are applied to all four tanks simultaneously, regardless of the valve's direct connection. This suggests the rules are predefined and not tied to the valve's physical connections.
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., V3's HIGH case) were correctly executed based on the rules.

**Note:** This skill is derived from the given trajectory and does not generalize to untested cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
1. **Valve V1:**
   - **HIGH (A > B):** Applies delta `[-1, 0, -1, +1]` to [A, B, C, D].  
     *Example:* Initial [5,3,6,7] → [4,3,5,8] (A↓1, B→, C↓1, D↑1).  
   - **LOW (A < B):** Applies delta `[+1, 0, 0, 0]`.  
     *Example:* Initial [2,3,4,7] → [3,3,4,7] (A↑1, B→, C→, D→).  

2. **Valve V2:**
   - **EQUAL (B = C):** Applies delta `[0, 0, +1, -1]`.  
     *Example:* Initial [2,3,3,8] → [2,3,4,7] (B→, C↑1, D↓1).  

3. **Valve V3:**
   - **LOW (C < D):** Applies delta `[-1, 0, -1, 0]`.  
     *Example:* Initial [4,3,5,8] → [3,3,4,8] (A↓1, B→, C↓1, D→).  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No evidence in the trajectory.  
- **V2 HIGH (B > C) or LOW (B < C):** No evidence.  
- **V3 HIGH (C > D) or EQUAL (C = D):** No evidence.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each valve's delta is determined by the comparison of its connected tanks.  
- Changes to non-connected tanks (e.g., C and D during V1 activation) follow fixed patterns tied to the comparison case, not the valve's direct connections.  
- The trajectory's reward of 0 indicates the agent failed to reach the goal within the budget, but this does not invalidate the inferred rules.  

**Limitations:**  
- Rules for untested cases (e.g., V1 EQUAL) remain speculative.  
- The delta for non-connected tanks (e.g., C and D during V1 activation) may depend on external factors not captured in the provided data.  

**Citation:**  
Trajectory `H12` provides evidence for V1-HIGH, V1-LOW, V2-EQUAL, and V3-LOW. Other cases are untested.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Rule Inference from Trajectory H13

**Supported Rules:**
1. **Valve V2 (B and C):**
   - **Comparison EQUAL (B = C):**  
     - Δ = [0, 0, +1, -1]  
     - *Example:* Initial [8,6,6,10] → [8,6,7,9] (C↑1, D↓1).  
   - **Comparison HIGH (B > C):**  
     - Δ = [-1, 0, 0, 0]  
     - *Example:* Initial [7,6,5,9] → [6,6,5,9] (A↓1).  
   - *Unresolved:* No data for LOW (B < C) case for V2.  

2. **Valve V3 (C and D):**
   - **Comparison LOW (C < D):**  
     - Δ = [0, 0, -1, 0]  
     - *Example:* Initial [8,6,7,9] → [7,6,6,9] (C↓1, A↓1).  
   - *Unresolved:* No data for HIGH or EQUAL cases for V3.  

3. **Valve V1 (A and B):**
   - **Comparison HIGH (A > B):**  
     - Δ = [-1, 0, -1, +1]  
     - *Example:* Initial [7,6,6,9] → [6,6,5,10] (A↓1, C↓1, D↑1).  
   - **Comparison EQUAL (A = B):**  
     - Δ = [+1, 0, 0, -1]  
     - *Example:* Initial [6,6,5,10] → [7,6,5,9] (A↑1, D↓1).  
   - *Unresolved:* No data for LOW (A < B) case for V1.  

**Observations:**
- **Confirmed:** Rules for V2 (EQUAL, HIGH), V3 (LOW), and V1 (HIGH, EQUAL) align with the trajectory.  
- **Untested:** Cases like V2 LOW, V3 HIGH/EQUAL, and V1 LOW remain unverified.  
- **Anomalies:** Changes to non-connected tanks (e.g., D during V2 opens) suggest potential unmodeled interactions or trajectory errors.  

**Caveats:**  
- This skill applies only to the observed cases in trajectory H13.  
- Unresolved cases may require additional data or rule adjustments.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference for Tank Level Adjustments

**Supported Rules:**
- **Valve V1 (A-B):**
  - **EQUAL (A == B):** Δ = [1, 0, 0, -1]  
    *Example:* Step 1 (A=3, B=3 → A+1, D-1).
  - **HIGH (A > B):** Δ = [-1, 0, -1, +1]  
    *Example:* Step 2 (A=4, B=3 → A-1, C-1, D+1).
  - **LOW (A < B):** Δ = [1, 0, 0, 0]  
    *Example:* Step 4 (A=2, B=3 → A+1).

- **Valve V2 (B-C):**
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
    *Example:* Steps 6-7 (B=3, C=1 → A-1).

- **Valve V3 (C-D):**
  - **LOW (C < D):** Δ = [-1, 0, -1, 0]  
    *Example:* Step 3 (C=2, D=4 → A-1, C-1).

**Unresolved Cases:**
- **V2 (B-C):** No data for **EQUAL (B == C)** or **LOW (B < C)**.
- **V3 (C-D):** No data for **HIGH (C > D)** or **EQUAL (C == D)**.

**Observations:**
- The trajectory shows consistent delta vectors for tested cases, but untested scenarios (e.g., V2 with EQUAL/LOW) remain unresolved.  
- The final reward of 0 indicates the goal [2,3,0,4] was not achieved, but this does not invalidate the derived rules for the observed steps.  

**Caveats:**
- Rules apply only to the tested comparison cases. Unobserved cases may behave differently.  
- Changes to non-connected tanks (e.g., V1 affecting D) are explicitly modeled via delta vectors, even though the valve’s physical connection suggests otherwise. This implies the system’s behavior may include indirect tank interactions.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Rule Inference from Trajectory Observations

#### **Supported Rules**
1. **Valve V1**  
   - **Comparison Case: EQUAL (A = B)**  
     - Delta: `[+1, 0, 0, -1]` (A increases by 1, D decreases by 1).  
     - Example: Step 1 (before `[3,3,3,5]` → after `[4,3,3,4]`).  
   - **Comparison Case: HIGH (A > B)**  
     - Delta: `[-1, 0, -1, +1]` (A and C decrease by 1, D increases by 1).  
     - Example: Step 2 (before `[4,3,3,4]` → after `[3,3,2,5]`).  

2. **Valve V2**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[-1, 0, 0, 0]` (A decreases by 1).  
     - Example: Step 3 (before `[3,3,2,5]` → after `[2,3,2,5]`).  
     - **Unresolved**: Step 5 shows a delta of `[-2, 0, -1, 0]` (A and C decrease), suggesting variability in delta magnitude.  

3. **Valve V3**  
   - **Comparison Case: LOW (C < D)**  
     - Delta: `[-1, 0, -1, 0]` (A and C decrease by 1).  
     - Example: Step 4 (before `[2,3,2,5]` → after `[1,3,1,5]`).  
     - **Unresolved**: Step 8 shows a delta of `[+1, 0, 0, 0]` (A increases), contradicting the expected pattern.  

#### **Observations and Constraints**
- **Valve Actions Affect All Tanks**: Despite being assigned to two tanks, valve actions appear to influence all four tanks (e.g., V1 affects D). This contradicts the initial assignment but aligns with the observed deltas.  
- **Inconsistent Deltas**: For V2 and V3, deltas vary across steps with the same comparison case (e.g., HIGH for V2 in step 3 vs. step 5). This suggests missing rules or untested scenarios.  
- **Budget and Reward**: The trajectory exhausts the budget (8 steps) without reaching the goal, indicating the rules may not be sufficient or the task requires additional steps.  

#### **Unresolved Cases**
- **V2 in HIGH Case**: Delta variability (e.g., `[-1, 0, 0, 0]` vs. `[-2, 0, -1, 0]`) suggests missing rules or context-dependent behavior.  
- **V3 in LOW Case**: Delta inconsistency (e.g., `[-1, 0, -1, 0]` vs. `[+1, 0, 0, 0]`) indicates potential untested scenarios or errors in the example.  

#### **Conclusion**
The rules for V1 are consistent, but V2 and V3 exhibit variability. Future tasks should test these valves with additional steps to confirm or refine the rules. The trajectory's failure to reach the goal may stem from insufficient steps or incomplete rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **Valve V1 (A & B):**  
  - **LOW (A < B):** Δ = [1, 0, 0, 0]  
    *Example:* Step 2 (before [1,8,6,11] → after [2,8,6,11]).  
- **Valve V2 (B & C):**  
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
    *Example:* Step 4 (before [1,8,5,11] → after [0,8,5,11]).  
- **Valve V3 (C & D):**  
  - **LOW (C < D):** Δ = [-1, 0, -1, 0]  
    *Example:* Step 1 and Step 3 (before [2,8,7,11] → after [1,8,6,11]; before [2,8,6,11] → after [1,8,5,11]).  

**Unresolved Cases:**  
- Other comparison cases (EQUAL or HIGH for V1, EQUAL or LOW for V2, HIGH or EQUAL for V3) are **not observed** in the trajectory. These remain possible but untested.  
- For example, if V1 is opened when A == B (EQUAL), the delta could vary (e.g., [0, 0, 0, 0] or other values).  

**Observations:**  
- The trajectory H16 failed to reach the goal [0,8,6,11], ending at [0,8,5,11]. The final step (V2) reduced A to 0 but left C at 5 instead of 6.  
- The rules are **applicable only to the tested cases** and do not generalize to unobserved scenarios.  

**Note:** This skill is derived from the provided trajectory and does not account for untested valve-comparison combinations.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
## Skill: Valve Rule Inference from Trajectory H17

### Supported Rules
- **Valve V2 (B-C connection):**
  - **Comparison Case LOW (B < C):**  
    Delta vector: `[-1, +1, 0, +1]`  
    *Applies to all four tanks simultaneously.*  
    *Example:*  
    - Before: `[6,3,7,7]` → After: `[5,4,7,8]` (B increases by +1, D increases by +1).

- **Valve V3 (C-D connection):**
  - **Comparison Case EQUAL (C = D):**  
    Delta vector: `[-1, -1, +1, 0]`  
    *Example:*  
    - Before: `[8,3,6,6]` → After: `[7,2,7,6]` (A and B decrease by -1, C increases by +1).
  - **Comparison Case LOW (C < D):**  
    Delta vector: `[-1, 0, -1, 0]`  
    *Example:*  
    - Before: `[5,4,7,8]` → After: `[4,4,6,8]` (A and C decrease by -1).

### Unresolved Cases
- **Valve V2 (B-C connection):**  
  - **Comparison Case HIGH (B > C):**  
    *No evidence from trajectory H17.*  
    *Possibility: Delta vector could involve different changes (e.g., B decreases, C increases).*
- **Valve V3 (C-D connection):**  
  - **Comparison Case HIGH (C > D):**  
    *No evidence from trajectory H17.*  
    *Possibility: Delta vector might involve C decreasing and D increasing.*

### Observations
- The trajectory H17 exhausts the budget (reward 0), but individual steps align with the inferred rules.  
- All changes are applied simultaneously to all four tanks, even if the valve connects only two.  
- The rules for V2 and V3 are validated for specific comparison cases but remain untested for others.
```
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules and Observations

**Supported Rules**  
1. **Valve V1**  
   - **HIGH** (A > B): `[ -1, 0, -1, +1 ]`  
     *Observed in step 1 (before: [4,3,2,7] → after: [3,3,1,8])*  
   - **EQUAL** (A = B): `[ +1, 0, 0, -1 ]`  
     *Observed in step 2 (before: [3,3,1,8] → after: [4,3,1,7])*  
   - **LOW** (A < B): `[ +1, 0, 0, 0 ]`  
     *Observed in step 5 (before: [2,3,0,7] → after: [3,3,0,7])*  

2. **Valve V2**  
   - **HIGH** (B > C): `[ -1, 0, 0, 0 ]`  
     *Observed in step 4 (before: [3,3,0,7] → after: [2,3,0,7])*  

3. **Valve V3**  
   - **LOW** (C < D):  
     - `[ -1, 0, -1, 0 ]` (step 3: before: [4,3,1,7] → after: [3,3,0,7])  
     - `[ -1, 0, 0, 0 ]` (step 6: before: [3,3,0,7] → after: [2,3,0,7])  
     *Conflict detected: inconsistent deltas for the same comparison case. No definitive rule established.*  

---

**Observations**  
- **Confirmed Rules**: V1 and V2 deltas are consistent across their observed cases.  
- **Unresolved Case**: V3’s **LOW** comparison case has conflicting deltas, suggesting either an error in the data or an untested rule.  
- **Trajectory Outcome**: The episode ended with a reward of 0 (budget exhausted), indicating the sequence of actions failed to reach the goal. This does not invalidate the derived rules but highlights the need for further testing.  

**Untested Possibilities**  
- V3’s **LOW** case may depend on additional factors (e.g., tank D’s value).  
- Other comparison cases for V2 or V3 may exist but are not observed in this trajectory.  

**Applicability**  
- Rules for V1 and V2 are fully applicable to their respective comparison cases.  
- V3’s **LOW** case remains unresolved and requires further evidence.  

This skill provides actionable rules for V1 and V2 but highlights the need for additional data to resolve V3’s ambiguity.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Rule Inference from Trajectory H19

**Supported Rules:**
1. **Valve V1:**
   - **EQUAL (A = B):**  
     Change vector: `[+1, 0, 0, -1]`  
     *Example:* Step 1 (A=6, B=6 → A=7, D=4).  
   - **LOW (A < B):**  
     Change vector: `[+1, 0, 0, 0]`  
     *Example:* Step 5 (A=6, B=7 → A=7, B=7).  

2. **Valve V2:**
   - **LOW (B < C):**  
     Change vector: `[-1, +1, 0, +1]`  
     *Example:* Step 2 (B=6, C=9 → A=6, B=7, D=5).  

3. **Valve V3:**
   - **HIGH (C > D):**  
     Change vector: `[0, 0, +1, 0]`  
     *Example:* Steps 3–4 (C=9, D=5 → C=10, C=11).  

**Unresolved Cases:**  
- **V1 with HIGH (A > B):** No data to determine the vector.  
- **V2 with HIGH (B > C) or EQUAL (B = C):** No data to determine the vector.  
- **V3 with EQUAL (C = D) or LOW (C < D):** No data to determine the vector.  

**Key Observations:**  
- The change vector for a valve depends on the comparison case between its connected tanks.  
- Non-connected tanks may experience unintended changes (e.g., D in Step 1), suggesting the rules apply to all four tanks, not just the connected ones.  
- The trajectory fails to reach the goal, but individual steps follow the inferred rules.  

This skill is limited to the observed cases and cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Rule Inference from Trajectory H20

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison Case: EQUAL** (A = B) → Δ = [1, 0, 0, -1]  
     *Example:* Initial [5,5,2,3] → [6,5,2,2] (A↑1, D↓1).
2. **Valve V2 (B-C):**
   - **Comparison Case: HIGH** (B > C) → Δ = [-1, 0, 0, 0]  
     *Example:* [6,5,2,2] → [5,5,2,2] (A↓1).

**Unresolved Cases:**
- **V1:** No evidence for HIGH (A > B) or LOW (A < B) comparison cases.
- **V2:** No evidence for EQUAL (B = C) or LOW (B < C) comparison cases.
- **V3 (C-D):** No steps involve V3; rules are unknown.

**Observations:**
- The trajectory confirms that **V1** and **V2** have deterministic deltas for specific comparison cases. However, other cases remain untested.
- The goal [0,5,1,3] was not achieved, but this does not invalidate the inferred rules. The budget (8 steps) was fully consumed, suggesting the task may require additional steps or different valve sequences.

**Note:** This skill applies only to the rules explicitly validated by the trajectory. Unresolved cases may require further experimentation.
</trajectory_skill>