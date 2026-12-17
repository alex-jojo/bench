<trajectory_skill id="H01">


```markdown
# Skill: Valve Delta Rules for Tank Level Changes

## Supported Rules
1. **Valve V3**:
   - **EQUAL** (C == D): Δ = [1, 1, 0, -1]
   - **HIGH** (C > D): Δ = [0, 1, -1, 0]
   - **LOW** (C < D): *Unresolved* (no evidence in trajectory)

2. **Valve V2**:
   - **LOW** (B < C): Δ = [0, 0, 0, 1]
   - **EQUAL** (B == C): Δ = [0, -1, 0, 1]
   - **HIGH** (B > C): *Unresolved* (no evidence in trajectory)

3. **Valve V1**:
   - **HIGH** (A > B): Δ = [1, 0, -1, 1]
   - **EQUAL** (A == B): *Unresolved* (no evidence in trajectory)
   - **LOW** (A < B): *Unresolved* (no evidence in trajectory)

## Applicability
- Rules are derived from trajectory **H01** steps where valves V1, V2, V3 were opened with specific comparisons. Deltas apply to all four tanks simultaneously, with levels clamped to zero if negative.

## Unresolved Cases
- **V1** EQUAL/LOW, **V2** HIGH, and **V3** LOW comparisons lack observed examples. These could involve different delta vectors not captured in the provided data.
```
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules**  
The trajectory provides evidence for specific delta vectors per valve and comparison case. Rules are derived from observed steps:  

- **Valve V1**:  
  - **EQUAL** (A == B): Δ = [0, +1, 0, 0]  
    *Example*: Step 1 (A=7, B=7 → B increases by 1).  
  - **LOW** (A < B): Δ = [0, -1, 0, +1]  
    *Example*: Step 2 (A=7, B=8 → B decreases by 1, D increases by 1).  

- **Valve V2**:  
  - **HIGH** (B > C): Δ = [+1, -1, 0, -1]  
    *Example*: Step 6 (B=9, C=5 → A increases by 1, B decreases by 1, D decreases by 1).  

- **Valve V3**:  
  - **LOW** (C < D): Δ = [0, 0, 0, -1]  
    *Example*: Step 4 (C=5, D=6 → D decreases by 1).  
  - **EQUAL** (C == D): Δ = [+1, +1, 0, -1]  
    *Example*: Step 5 (C=5, D=5 → A and B increase by 1, D decreases by 1).  

**Unresolved Cases**  
- **Valve V1**: No evidence for **HIGH** (A > B) comparison.  
- **Valve V2**: No evidence for **EQUAL** (B == C) or **LOW** (B < C) comparisons.  
- **Valve V3**: No evidence for **HIGH** (C > D) comparison.  

**Applicability**  
These rules apply only to the observed comparison cases in the trajectory. Other scenarios (e.g., V1 with HIGH, V2 with EQUAL) remain untested and could have different delta vectors.  

**Key Takeaway**  
The trajectory confirms specific delta patterns for certain valves and comparisons but does not rule out alternative rules for unobserved cases. Future tasks must validate these rules against new data.
</trajectory_skill>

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

<trajectory_skill id="H04">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **Valve V1:**
  - **LOW (A < B):** `[0, -1, 0, +1]`  
    *Example:* Step 2 (A=4, B=6 → B decreases by 1, D increases by 1).
  - **HIGH (A > B):** `[1, 0, -1, +1]`  
    *Example:* Step 4 (A=5, B=4 → A increases by 1, C decreases by 1, D increases by 1).
- **Valve V2:**
  - **HIGH (B > C):** `[1, -1, 0, -1]`  
    *Example:* Step 3 (B=5, C=3 → A increases by 1, B decreases by 1, D decreases by 1).
- **Valve V3:**
  - **EQUAL (C = D):** `[1, 1, 0, -1]`  
    *Example:* Step 1 (C=3, D=3 → A and B increase by 1, D decreases by 1).

