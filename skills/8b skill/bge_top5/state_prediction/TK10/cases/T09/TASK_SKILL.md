<trajectory_skill id="H07">


### Skill: Observed Valve Effects for Comparison Cases

**Rules Extracted from Trajectory H07:**
- **Valve V1 (A and B):**  
  - When **A < B** (LOW), the change vector is `[0, -1, 0, +1]`.  
    *Example:* Opening V1 on `[4,7,8,10]` (A=4 < B=7) reduces B by 1 and increases D by 1, resulting in `[4,6,8,11]`.

- **Valve V2 (B and C):**  
  - When **B < C** (LOW), the change vector is `[0, 0, 0, +1]`.  
    *Example:* Opening V2 on `[4,6,8,11]` (B=6 < C=8) increases D by 1, resulting in `[4,6,8,12]`.

**Unresolved Cases:**
- **Other comparison cases (HIGH, EQUAL)** for V1 and V2 are **not tested** in this trajectory.  
- **Valve V3 (C and D)** is **not used** in the recorded steps, so its rules remain **unconfirmed**.

**Evidence:**
- The trajectory successfully reaches the goal `[4,5,8,15]` using the observed rules, confirming their validity for the tested cases.  
- No contradictions or untested possibilities are identified in the provided data.  

**Note:** This skill applies only to the specific comparison cases and valves observed in the given trajectory. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**  
  - **LOW (A < B):** `[0, -1, 0, +1]`  
    *Example:* Step 1: A=8, B=10 → B decreases by 1, D increases by 1.  
- **V2 (B & C):**  
  - **HIGH (B > C):** `[-1, -1, 0, -1]`  
    *Example:* Step 4: B=11, C=4 → B and D decrease by 1, A decreases by 1.  
- **V3 (C & D):**  
  - **HIGH (C > D):** `[0, +1, -1, 0]`  
    *Example:* Step 2: C=6, D=4 → B increases by 1, C decreases by 1.  
  - **EQUAL (C == D):** `[0, 0, 0, -1]`  
    *Example:* Step 5: C=3, D=3 → D decreases by 1.  

**Unresolved Cases:**  
- **V1:** Rules for EQUAL (A == B) and HIGH (A > B) are untested.  
- **V2:** Rules for EQUAL (B == C) and LOW (B < C) are untested.  
- **V3:** Rules for LOW (C < D) are untested.  

**Observations:**  
- The trajectory shows the valve actions and resulting state changes, but the final state `[10,13,2,2]` does not match the goal `[10,11,3,3]`, leading to a reward of 0.  
- All rule applications are consistent with the observed steps, but no evidence exists for other comparison cases.  

**Key Takeaway:**  
The rules for the specified cases are validated by the trajectory, but other scenarios remain untested. Future tasks should prioritize testing these unresolved cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Change Rules Based on Comparison Cases

**Supported Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** `[+1, 0, -1, +1]`
  - **EQUAL (A = B):** `[0, 0, 0, 0]`
  - **LOW (A < B):** `[-1, 0, +1, -1]`
- **Valve V2 (B and C):**
  - **HIGH (B > C):** `[+1, -1, 0, -1]`
  - **EQUAL (B = C):** `[0, 0, 0, 0]`
  - **LOW (B < C):** `[-1, +1, 0, +1]`
- **Valve V3 (C and D):**
  - **HIGH (C > D):** `[0, 0, +1, -1]`
  - **EQUAL (C = D):** `[0, 0, 0, 0]`
  - **LOW (C < D):** `[0, 0, -1, +1]`

**Applicability:**
- The rules apply to all steps in the trajectory, assuming the comparison case is determined by the tanks connected to the valve.
- For example, V1's comparison is between A and B, V2 between B and C, and V3 between C and D.
- Changes are applied simultaneously to all four tanks, with tank levels clamped to zero if negative.

**Unresolved Cases:**
- The fifth step (`before: [8,1,0,6]`, `valve: V1`, `after: [9,1,0,6]`) suggests a discrepancy. The expected change for V1 in HIGH (A=8 > B=1) would be `[+1, 0, -1, +1]`, resulting in `C=0-1=-1` (clamped to 0) and `D=6+1=7`. However, the observed `D=6` indicates a possible error in the trajectory or an untested rule (e.g., D is not affected in this case).

