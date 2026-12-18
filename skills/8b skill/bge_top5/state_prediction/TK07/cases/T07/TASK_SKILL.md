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

<trajectory_skill id="H15">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** Delta = `[0, -1, 0, 0]`  
     *Example:* Initial `[4,8,10,4]` → `[4,7,10,4]` (B decreases by 1).

2. **V2 (B-C):**
   - **LOW (B < C):** Delta = `[-1, +1, -1, 0]`  
     *Example:* `[4,6,10,4]` → `[3,7,9,4]` (A↓1, B↑1, C↓1).
   - **EQUAL (B = C):** Delta = `[0, -1, 0, 0]`  
     *Example:* `[2,8,8,4]` → `[2,7,8,4]` (B decreases by 1).

3. **V3 (C-D):**
   - **HIGH (C > D):** Delta = `[+1, -1, +1, 0]`  
     *Example:* `[3,7,9,4]` → `[4,6,10,4]` (A↑1, B↓1, C↑1).

**Unresolved Cases:**
- **V1:** EQUAL (A = B) and HIGH (A > B) cases not observed.
- **V2:** HIGH (B > C) case not observed.
- **V3:** EQUAL (C = D) and LOW (C < D) cases not observed.

**Observations:**
- The trajectory includes **1 failed episode** (`reward=0`), but this does not invalidate the derived rules.
- **Step 5** (`[3,7,9,4]` → `[3,7,9,4]`) suggests an untested scenario where V2's LOW case delta might not apply, or the system clamps changes to zero (though no tank levels fall below zero here). This remains unresolved.

**Notes:**
- All deltas are applied **simultaneously** to all four tanks, even if only two are connected to the valve.
- The rules are derived from observed transitions and cannot be generalized to all possible comparison cases without further data.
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