**Unresolved Cases:**
- **Valve V1:** No evidence for `EQUAL (A = B)`.
- **Valve V2:** No evidence for `LOW (B < C)` or `EQUAL (B = C)`.
- **Valve V3:** No evidence for `HIGH (C > D)` or `LOW (C < D)`.

**Observations:**
- The rules are derived from trajectory **H04**, where each step's delta aligns with the specified comparison cases.
- All deltas are applied simultaneously to all four tanks, even if the valve only connects two tanks (e.g., V3's delta affects A and B in Step 1, which is inconsistent with the valve's assignment but matches the observed outcome).
- The skill assumes the delta vector applies to all four tanks, regardless of the valve's connection. This may be a system-specific rule not explicitly stated in the problem. 

**Note:** This skill is limited to the observed cases in the provided trajectory. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **EQUAL** (A = B):  
    - **Delta:** `[0, +1, 0, 0]`  
    - *Example:* Trajectory H05, step 3 (A=9, B=9 → B increases by 1).  

- **Valve V2 (B and C):**  
  - **HIGH** (B > C):  
    - **Delta:** `[+1, -1, 0, -1]`  
    - *Example:* Trajectory H05, step 2 (B=10, C=6 → B decreases by 1, D decreases by 1; A increases by 1).  
  - **LOW** (B < C):  
    - *Unobserved case.*  
    - *Possible delta:* Not determined by this trajectory.  

- **Valve V3 (C and D):**  
  - **LOW** (C < D):  
    - **Delta:** `[0, 0, 0, -1]`  
    - *Example:* Trajectory H05, step 1 (C=6, D=10 → D decreases by 1).  
  - **HIGH** (C > D):  
    - *Unobserved case.*  
    - *Possible delta:* Not determined by this trajectory.  

**Observations:**
- The delta vectors for a valve depend on the **comparison case** (HIGH/EQUAL/LOW) and the **valve's connected tanks**.  
- For **V2 in HIGH**, the delta affects **all four tanks**, even though the valve connects only B and C. This suggests the delta is a fixed vector for the valve and comparison case, not limited to connected tanks.  
- **Unresolved cases:**  
  - V2 in LOW (B < C) and V3 in HIGH (C > D) are not observed.  
  - Other valves (V1 in LOW/HIGH) and V3 in HIGH are also untested.  

**Evidence Rules Out:**
- For V2 in HIGH, the delta **must** be `[+1, -1, 0, -1]` (as per H05, step 2).  
- For V3 in LOW, the delta **must** be `[0, 0, 0, -1]` (as per H05, step 1).  
- For V1 in EQUAL, the delta **must** be `[0, +1, 0, 0]` (as per H05, step 3).  

**Untested Possibilities:**
- Other comparison cases for the same valves (e.g., V2 in LOW, V3 in HIGH) may have different deltas, but this trajectory does not provide evidence.  
- The delta for V1 in HIGH or LOW is not determined.  

**Conclusion:**  
This trajectory establishes rules for specific valve-comparison pairs but leaves other cases unresolved. Future tasks must use the observed rules and account for unknown scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
- **V1 (A-B comparison):**
  - **LOW (A < B):** Δ = [0, -1, 0, +1]  
    *Example:* Initial [6,9,6,6] → After V1: [6,8,6,7] (A: 0, B: -1, D: +1).  
  - **EQUAL (A == B) and HIGH (A > B):** Unresolved (no observed cases).  

- **V2 (B-C comparison):**
  - **HIGH (B > C):** Δ = [+1, -1, 0, -1]  
    *Example:* Initial [6,8,6,6] → After V2: [7,7,6,5] (A: +1, B: -1, D: -1).  
  - **EQUAL (B == C) and LOW (B < C):** Unresolved (no observed cases).  

