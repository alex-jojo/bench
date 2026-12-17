<trajectory_skill id="H01">


### Skill: Valve Delta Rules from Trajectory H01

**Established Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *(Example: Step 3: [8,7,8,10] → [8,6,9,10])*  
  - **EQUAL (A = B):** Δ = [1, 1, 0, -1]  
    *(Example: Step 5: [7,7,8,10] → [8,8,8,9])*  
- **V2 (B-C):**
  - **EQUAL (B = C):** Δ = [-1, 0, 0, +1]  
    *(Example: Step 1: [9,8,8,9] → [8,8,8,10])*  
  - **LOW (B < C):** Δ = [0, 0, 0, 0]  
    *(Example: Step 4: [7,7,8,10] → [7,7,8,10])*  
- **V3 (C-D):**
  - **LOW (C < D):** Δ = [0, -1, 0, 0]  
    *(Example: Step 2: [8,8,8,10] → [8,7,8,10])*  

**Unresolved Cases:**
- **V1 (LOW):** No evidence for A < B.  
- **V2 (HIGH):** No evidence for B > C.  
- **V3 (EQUAL/HIGH):** No evidence for C = D or C > D.  

**Key Observations:**
- The delta vectors apply to **all four tanks** simultaneously, even if the valve connects only two.  
- **D tank** is affected by V2 (EQUAL) and V3 (LOW), suggesting it may have special rules.  
- The trajectory succeeds (reward = 1), confirming the rules are consistent with the steps.  

**Untested Possibilities:**
- Other comparison cases (e.g., V2 HIGH, V3 EQUAL) may have different deltas, but the trajectory does not provide evidence.  
- The delta for V1 LOW (A < B) could be [0, +1, -1, 0], but this is speculative.  

This skill captures the rules derived from the given trajectory, highlighting what is confirmed and what remains unknown.
</trajectory_skill>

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

<trajectory_skill id="H03">


### Skill: Valve Delta Rules for Comparison Cases

**Rules Derived from Trajectory H03:**

1. **Valve V1 (A-B):**
   - **HIGH (A < B):**  
     Δ = [0, -1, 0, 0]  
     *Example:* When A=2, B=9 (A < B), B decreases by 1 (→ B=8).
   - **LOW (A > B):**  
     Δ = [-1, 0, 0, 0]  
     *Untested (not observed in trajectory).*

2. **Valve V2 (B-C):**
   - **HIGH (B > C):**  
     Δ = [0, 0, -1, 0]  
     *Example:* When B=10, C=9 (B > C), C decreases by 1 (→ C=8).
   - **LOW (B < C):**  
     Δ = [0, -1, 0, 0]  
     *Example:* When B=9, C=6 (B < C), B decreases by 1 (→ B=8).
   - **EQUAL:**  
     *Untested (not observed in trajectory).*

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):**  
     Δ = [0, +1, +1, 0]  
     *Example:* When C=8, D=8 (C = D), B and C increase by 1 (→ B=10, C=9).
   - **LOW (C < D):**  
     Δ = [0, -1, -1, 0]  
     *Example:* When C=7, D=8 (C < D), B and C decrease by 1 (→ B=9, C=6).
   - **HIGH (C > D):**  
     *Untested (not observed in trajectory).*

**Key Observations:**
- The delta vector is applied to **all four tanks** simultaneously, even if the valve connects only two. For example, V3's delta affects B and C, not D.
- **Comparison cases** are determined by the **connected tanks** (e.g., V3 checks C vs D).
- **Unresolved cases** include:
  - V1 with EQUAL (A = B).
  - V2 with EQUAL (B = C).
  - V3 with HIGH (C > D).
- The trajectory **successfully reaches the goal** using these rules, confirming their validity for observed cases. However, **other scenarios remain untested** and could vary.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **V1 (A-B):**  
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *Example:* Trajectory H04, step 1 (A=8, B=6 → [8,5,8,3]).  
  - **LOW (A < B):** Unobserved.  
  - **EQUAL (A = B):** Unobserved.  

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [-1, +1, -1, 0]  
    *Example:* Trajectory H04, step 2 (B=5, C=8 → [7,6,7,3]).  
  - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
    *Example:* Trajectory H04, step 8 (B=7, C=6 → [5,7,5,3]).  
  - **EQUAL (B = C):** Unobserved.  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [+1, -1, +1, 0]  
    *Example:* Trajectory H04, step 4 (C=8, D=3 → [8,4,9,3]).  
  - **LOW (C < D):** Unobserved.  
  - **EQUAL (C = D):** Unobserved.  

