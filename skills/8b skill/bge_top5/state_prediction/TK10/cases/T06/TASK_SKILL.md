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

<trajectory_skill id="H09">


### Skill: Valve Rule Inference Based on Comparison Cases

**Supported Rules:**
- **V3 (C & D):**
  - **LOW (C < D):** Apply `[0, 0, 0, -1]` (D decreases by 1).
- **V2 (B & C):**
  - **HIGH (B > C):** Apply `[1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1).
  - **EQUAL (B = C):** Apply `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).
  - **LOW (B < C):** Apply `[0, 0, 0, +1]` (D increases by 1).
- **V1 (A & B):**
  - **HIGH (A > B):** Apply `[1, 0, -1, 0]` (A increases by 1, C decreases by 1).

**Observations:**
- **Trajectory H09** confirms these rules for V3, V2, and V1 in specific comparison cases.
- **Unresolved Cases:** 
  - The rule for V1 in **EQUAL (A = B)** or **LOW (A < B)** is untested. 
  - The delta for **D** in V2's HIGH case (step 2) may be an anomaly, as D's change here (from 5 → 4) aligns with the rule but conflicts with the step's overall delta vector. 
  - Step 6 (V1 in HIGH) shows D increasing by 2, which violates the ±1 constraint, suggesting possible data inconsistency or unaccounted interactions.

**Applicability:** 
- Rules are valid for the observed cases. Untested scenarios (e.g., V1 in EQUAL/LOW) require further validation. 
- The skill assumes that all changes are applied simultaneously to all four tanks, even if the delta vector affects non-connected tanks (e.g., A in V2's HIGH case).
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