- **V3 (C-D comparison):**
  - **LOW (C < D):** Δ = [0, 0, 0, -1]  
    *Example:* Initial [6,8,6,7] → After V3: [6,8,6,6] (D: -1).  
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Example:* Initial [7,7,6,5] → After V3: [7,8,5,5] (B: +1, C: -1).  
  - **EQUAL (C == D):** Unresolved (no observed cases).  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves (A-B, B-C, C-D) lack observed examples.  
- **V1's HIGH** and **V2's LOW/EQUAL** cases are not tested in the trajectory.  

**Observations:**  
- The trajectory confirms that valve actions affect all four tanks simultaneously, with deltas tied to the comparison of their assigned tanks.  
- **V3's HIGH** case (C > D) shows a unique pattern where B increases and C decreases, suggesting a balancing mechanism.  
- **V2's HIGH** case (B > C) involves a non-zero delta for A and D, indicating cross-tank dependencies.  

**Limitations:**  
- The absence of EQUAL comparisons prevents generalization of rules for equality scenarios.  
- No evidence confirms whether deltas for non-connected tanks (e.g., D during V1 opening) are consistent across all valve comparisons.  

This skill applies to the given trajectory but cannot infer behavior for untested cases.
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

<trajectory_skill id="H08">


### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     - Δ = [ +1, 0, -1, +1 ]  
     - *Example:* Step 2 (A=5→6, B=3→3, C=4→3, D=7→8).  
   - **Untested cases (EQUAL/LOW):** No evidence in trajectory.

2. **V2 (B-C):**  
   - **EQUAL (B = C):**  
     - Δ = [ 0, -1, 0, +1 ]  
     - *Example:* Step 1 (B=4→3, D=6→7).  
   - **LOW (B < C):**  
     - Δ = [ 0, 0, 0, +1 ]  
     - *Example:* Step 7 (D=10→11).  
   - **Untested case (HIGH):** No evidence in trajectory.

3. **V3 (C-D):**  
   - **LOW (C < D):**  
     - Δ = [ 0, 0, 0, -1 ]  
     - *Example:* Step 4 (D=9→8).  
   - **Untested cases (HIGH/EQUAL):** No evidence in trajectory.

**Observations:**  
- All steps in trajectory H08 align with the derived rules.  
- **Unresolved cases:**  
  - V1's behavior when A < B (LOW).  
  - V2's behavior when B > C (HIGH).  
  - V3's behavior when C ≥ D (HIGH/EQUAL).  
  - These cases may require additional testing to confirm rules.  

**Conclusion:**  
The rules are validated for the observed cases. However, untested scenarios (e.g., V2 HIGH, V3 HIGH/EQUAL) could have alternative effects not captured here. The trajectory confirms the rules for V1-HIGH, V2-EQUAL/LOW, and V3-LOW.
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

<trajectory_skill id="H10">


### Skill: Valve Delta Rules from Trajectory H10  
**Supported Rules:**  
- **V3 (C-D)**:  
  - **EQUAL (C = D)**: Δ = [**+1**, **+1**, **0**, **-1**] (observed in step 1).  
  - **HIGH (C > D)**: Δ = [**0**, **+1**, **-1**, **0**] (observed in step 3).  
- **V2 (B-C)**:  
  - **HIGH (B > C)**: Δ = [**+1**, **-1**, **0**, **-1**] (observed in step 2).  
- **V1 (A-B)**:  
  - **HIGH (A < B)**: Δ = [**0**, **-1**, **0**, **+1**] (observed in step 4).  

**Unresolved Cases:**  
- **V3 (LOW C < D)**, **V2 (EQUAL/LOW B-C)**, and **V1 (EQUAL/LOW A-B)**: No evidence in trajectory H10.  
- **V2 (LOW B < C)** and **V1 (LOW A < B)**: Not tested.  