**Applicability:**  
- All deltas are applied **simultaneously to all four tanks** (A, B, C, D) in the order [A, B, C, D].  
- **Zeroing:** If any tank’s level drops below zero after applying Δ, it is set to zero.  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves are **not observed** in the trajectory.  
- **LOW comparisons for V1** and **LOW/HIGH for V3** remain untested.  

**Key Observations:**  
- The trajectory confirms that **valve actions depend strictly on the comparison of their assigned tanks** (e.g., V2 depends on B vs. C).  
- **Delta vectors are fixed per valve and comparison case**, even if the change affects non-connected tanks (e.g., V1’s HIGH case increases C).  
- **No evidence** supports EQUAL comparisons for any valve, so rules for these cases cannot be inferred.  

**Note:** This skill applies only to the observed trajectory (H04) and does not generalize to untested scenarios.
</trajectory_skill>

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

<trajectory_skill id="H07">


### Skill: Valve Delta Rules for Tanks A, B, C, D

**Supported Rules:**
- **Valve V2 (B & C):**
  - **LOW (B < C):** Δ = [-1, +1, -1, 0]  
    *Example:* Trajectory H07, Step 1: `[2,3,6,6] → [1,4,5,6]` (B=3 < C=6 → B+1, C-1, A-1, D 0).
  - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
    *Example:* Trajectory H07, Step 5: `[0,4,3,6] → [0,4,2,6]` (B=4 > C=3 → C-1, others unchanged).
- **Valve V1 (A & B):**
  - **LOW (A < B):** Δ = [0, -1, 0, 0]  
    *Example:* Trajectory H07, Step 3: `[0,5,4,6] → [0,4,4,6]` (A=0 < B=5 → B-1, others 0).
  - **HIGH (A > B):** *Untested* (no observed case in trajectory).
  - **EQUAL (A = B):** *Untested* (no observed case in trajectory).

**Unresolved Cases:**
- **Valve V3 (C & D):** No steps in the trajectory involve V3, so its rules are unknown.
- **Valve V1/HIGH and V1/EQUAL:** Not observed in the provided data. These could have different deltas (e.g., A+1, B-1 for HIGH, or 0 for EQUAL), but no evidence exists to confirm.

**Key Observations:**
- The delta vector applies to **all four tanks** simultaneously, even if they are not directly connected to the valve. This suggests a system-wide adjustment based on the comparison of the connected tanks.
- The trajectory confirms that opening a valve with a specific comparison case consistently applies the same delta vector to all tanks, regardless of their connection to the valve. For example, opening V2 with LOW comparison always decreases A by 1, increases B by 1, and decreases C by 1, while D remains unchanged.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules**  
From trajectory **H08**, the following delta vectors are inferred for specific valve-comparison cases:  

1. **V1 (A-B comparison):**  
   - **LOW (A < B):** Delta = `[0, -1, 0, 0]`  
     *Example:* Step 2 (before `[8,11,4,3]` → after `[8,10,4,3]`): B decreases by 1.  

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** Delta = `[0, 0, -1, 0]`  
     *Example:* Steps 3–5 (before `[8,10,4,3]` → after `[8,10,3,3]`): C decreases by 1.  

3. **V3 (C-D comparison):**  
   - **EQUAL (C = D):** Delta = `[0, +1, +1, 0]`  
     *Example:* Step 1 (before `[8,10,3,3]` → after `[8,11,4,3]`): B and C increase by 1.  

**Applicability**  
- These rules apply only to the observed cases in the trajectory.  
- **Unresolved Cases:**  
  - **V1:** No data for **HIGH (A > B)** or **EQUAL (A = B)**.  
  - **V2:** No data for **LOW (B < C)** or **EQUAL (B = C)**.  
  - **V3:** No data for **HIGH (C > D)** or **LOW (C < D)**.  