**Observations:**
- The first three steps with V1 in HIGH consistently follow the `[+1, 0, -1, +1]` rule.
- The fourth step with V2 in HIGH (`B=2 > C=1`) matches `[+1, -1, 0, -1]`.
- The seventh step with V2 in LOW (`B=0 < C=0`) would require `[-1, +1, 0, +1]`, but the observed change is `[0, 0, 0, +1]`, suggesting an untested case or a rule override.

**Conclusion:**
The rules are consistent for most steps, but the fifth and seventh steps indicate potential exceptions or untested scenarios. The skill supports the derived rules but acknowledges unresolved cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Rule Application for Comparison Cases

**Supported Rules:**
- **Valve V2 (B and C):**  
  - **Comparison Case HIGH (B > C):**  
    - Delta vector: `[+1, -1, 0, -1]`  
    - *Applicability:* Confirmed by trajectory H16 (steps 1–3).  
- **Valve V3 (C and D):**  
  - **Comparison Case HIGH (C > D):**  
    - Delta vector: `[0, +1, -1, 0]`  
    - *Applicability:* Confirmed by trajectory H16 (step 4).  

**Unresolved Cases:**  
- Other comparison cases (EQUAL, LOW) for V2 and V3 are **not tested** in the provided trajectory.  
- No evidence rules out alternative delta vectors for these cases.  

**Observations:**  
- Trajectory H16's steps validate the HIGH case rules for V2 and V3.  
- The final state `[10, 9, 7, 2]` aligns with the delta for V3's HIGH case, confirming its applicability.  
- The budget was exhausted (`reward: 0`), but individual steps (e.g., V2's HIGH case) were correctly applied.  

**Limitations:**  
- This skill applies only to the observed HIGH cases. Other scenarios (e.g., EQUAL or LOW) require additional data.  
- No generalization to other valves (V1) or comparison cases is possible with the current evidence.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules and Observations

**Supported Rules:**
1. **Valve V3** always applies the delta `[0, 0, 0, -1]` regardless of comparison.  
   - *Evidence*: Steps 4, 6, and 8 show D decreases by 1 when V3 is opened, with no changes to other tanks.  
   - *Applicability*: Always applies when V3 is opened.

2. **Valve V2** has distinct deltas based on comparison:  
   - **EQUAL (B = C)**: `[0, -1, 0, +1]`  
     - *Evidence*: Step 1 (B=2, C=2 → B=1, D=3).  
   - **HIGH (B > C)**: `[0, -1, 0, -1]`  
     - *Evidence*: Step 7 (B=1, C=0 → B=0, D=3).  
   - **LOW (B < C)**: **Unresolved** (no data).  

3. **Valve V1** has inconsistent deltas for HIGH comparison:  
   - **Observed**: `[1, 0, -1, +1]` (Steps 2 and 3).  
   - **Conflict**: Step 5 shows `[1, 0, 0, 0]` (A increases by 1, others unchanged).  
   - *Possible Explanation*: Unobserved conditions (e.g., tank levels reaching zero) may suppress changes to C and D.  

**Unresolved Cases:**
- **V2 LOW (B < C)**: No data to determine delta.  
- **V1 LOW (A < B)**: No data, but HIGH comparison shows inconsistent behavior.  

**Key Observations:**
- **V3** operates predictably, always reducing D by 1.  
- **V2** and **V1** deltas depend on comparison, but **V1**'s behavior is inconsistent in the provided data.  
- **Tank level constraints** (e.g., zero floor) may alter expected deltas in edge cases.  

**Example Trajectory (H20):**  
- **V2 (EQUAL)**: `[0, -1, 0, +1]` (Step 1).  
- **V3 (LOW)**: `[0, 0, 0, -1]` (Step 4).  
- **V1 (HIGH)**: `[1, 0, -1, +1]` (Steps 2, 3).  

**Note:** The skill highlights observed rules and unresolved ambiguities, emphasizing the need for further data to validate all cases.
</trajectory_skill>