**Observations:**  
- The trajectory successfully reaches the goal [5,8,3,3] within the budget, confirming the validity of the observed delta vectors.  
- All changes apply simultaneously to all four tanks, even if the valve only connects two.  

**Note:** This skill applies only to the observed cases. Untested scenarios (e.g., V3 with LOW) could have different deltas, but the evidence does not rule them out.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):** Delta = [0, -1, 0, +1]  
     *Example:* Initial [3,8,3,3] → [3,7,3,4] (A remains, B decreases, D increases).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [1, -1, 0, -1]  
     *Example:* Initial [3,7,3,3] → [4,6,3,2] (A increases, B decreases, D decreases).

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):** Delta = [0, 0, 0, 0]  
     *Example:* Initial [3,7,3,3] → [3,7,3,3] (no change).  
   - **HIGH (C > D):** Delta = [0, +1, -1, 0]  
     *Example:* Initial [4,6,3,2] → [4,7,2,2] (B increases, C decreases).

**Unresolved Cases:**
- **Valve V1:**  
  - **HIGH (A > B)** and **EQUAL (A = B)**: No data provided to infer deltas.  
- **Valve V2:**  
  - **LOW (B < C)** and **EQUAL (B = C)**: No data provided.  
- **Valve V3:**  
  - **LOW (C < D)**: No data provided.  

**Observations:**
- The trajectory H11 demonstrates that opening valves can alter tank levels based on comparison cases, but not all cases are covered.  
- The reward of 0 indicates the goal [5,10,1,1] was not achieved, possibly due to budget or incorrect valve sequences.  

**Note:** This skill applies only to the observed cases. Unresolved scenarios require further data.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Rule Inference from Trajectory H12

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Δ = [0, -1, 0, +1]  
     *Example:* Step 4 (before [5,6,6,5], after [5,5,6,6]).  
   - **EQUAL (A = B):** Δ = [0, +1, 0, 0]  
     *Example:* Step 5 (before [5,5,6,6], after [5,6,6,6]).  
   - **HIGH (A > B):** *Unresolved* (no observed cases).

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** Δ = [0, -1, 0, +1]  
     *Example:* Step 1 (before [4,6,6,4], after [4,5,6,5]).  
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *Example:* Step 2 (before [4,5,6,5], after [4,5,6,6]).  
   - **HIGH (B > C):** *Unresolved* (no observed cases).

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Δ = [0, 0, 0, 0]  
     *Example:* Step 3 (before [5,6,6,5], after [5,6,6,5]).  
   - **LOW (C < D) and EQUAL (C = D):** *Unresolved* (no observed cases).

**Observations:**
- **D's behavior:** In multiple steps, opening V1 or V2 increases D by 1, suggesting an unexplained dependency. This may indicate an error in the problem setup or an unmodeled interaction between valves.
- **Untested cases:** All comparison cases for V3 and V1's HIGH are untested. The rules for V2's HIGH remain unresolved.
- **Goal failure:** The trajectory's reward of 0 indicates the goal [4,4,6,8] was not achieved within the budget, despite correct application of observed rules.

**Unresolved Possibilities:**
- The delta for D may depend on other factors (e.g., valve interactions or unmodeled rules).
- The absence of data for V3's LOW/EQUAL and V1's HIGH cases prevents generalization. 

**Applicability:** These rules apply only to the observed cases in trajectory H12. Future instances may require additional data to validate or refine the rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Rules and Observations from Trajectory H13