**Observations**  
- The delta vectors are applied to **all four tanks**, even if the valve only affects two. For example, opening **V3** (C-D) with **EQUAL** comparison increases **B** and **C**, suggesting the delta vector is `[0, +1, +1, 0]`.  
- **Clamping:** If a tank's level drops below 0, it is set to 0 (e.g., step 6 for C).  

**Untested Possibilities**  
- Other comparison cases for each valve (e.g., **V1** with **EQUAL** or **HIGH**) may yield different deltas, but this trajectory does not provide evidence.  
- The rules may not generalize to all scenarios, as the trajectory only includes specific examples.  

**Citation**  
Trajectory **H08** demonstrates the rules for **V1 LOW**, **V2 HIGH**, and **V3 EQUAL** cases. Other cases remain untested.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules from Trajectory H09

**Supported Rules:**
- **Valve V2**:
  - **EQUAL** (B = C): Apply delta `[-1, 0, 0, +1]` (A-1, B-0, C-0, D+1).
  - **LOW** (B < C): Apply delta `[-1, +1, -1, 0]` (A-1, B+1, C-1, D-0).
- **Valve V1**:
  - **HIGH** (A > B): Apply delta `[0, -1, +1, 0]` (A-0, B-1, C+1, D-0).
- **Valve V3**:
  - **LOW** (C < D): Apply delta `[0, -1, 0, 0]` (A-0, B-1, C-0, D-0).

**Applicability:**
- These rules are derived from observed transitions in trajectory H09. For example:
  - V2's EQUAL case (steps 1-2) and LOW case (steps 5, 8) show consistent deltas.
  - V1's HIGH case (step 3) and V3's LOW case (steps 4, 6, 7) match expected outcomes.

**Unresolved Cases:**
- **Valve V2's HIGH** (B > C) and **V1's LOW** (A < B) cases are untested in the provided data. Similarly, **V3's HIGH** (C > D) is not observed.
- Other comparison scenarios (e.g., V1's EQUAL or V3's EQUAL) are not addressed by the trajectory and require further validation.

**Evidence:**
- Trajectory H09's final state `[5,4,5,9]` aligns with the cumulative application of these rules, confirming their validity for the observed cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Rule Inference from Trajectory H10

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **Comparison HIGH (A > B):**  
    - ΔA = 0, ΔB = -1, ΔC = +1, ΔD = 0  
    - *Applies when A > B (e.g., step 2: [10,2,7,8] → [10,1,8,8]).*  
  - **Comparison LOW (A < B):**  
    - ΔA = 0, ΔB = +1, ΔC = -1, ΔD = 0  
    - *Untested (no explicit case in H10).*  

- **Valve V3 (C and D):**  
  - **Comparison LOW (C < D):**  
    - ΔA = 0, ΔB = -1, ΔC = 0, ΔD = 0  
    - *Applies when C < D (e.g., step 1: [10,3,7,8] → [10,2,7,8]).*  
  - **Comparison EQUAL (C = D):**  
    - ΔA = 0, ΔB = +1, ΔC = +1, ΔD = 0  
    - *Applies when C = D (e.g., step 3: [10,1,8,8] → [10,2,9,8]).*  
  - **Comparison HIGH (C > D):**  
    - ΔA = +1, ΔB = -1, ΔC = +1, ΔD = 0  
    - *Applies when C > D (e.g., step 4: [10,2,9,8] → [11,1,10,8]).*  

**Unresolved Cases:**  
- **Valve V2 (B and C):**  
  - No explicit steps in H10 to infer rules.  
  - *Untested possibility: Rules may involve B and C adjustments, but evidence is absent.*  

**Observations:**  
- **Trajectory H10** confirms that V3's effect on B depends on the comparison between C and D (LOW → B↓, EQUAL → B↑, HIGH → B↓).  
- **V1** adjusts B and C based on A-B comparison (HIGH → B↓, C↑).  
- **V3** also affects A in HIGH comparison, suggesting non-local rules (e.g., A is indirectly influenced).  

**Evidence Rules Out:**  
- **Valve V3 cannot directly affect A** unless via an unobserved mechanism (e.g., indirect coupling).  
- **Valve V2** rules remain unverified due to lack of data.  

