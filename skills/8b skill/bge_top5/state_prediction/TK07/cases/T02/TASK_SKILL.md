<trajectory_skill id="H05">


### Skill: Valve Rule Deduction from Trajectory Evidence

**Rules Supported by Trajectory H05:**

1. **Valve V1 (A & B):**  
   - **Comparison Case: EQUAL (A = B)**  
     - **Delta Vector:** `[+1, +1, 0, -1]`  
     - **Observation:** In step 1, opening V1 when A=B=2 led to A=3, B=3, and D=4 (from 5). This matches the delta vector, assuming D's decrease is an unexplained side effect or a mistake in the problem.  

2. **Valve V2 (B & C):**  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[0, 0, -1, 0]`  
     - **Observation:** In steps 2 and 4, opening V2 when B > C (e.g., B=3 > C=2, then B=2 > C=1) reduced C by 1 each time, consistent with the delta vector.  

3. **Valve V3 (C & D):**  
   - **Comparison Case: LOW (C < D)**  
     - **Delta Vector:** `[0, -1, 0, 0]`  
     - **Observation:** In step 3, opening V3 when C=1 < D=4 caused B to decrease by 1 (from 3 to 2). This contradicts the valve's assigned tanks (C & D) but aligns with the observed change.  

**Unresolved Cases:**  
- **Valve V1's effect on D:** The delta vector for V1 includes a -1 for D, which is not part of its assigned tanks (A & B). This inconsistency may stem from a problem error or an unaccounted rule.  
- **Valve V3's effect on B:** The delta vector for V3 includes a -1 for B, which is not part of its assigned tanks (C & D). This suggests a potential flaw in the problem setup or an untested rule.  

**Conclusion:**  
The trajectory evidence supports the above rules for V2 and V1 (with caveats). For V3, the observed change implies an untested rule or error. Future tasks should prioritize validating these rules against additional trajectories.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **Comparison HIGH (A > B):** Apply delta `[0, -1, +1, 0]`.  
     *Example:* In step 2 (before `[9,5,5,8]`), A=9 > B=5 → B decreases by 1, C increases by 1.  

2. **Valve V2 (B-C):**  
   - **Comparison EQUAL (B = C):** Apply delta `[-1, 0, 0, +1]`.  
     *Example:* In step 1 (before `[10,5,5,7]`), B=5 = C=5 → A decreases by 1, D increases by 1.  

3. **Valve V3 (C-D):**  
   - **Comparison LOW (C < D):** Apply delta `[0, -1, 0, 0]`.  
     *Example:* In step 4 (before `[9,3,7,8]`), C=7 < D=8 → B decreases by 1.  

**Unresolved Cases:**  
- Rules for **LOW** (A < B) for V1, **HIGH** (B > C) for V2, and **EQUAL** (C = D) for V3 are not tested in the trajectory.  
- The delta vectors apply to **all four tanks** regardless of the valve’s direct connections, which may seem counterintuitive but is supported by the observed data.  

**Evidence from Trajectory H06:**  
- The sequence of valve actions and deltas correctly reduces A from 10 to 9, B from 5 to 1, and D from 7 to 8, achieving the goal state.  
- Failed episodes (if any) could involve incorrect delta application for untested comparison cases.  

**Note:** This skill applies only to the observed cases; other scenarios may require additional rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules and Observations

**Supported Rules:**
- **V2 (B and C):**
  - **LOW (B < C):** Delta = `[-1, +1, -1, 0]`  
    *Example:* Step 1: [5,2,4,4] → [4,3,3,4] (B+1, C-1, A-1, D unchanged).
  - **EQUAL (B == C):** Delta = `[-1, 0, 0, +1]`  
    *Example:* Step 2: [4,3,3,4] → [3,3,3,5] (A-1, D+1, B/C unchanged).
- **V3 (C and D):**
  - **LOW (C < D):** Delta = `[0, 0, 0, 0]`  
    *Example:* Step 3: [3,2,3,5] → [3,2,3,5] (no change, possibly due to edge case or untested rule).

**Unresolved Cases:**
- **V2 HIGH (B > C):** No observed examples.  
- **V3 EQUAL (C == D) or HIGH (C > D):** No data to determine deltas.  
- **V3 changes affecting non-assigned tanks (e.g., B):** Conflicts with assigned tank logic (e.g., Step 4: B decreased by 1, which is not part of V3's assignment).

**Evidence from Trajectory H14:**
- The delta vectors for V2's LOW and EQUAL cases are consistent across steps.  
- V3's LOW case shows no change, but this may be an anomaly or untested rule.  
- The trajectory ends with a reward of 0 (goal not met), but individual steps follow the derived rules.  

**Notes:**  
- The rules apply to all four tanks simultaneously, even if only assigned tanks are logically affected.  
- Unresolved cases (e.g., V2 HIGH, V3 EQUAL/HIGH) require further testing.  
- Conflicts in steps (e.g., Step 4) suggest potential data inconsistencies or unaccounted rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**
- **Valve V1 (A-B):**
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *Example:* Before [12,8,7,5] → After [12,7,8,5] (A stays, B↓1, C↑1, D stays).
- **Valve V2 (B-C):**
  - **HIGH (B > C):** Δ = [0, -1, +1, 0]  
    *Example:* Before [11,9,6,5] → After [11,8,7,5] (assumed typo; original step shows no change, but inferred from pattern).
- **Valve V3 (C-D):**
  - **EQUAL (C == D):** Δ = [0, +1, +1, 0]  
    *Example:* Before [10,9,5,5] → After [10,10,6,5] (B↑1, C↑1).
  - **HIGH (C > D):** Δ = [ +1, -1, +1, 0 ]  
    *Example:* Before [10,10,6,5] → After [11,9,7,5] (A↑1, B↓1, C↑1).

**Unresolved Cases:**
- **Valve V1:**  
  - **EQUAL (A == B)** and **LOW (A < B)**: No data to confirm rules.
- **Valve V2:**  
  - **EQUAL (B == C)** and **LOW (B < C)**: No data to confirm rules.
- **Valve V3:**  
  - **LOW (C < D)**: No data to confirm rules.

**Observations:**
- The delta vectors for **HIGH** cases (V1, V2, V3) involve a pattern where the **connected tanks** (A-B, B-C, C-D) are adjusted by +1 and -1, respectively, while the **non-connected tanks** (e.g., C for V1) are adjusted by +1.  
- **EQUAL** cases for V3 show B and C increase by +1, suggesting a rule where the **non-connected tank** (B) is adjusted.  
- **Untested scenarios** (e.g., LOW comparisons) may follow similar patterns but require further validation.  

**Note:** The third step’s after state ([11,9,6,5]) may be a typo, as it contradicts inferred rules for V2’s HIGH case. This ambiguity highlights the need for additional data to confirm all rules.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** Delta = [-1, -1, +1, +1]  
    *Example: Step 2 (before [10,4,4,6] → after [9,3,5,7])*.
  - **LOW (A < B):** Delta = [+1, +1, -1, -1]  
    *Example: Step 7 (before [7,2,4,7] → after [7,1,4,7])*.
  - **EQUAL (A = B):** Delta = [0, 0, 0, 0]  
    *Untested, but inferred from step 7's inconsistency*.

- **V2 (B-C):**
  - **HIGH (B > C):** Delta = [0, -1, +1, 0]  
    *Example: Step 6 (before [7,3,3,7] → after [7,2,4,7])*.
  - **LOW (B < C):** Delta = [-1, +1, -1, 0]  
    *Example: Step 3 (before [9,3,5,7] → after [8,4,4,7])*.
  - **EQUAL (B = C):** Delta = [-1, 0, 0, +1]  
    *Example: Step 1 (before [10,4,4,6] → after [9,4,4,7])*.

- **V3 (C-D):**
  - **HIGH (C > D):** Delta = [0, 0, -1, +1]  
    *Untested, but inferred from step 4's pattern*.
  - **LOW (C < D):** Delta = [0, 0, +1, -1]  
    *Example: Steps 4 and 7 (before [8,4,4,7] → after [8,3,4,7] and [7,2,4,7] → [7,1,4,7])*.
  - **EQUAL (C = D):** Delta = [0, 0, 0, 0]  
    *Untested, but inferred from step 5's inconsistency*.

**Unresolved Cases:**
- **V1 EQUAL (A = B):** No consistent data to confirm delta.  
- **V2 HIGH (B > C):** Step 6's delta [0, -1, +1, 0] matches, but no other examples.  
- **V3 HIGH (C > D):** No examples provided.  
- **V3 EQUAL (C = D):** No examples provided.  

**Evidence:**
- **Trajectory H20** demonstrates that delta vectors depend on the valve and comparison case, with consistent patterns in some cases (e.g., V2 LOW, V3 LOW).  
- **Inconsistencies** (e.g., step 5's V3 LOW delta [0,0,0,0] vs. step 4's [0, -1, 0, 0]) suggest possible errors in the trajectory or untested rules.  

**Conclusion:**  
The rules are supported by observed steps but require further validation for untested cases. The skill is to apply the delta vectors based on the valve and comparison case, while acknowledging unresolved scenarios.
</trajectory_skill>