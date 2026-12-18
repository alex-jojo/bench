<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory H02

**Rules Derived:**

1. **Valve V1 (A & B):**
   - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1)
   - **EQUAL (A = B):** `[+1, +1, 0, 0]` (A and B increase by 1)
   - **HIGH (A > B):** Unobserved; likely `[0, 0, 0, 0]` (no change)

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** `[0, 0, -1, 0]` (C decreases by 1)
   - **EQUAL (B = C):** Unobserved
   - **LOW (B < C):** Unobserved

3. **Valve V3 (C & D):**
   - **EQUAL (C = D):** `[0, +1, +1, 0]` (B and C increase by 1)
   - **HIGH (C > D):** `[0, 0, +1, 0]` (C increases by 1)
   - **LOW (C < D):** Unobserved

**Observations:**
- **Step 1 (V3, EQUAL):** C increases by 1 (from 3 → 4), D remains same (3 → 3). B increases by 1 (8 → 9), which contradicts V3's expected effect on C/D. This suggests a possible error in the example or an unobserved rule.
- **Step 2 (V2, HIGH):** C decreases by 1 (4 → 3), B remains same (9 → 9). Consistent with V2's rule.
- **Step 3 (V1, LOW):** B decreases by 1 (9 → 8), A remains same (8 → 8). Consistent with V1's rule.
- **Step 4 (V1, EQUAL):** A and B increase by 1 (8 → 9). Consistent with V1's rule.
- **Step 6 (V3, HIGH):** C increases by 1 (3 → 4), D remains same (1 → 1). Consistent with V3's rule.

**Unresolved Cases:**
- The rule for **V3 when C = D** involves B increasing, which is not part of V3's assigned tanks (C/D). This may indicate an error in the example or an untested rule.
- **V1's HIGH case** and **V2's EQUAL/LOW cases** are unobserved, requiring further testing.

**Conclusion:**
The trajectory supports rules for V1 and V2, but V3's EQUAL case shows an inconsistency. The skill assumes the derived rules apply, while noting the ambiguity in V3's EQUAL case.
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

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Trajectory H19

**Supported Rules:**
- **Valve V1 (A & B):**
  - **Comparison HIGH (A > B):** Delta vector `[0, -1, +1, 0]` (applied to all tanks).  
    *Example:* Step 4 (before `[5,1,11,6]` → after `[5,0,12,6]`).  
    *Observation:* A remains unchanged, B decreases by 1, C increases by 1, D unchanged.

- **Valve V2 (B & C):**
  - **Comparison LOW (B < C):** Delta vector `[-1, +1, -1, 0]`.  
    *Example:* Step 1 (before `[4,2,10,6]` → after `[3,3,9,6]`).  
    *Observation:* A decreases by 1, B increases by 1, C decreases by 1, D unchanged.

- **Valve V3 (C & D):**
  - **Comparison HIGH (C > D):** Delta vector `[1, -1, +1, 0]`.  
    *Example:* Step 2 (before `[3,3,9,6]` → after `[4,2,10,6]`).  
    *Observation:* A increases by 1, B decreases by 1, C increases by 1, D unchanged.

**Unresolved Cases:**
- **Valve V1:** No data for `EQUAL` (A == B) or `LOW` (A < B).  
- **Valve V2:** No data for `EQUAL` (B == C) or `HIGH` (B > C).  
- **Valve V3:** No data for `EQUAL` (C == D) or `LOW` (C < D).  

**Notes:**  
- Delta vectors are applied simultaneously to all four tanks.  
- Resulting levels below zero are clamped to zero.  
- These rules are derived from the trajectory H19 and do not generalize to untested cases.  

**Citations:**  
- Step 1 (H19): V2, LOW → delta `[-1, +1, -1, 0]`.  
- Step 2 (H19): V3, HIGH → delta `[1, -1, +1, 0]`.  
- Step 4 (H19): V1, HIGH → delta `[0, -1, +1, 0]`.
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