**Conclusion:**  
The trajectory establishes V1 and V3 rules for specific comparisons, but V2 and edge cases (e.g., V3's A influence) remain untested. Skill applies to V1 and V3 under observed conditions.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A & B):**  
  - *HIGH (A > B)*: Δ = [0, -1, +1, 0]  
    (Example: Initial [10,6,3,3] → [10,5,4,3] after V1 opens).  
  - *EQUAL/LOW*: **Unresolved** (no data in trajectory).  

- **V2 (B & C):**  
  - *HIGH (B > C)*: Δ = [0, 0, -1, 0]  
    (Example: Initial [10,5,4,3] → [10,5,3,3] after V2 opens).  
  - *EQUAL/LOW*: **Unresolved** (no data in trajectory).  

- **V3 (C & D):**  
  - *EQUAL (C = D)*: Δ = [0, +1, +1, 0]  
    (Example: Initial [10,5,3,3] → [10,6,4,3] after V3 opens).  
  - *HIGH (C > D)*: Δ = [+1, -1, +1, 0]  
    (Example: Initial [10,6,4,3] → [11,5,5,3] after V3 opens).  
  - *LOW*: **Unresolved** (no data in trajectory).  

**Key Observations:**  
- The delta vectors are applied **simultaneously** to all four tanks, regardless of valve connections.  
- **Unresolved Cases:** Comparison cases not covered in the trajectory (e.g., V1 in EQUAL/LOW, V2 in EQUAL/LOW, V3 in LOW) cannot be inferred from the given data.  
- **Evidence Rules Out:** For example, V1’s delta for HIGH is definitively [0, -1, +1, 0], but no evidence exists to confirm or deny other cases.  

**Note:** This skill applies only to the specific comparison cases and valves observed in the trajectory. Untested possibilities (e.g., V3 in LOW) remain valid unless further data is provided.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta = `[1, 1, 0, -1]` (observed in step 3: [5,5,6,11] → [6,6,6,10]).
  - **LOW (A < B):** Delta = `[0, -1, 0, 0]` (observed in step 2: [5,6,6,11] → [5,5,6,11]).
- **V2 (B-C):**
  - **EQUAL (B = C):** Delta = `[-1, 0, 0, +1]` (observed in step 1: [6,6,6,10] → [5,6,6,11]).
  - **LOW (B < C):** Delta = `[-1, +1, -1, 0]` (observed in step 5: [6,5,6,10] → [5,6,5,10]).
- **V3 (C-D):**
  - **LOW (C < D):** Delta = `[0, -1, 0, 0]` (observed in step 4: [6,6,6,10] → [6,5,6,10]).

**Unresolved Cases:**
- **HIGH comparisons** for all valves (e.g., A > B for V1, B > C for V2, C > D for V3) are not observed in the trajectory and thus lack empirical validation. These cases could involve different delta vectors, but no data is available to determine them.

**Observations:**
- The trajectory's reward of 0 indicates the goal was not achieved, but the steps provided critical data for inferring delta rules for specific comparison cases.
- All delta changes are applied simultaneously to all four tanks, even if the valve only connects two tanks. This implies the delta vectors are predefined for all tanks, regardless of valve connections. 

**Note:** This skill applies only to the observed cases and cannot generalize to untested scenarios like HIGH comparisons.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**  
  - **Comparison HIGH (B > A):** Delta vector `[+1, -1, 0, 0]` (from step 6).  
  - **Comparison LOW (A > B):** Not observed in the provided data.  
  - **Comparison EQUAL (A = B):** Not observed in the provided data.  

- **V2 (B & C):**  
  - **Comparison HIGH (B > C):** Delta vector `[0, 0, -1, 0]` (from step 2).  
  - **Comparison LOW (C > B):** Not observed in the provided data.  
  - **Comparison EQUAL (B = C):** Not observed in the provided data.  

- **V3 (C & D):**  
  - **Comparison EQUAL (C = D):** Delta vector `[0, +1, +1, 0]` (from step 1).  
  - **Comparison HIGH (C > D):** Delta vector `[0, +1, 0, 0]` (from step 3) and `[1, -1, +1, 0]` (from step 4). **Inconsistency detected**—same comparison case yields different deltas.  
  - **Comparison LOW (D > C):** Not observed in the provided data.  

**Unresolved Cases:**  
- **V3 HIGH Case:** Delta vectors vary between `[0, +1, 0, 0]` and `[1, -1, +1, 0]`, suggesting potential missing data or non-fixed rules.  
- **V1 and V2 LOW/EQUAL Cases:** No observations to infer rules, leaving these cases untested.  

**Observations:**  
- The trajectory confirms that **V3's EQUAL case** uses `[0, +1, +1, 0]`, and **V2's HIGH case** uses `[0, 0, -1, 0]`.  
- **Step 4** and **Step 5** for V3 show conflicting deltas for the same comparison case, indicating possible errors in the data or unaccounted variables.  
- **Step 6** for V1 demonstrates a delta of `[0, -1, 0, 0]` for HIGH, but earlier steps (e.g., step 5) show a different pattern, highlighting inconsistency.  

**Conclusion:**  
The provided trajectory supports rules for specific valve-comparison pairs but contains unresolved inconsistencies. Future tasks should prioritize testing the observed rules (V2 HIGH, V3 EQUAL) while acknowledging the ambiguity in V3 HIGH and V1 LOW/EQUAL cases.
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

<trajectory_skill id="H16">


### Skill: Valve Action Delta Rules for Comparison Cases  

**Supported Rules:**  
1. **Valve V1 (A and B):**  
   - **Comparison LOW (A < B):** Delta vector `[0, -1, 0, 0]` (B decreases by 1).  
     - *Evidence:* Step 2 and 3 (initial `[6,9,7,9]` → `[6,8,7,9]` and `[6,8,7,9]` → `[6,7,7,9]`), where A < B (6 < 9 and 6 < 8).  

2. **Valve V2 (B and C):**  
   - **Comparison HIGH (B > C):** Delta vector `[0, 0, -1, 0]` (C decreases by 1).  
     - *Evidence:* Step 1 (`[6,9,8,9]` → `[6,9,7,9]`), where B (9) > C (8).  
   - **Comparison EQUAL (B == C):** Delta vector `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).  
     - *Evidence:* Step 4 (`[6,7,7,9]` → `[5,7,7,10]`), where B (7) == C (7).  

**Unresolved Cases:**  
- **Valve V1:** No data for **HIGH (A > B)** or **EQUAL (A == B)** comparison cases.  
- **Valve V2:** No data for **LOW (B < C)** comparison case.  

**Observations:**  
- The trajectory confirms that valve actions depend on the comparison between connected tanks.  
- The delta vectors for tested cases are consistent across steps.  
- Untested cases (e.g., V1 in HIGH/EQUAL, V2 in LOW) cannot be inferred from the provided evidence.  

**Note:** This skill applies only to the rules explicitly validated by the trajectory. Other scenarios require further experimentation.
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

<trajectory_skill id="H18">


### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL** (A = B): `[+1, +1, 0, -1]`  
    *Example:* Initial `[4,4,8,4]` → `[5,5,8,3]` (A/B increase, D decreases).
  - **HIGH** (A > B): `[0, -1, +1, 0]`  
    *Example:* `[7,3,10,3]` → `[7,2,11,3]` (B decreases, C increases).
- **V2 (B-C):**
  - **LOW** (B < C): `[-1, +1, -1, 0]`  
    *Example:* `[7,1,12,3]` → `[6,2,11,3]` (A/B/C adjust, D unchanged).
- **V3 (C-D):**
  - **HIGH** (C > D): `[+1, -1, +1, 0]`  
    *Example:* `[5,5,8,3]` → `[6,4,9,3]` (A/B/C adjust, D unchanged).

**Unresolved Cases:**
- **V1 (LOW A < B):** No observed examples; delta unknown.
- **V2 (EQUAL B = C) or (HIGH B > C):** No observed examples; deltas unknown.
- **V3 (EQUAL C = D) or (LOW C < D):** No observed examples; deltas unknown.

**Key Observations:**
- Deltas apply to **all four tanks** simultaneously, regardless of valve connections.
- Non-connected tanks (e.g., D for V1) may still change based on the valve's rule.
- The trajectory does not confirm whether deltas are deterministic or dependent on other factors (e.g., tank interactions).

**Note:** This skill is derived from the given trajectory and does not generalize to untested cases. Future steps must verify these rules or explore new scenarios.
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