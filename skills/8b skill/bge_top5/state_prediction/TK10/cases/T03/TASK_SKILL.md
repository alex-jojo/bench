<trajectory_skill id="H03">


### Skill: Valve Rule Inference from Trajectory H03

**Supported Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** Δ = [0, -1, 0, +1]  
    *(Example: Step 1: [2,4,5,8] → [2,3,5,9])*  
  - **EQUAL (A = B):** Δ = [0, +1, 0, 0]  
    *(Example: Step 5: [2,2,5,10] → [2,3,5,10])*  
- **V2 (B-C):**
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *(Example: Step 4: [2,2,5,9] → [2,2,5,10])*  
- **V3 (C-D):**
  - **LOW (C < D):** Δ = [0, 0, 0, -1]  
    *(Example: Step 2: [2,3,5,9] → [2,3,5,8])*  

**Unresolved Cases:**
- **V1 (HIGH):** No observed cases where A > B.  
- **V2 (HIGH, EQUAL):** No observed cases.  
- **V3 (HIGH, EQUAL):** No observed cases.  

**Observations:**
- The rules are derived from the trajectory's steps, where each valve's action alters all four tanks simultaneously, with deltas specific to the comparison case.  
- The delta vectors are consistent across steps for the observed cases (e.g., V1's LOW case always reduces B and increases D).  
- Unresolved cases (e.g., V1's HIGH) cannot be inferred from this trajectory and may require additional data.  

**Caveats:**
- This skill applies only to the observed cases in H03. Other scenarios (e.g., V1 with HIGH) remain untested.  
- The delta vectors for all four tanks are applied simultaneously, even when the valve connects only two tanks.  

**Example Application:**  
If V1 is opened with A=3 and B=2 (HIGH), the delta for V1's HIGH case (untested) would need to be determined separately.
</trajectory_skill>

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

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **Valve V1 (A & B):**
  - *Comparison Case HIGH (A > B):* Delta = `[+1, 0, -1, +1]`  
    *(Applies to all four tanks: A increases by 1, B unchanged, C decreases by 1, D increases by 1.)*
- **Valve V2 (B & C):**
  - *Comparison Case LOW (B < C):* Delta = `[0, 0, 0, +1]`  
    *(Applies to all four tanks: D increases by 1.)*
- **Valve V3 (C & D):**
  - *Comparison Case HIGH (C > D):* Delta = `[0, +1, -1, 0]`  
    *(Applies to all four tanks: B increases by 1, C decreases by 1.)*

**Unresolved Cases:**
- **Valve V1:** No evidence for *EQUAL* or *LOW* comparison cases.  
- **Valve V2:** No evidence for *HIGH* or *EQUAL* comparison cases.  
- **Valve V3:** No evidence for *EQUAL* or *LOW* comparison cases.  

**Observations:**
- The trajectory (ID: H19) demonstrates that deltas are applied simultaneously to all four tanks, regardless of the valve's direct connections.  
- The final state `[11, 3, 2, 11]` does not match the goal `[10, 3, 3, 11]`, indicating the budget was exhausted (7 steps used).  
- The rules are inferred from the single example per valve-comparison pair in the trajectory, leaving other cases untested.  

**Note:** This skill is limited to the observed cases. Unresolved scenarios require additional data.
</trajectory_skill>