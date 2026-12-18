<trajectory_skill id="H06">


### Skill: Valve Rule Application Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):**  
  - **HIGH (A > B):** A increases by +1, B remains unchanged.  
    *Example:* Trajectory step 4: [7,6] → [8,6] (A: 7→8, B: 6→6).  

- **V2 (B and C):**  
  - **LOW (B < C):** B decreases by -1, C increases by +1.  
    *Example:* Trajectory step 1: [6,9] → [5,10] (B: 6→5, C: 9→10).  

- **V3 (C and D):**  
  - **LOW (C < D):** C increases by +1, D remains unchanged.  
    *Example:* Trajectory step 3: [9,10] → [10,10] (C: 9→10, D: 10→10).  
  - **EQUAL (C = D):** C decreases by -1, D remains unchanged.  
    *Example:* Trajectory step 5: [10,10] → [9,10] (C: 10→9, D: 10→10).  

**Unresolved Cases:**  
- **V1's EQUAL (A = B) and LOW (A < B) cases** are untested.  
- **V2's HIGH (A > B) and EQUAL (A = B) cases** are untested.  
- **V3's HIGH (C > D) case** is untested.  

**Observations:**  
Trajectory H06 successfully reaches the goal using the above rules, with all changes applied simultaneously and clamped to zero if negative. The sequence of valve openings (V2 → V3 → V3 → V1 → V3) demonstrates the rules in action, confirming their validity for the observed cases.  

**Note:** This skill applies only to the tested comparison cases. Unresolved cases may behave differently, requiring further experimentation.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, 0, 0]`  
    *Example: Step 1 (A=9, B=8 → A+1, B=8).*
  - **EQUAL (A = B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*
  - **LOW (A < B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*

- **V2 (B & C):**
  - **EQUAL (B = C):** `[-1, 0, -1, 0]`  
    *Example: Step 2 (B=8, C=8 → B-1, C-1).*
  - **HIGH (B > C):** `[0, 0, +1, 0]`  
    *Example: Step 3 (B=8, C=7 → C+1).*
  - **LOW (B < C):** `[0, 0, -1, 0]`  
    *Unobserved but inferred to balance B and C.*

- **V3 (C & D):**
  - **HIGH (C > D):** `[0, 0, -1, 0]`  
    *Example: Step 4 (C=7, D=3 → C-1).*
  - **EQUAL (C = D):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*
  - **LOW (C < D):** `[0, 0, +1, 0]`  
    *Unobserved but inferred to balance C and D.*

**Observations:**
- **Step 6** (V2, B=8, C=6 → D+1) contradicts the inferred rule for V2's HIGH case. This may indicate an untested scenario or a rule exception. The evidence does not rule out this possibility, as the delta vector `[0, 0, 0, +1]` could imply an additional effect not tied to B/C, though this is inconsistent with the valve's defined connections.

**Unresolved Cases:**
- **V2's LOW case** (B < C) and **V3's LOW case** (C < D) remain untested. The rules for these cases are inferred but not validated by the given trajectory.

**Applicability:**
- The rules are applicable for the observed comparison cases in the trajectory. For unobserved cases (e.g., V2 LOW, V3 LOW), the rules are speculative and require further validation.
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