**Supported Rules:**
1. **Valve V2 (B and C):**  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[1, -1, 0, -1]`  
     - **Applicability:** Consistently applied in steps 2 and 4.  
     - **Example:**  
       - Step 2: `[13,8,1,4]` → `[14,7,1,3]` (B decreases by 1, D decreases by 1).  
       - Step 4: `[14,7,1,2]` → `[15,6,1,1]` (A increases by 1, B decreases by 1, D decreases by 1).  

2. **Valve V3 (C and D):**  
   - **Comparison Case: LOW (C < D)**  
     - **Delta Vector:** `[0, 0, 0, -1]`  
     - **Applicability:** Applied in step 3.  
     - **Example:**  
       - Step 3: `[14,7,1,3]` → `[14,7,1,2]` (D decreases by 1).  

**Unresolved Cases:**  
- **Valve V1 (A and B):**  
  - **Comparison Case: HIGH (A > B)**  
    - **Delta Vector Variability:**  
      - Step 1: `[1, 0, -1, 1]` (A increases by 1, C decreases by 1, D increases by 1).  
      - Step 5: `[1, 0, 0, 0]` (A increases by 1, others unchanged).  
      - Step 6: `[1, 0, 0, 1]` (A increases by 1, D increases by 1).  
    - **Conclusion:** Inconsistent deltas suggest missing rules or context-dependent behavior. Further data is needed to generalize.  

**Observations:**  
- Trajectory H13 confirms rules for V2 and V3 but highlights ambiguity in V1's behavior.  
- The delta for V1 in HIGH cases may depend on additional factors (e.g., tank states beyond the connected pair).  

**Untested Possibilities:**  
- Could V1's delta depend on the state of tanks C or D?  
- Might the delta for V1 vary based on the budget or steps taken?  

**Note:** This skill applies to V2 and V3 with confidence but requires further validation for V1.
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

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **LOW (C < D):** Delta vector `[0, 0, 0, -1]` (only D decreases by 1).
   - *Example:* Trajectory H17, Step 1: C=7, D=10 → D becomes 9.

2. **Valve V1 (A & B):**
   - **LOW (A < B):** Delta vector `[0, -1, 0, 0]` (only B decreases by 1).
   - *Example:* Trajectory H17, Step 3: A=8, B=10 → B becomes 9.

3. **Valve V2 (B & C):**
   - **HIGH (B > C):** Delta vector `[1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1).
   - *Example:* Trajectory H17, Step 4: B=9, C=7 → A=9, B=8, D=8.

**Unresolved Cases:**
- **Valve V3:** No evidence for `EQUAL (C == D)` or `HIGH (C > D)` cases.
- **Valve V1:** No evidence for `EQUAL (A == B)` or `HIGH (A > B)` cases.
- **Valve V2:** No evidence for `EQUAL (B == C)` or `LOW (B < C)` cases.

**Applicability:**  
These rules apply only to the observed comparison cases in the trajectory. Other scenarios remain untested and require additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta vector `[0, -1, 0, +1]` (observed in steps 2 and 5).
- **V2 (B and C):**
  - **EQUAL (B = C):** Delta vector `[0, -1, 0, +1]` (observed in steps 1 and 6).
- **V3 (C and D):**
  - **HIGH (C > D):** Delta vector `[0, +1, -1, 0]` (observed in step 3).
  - **EQUAL (C = D):** Delta vector `[1, 1, 0, -1]` (observed in step 4).

**Unresolved Cases:**
- **V1 (A and B):** No data for **HIGH (A > B)** or **EQUAL (A = B)**.
- **V2 (B and C):** No data for **LOW (B < C)** or **HIGH (B > C)**.
- **V3 (C and D):** No data for **LOW (C < D)**.

**Observations:**
- The trajectory confirms that opening a valve applies a delta vector to **all four tanks**, not just the connected ones. For example, V2's EQUAL case affects **D** (+1), and V3's EQUAL case affects **A** and **B** (+1 each).
- The delta vectors are consistent across multiple steps for the same valve and comparison case (e.g., V2's EQUAL case in steps 1 and 6).
- The reward of 0 indicates the task failed within the budget, but the rules are validated by the observed state transitions.

**Untested Possibilities:**
- The rules for **V1 HIGH**, **V2 LOW/HIGH**, and **V3 LOW** remain untested. These cases could have different delta vectors not inferred from the given trajectory.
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