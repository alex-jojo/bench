<trajectory_skill id="H05">


### Skill: Valve Delta Rules from Trajectory H05

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[+1, 0, 0, 0]`  
    *Example:* Initial `[8,5,10,3]` → `[9,5,10,3]` (A increases by 1).  
- **V2 (B-C):**  
  - **LOW (B < C):** Delta = `[0, -1, +1, 0]`  
    *Example:* Initial `[9,5,10,3]` → `[8,4,11,3]` (B decreases by 1, C increases by 1).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, 0, -1, 0]`  
    *Example:* Initial `[8,4,10,3]` → `[8,4,9,3]` (C decreases by 1).  

**Unresolved Cases:**  
- **V1:** No data for `EQUAL` (A = B) or `LOW` (A < B).  
- **V2:** No data for `HIGH` (B > C) or `EQUAL`.  
- **V3:** No data for `EQUAL` (C = D) or `LOW` (C < D).  

**Observations:**  
- The trajectory confirms that the rules for V1 (HIGH), V2 (LOW), and V3 (HIGH) are consistent with the observed changes.  
- The final goal `[8,4,9,3]` is achieved by applying the specified valve actions, validating the rules for the tested cases.  
- **Untested possibilities** include other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in EQUAL/LOW), which may behave differently.  

**Applicability:**  
These rules apply only to the tested comparison cases. For other scenarios, the behavior remains unknown.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve V2 Delta Rules for Comparison Cases  
**Applicability:**  
- **EQUAL (B == C):** Delta vector `[-1, 0, -1, 0]`  
- **HIGH (B > C):** Delta vector `[0, 0, 0, +1]`  
- **LOW (B < C):** Unresolved (no observed cases in trajectory H10)  

**Observations from Trajectory H10:**  
- **EQUAL Case:**  
  - Initial state `[2, 3, 3, 7]` → After applying `[-1, 0, -1, 0]`, result `[1, 3, 2, 7]` matches the step outcome.  
- **HIGH Case:**  
  - Steps 2–4 show B (3) > C (2) repeatedly. Applying `[0, 0, 0, +1]` increases D by 1 each time, aligning with the observed `[1, 3, 2, 7] → [1, 3, 2, 8] → [1, 3, 2, 9] → [1, 3, 2, 10]`.  

**Unresolved Possibility:**  
- The **LOW** case (B < C) has no recorded instances in the provided trajectory. While the rules for EQUAL and HIGH are validated, the delta for LOW remains undetermined and could vary based on untested scenarios.  

**Note:** This skill applies only to valve V2 and assumes the public valve assignments (V1: A/B, V2: B/C, V3: C/D). Other valves (V1, V3) are not addressed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**
1. **Valve V1:**
   - **Comparison EQUAL (A = B):**  
     Δ = [1, -1, -1, 0]  
     *Example:* Step 1: [2,2,8,5] → [3,1,7,5] (A+1, B-1, C-1, D=0).
   - **Comparison HIGH (A > B):**  
     Δ = [1, 0, 0, 0]  
     *Example:* Step 3: [2,0,8,5] → [3,0,8,5] (A+1, B=0, C=0, D=0).
   - **Comparison LOW (A < B):**  
     *Unresolved.* No observed data for V1 with A < B.  

2. **Valve V2:**
   - **Comparison LOW (B < C):**  
     Δ = [-1, -1, +1, 0] (Step 2: [3,1,7,5] → [2,0,8,5]).  
     *Inconsistency:* Step 4 ([2,0,8,5] → [2,0,9,5]) suggests Δ = [0, 0, +1, 0], conflicting with the above.  
     *Possible Explanation:* Delta may depend on tank values (e.g., B=0 in Step 4).  

**Unresolved Cases:**
- **Valve V2's LOW comparison:** Delta vector inconsistent across steps.  
- **Valve V3:** No data provided to infer rules.  
- **Valve V1's LOW comparison:** No observed examples to define Δ.  

**Observations from Trajectory H18:**
- The final state [4,0,9,5] fails to reach the goal [2,0,10,5], likely due to overuse of V1 (budget exhausted).  
- The delta rules for V1 and V2 are partially validated but require further testing.  

**Note:** This skill applies only to the given instance and assumes the rules are fixed per valve and comparison case. Unresolved cases may require additional data or context.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):** Delta = [0, +1, 0, -1]  
     *Example:* Step 7 (before [0,9,7,10] → after [0,10,7,9]).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [0, 0, 0, +1]  
     *Example:* Steps 3, 4, 6 (e.g., before [1,8,6,8] → after [1,8,6,9]).
   - **EQUAL (B = C):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 1 (before [3,8,8,7] → after [2,8,7,7]).

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 2 (before [2,8,7,7] → after [1,8,6,7]).
   - **LOW (C < D):** Delta = [-1, +1, +1, 0]  
     *Example:* Step 5 (before [1,8,6,9] → after [0,9,7,9]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** and **EQUAL (A = B)**: No data provided.
- **V2 LOW (B < C)** and **V3 HIGH (C > D)**: No data provided.  
  *Note:* These cases may follow different rules not observed in the given trajectory.

**Key Observations:**
- **V2 and V3 share the same delta for EQUAL cases** ([-1, 0, -1, 0]), suggesting a shared mechanism for balancing tanks.
- **V3's LOW case** increases C and B while decreasing A, which may prioritize filling C/D.  
- The trajectory’s failure (reward 0) reflects reaching the budget limit, not the goal, but the steps validate the rules for observed cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Patterns for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A & B):**
   - **Comparison Case: LOW (A < B)** → Apply delta vector `[0, +1, 0, 0]` (B increases by 1).
   - **Example:** Step 4: Before `[0,9,5,6]` → After `[0,10,5,5]` (B increases by 1).

2. **Valve V3 (C & D):**
   - **Comparison Case: EQUAL (C = D)** → Apply delta vector `[0, 0, -1, 0]` (C decreases by 1).
   - **Comparison Case: LOW (C < D)** → Apply delta vector `[0, 0, +1, 0]` (C increases by 1).
   - **Example:** Step 1: Before `[2,8,6,6]` → After `[1,8,5,6]` (C decreases by 1, EQUAL case).
   - **Example:** Step 2: Before `[1,8,5,6]` → After `[0,9,6,6]` (C increases by 1, LOW case).

3. **Valve V2 (B & C):**
   - **Comparison Case: HIGH (B > C)** → Apply delta vector `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).
   - **Example:** Step 7: Before `[0,11,4,5]` → After `[0,11,4,6]` (C increases by 1, but no explicit B change. This may indicate an untested case or a rule requiring further validation).

**Unresolved Cases:**
- **Valve V2 in other comparison cases (EQUAL, LOW)**: No observed examples in the trajectory to confirm deltas.
- **Valve V3 in HIGH (C > D)**: No examples in the trajectory to validate deltas.
- **Valve V1 in EQUAL (A = B)** or **HIGH (A > B)**: No examples in the trajectory to confirm deltas.

**Evidence from Trajectory:**
- **Step 1 & 3** (V3 in EQUAL): C decreases by 1.
- **Step 2** (V3 in LOW): C increases by 1.
- **Step 4** (V1 in LOW): B increases by 1.
- **Step 7** (V2 in LOW): C increases by 1 (but B remains unchanged, suggesting possible rule variation).

**Conclusion:**
The rules for V1 and V3 are supported by observed steps. For V2, only a partial rule (HIGH case) is validated. Other cases remain untested and require further data.
</trajectory_skill>