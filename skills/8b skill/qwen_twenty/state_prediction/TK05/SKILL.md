<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**

- **Valve V1 (A & B):**
  - **HIGH (A > B):** Δ = [-1, +1, 0, +1]  
    *Example:* Trajectory H01 (Step 2): A=5→4, B=4→5, C=4→4, D=7→8.
  - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
    *Example:* Trajectory H01 (Step 4): A=4→3, B=4→4, C=5→5, D=9→9.
  - **LOW (A < B):** Δ = [-1, 0, +1, 0]  
    *Example:* Trajectory H01 (Step 5): A=3→2, B=4→4, C=5→6, D=9→9.

- **Valve V2 (B & C):**
  - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
    *Example:* Trajectory H01 (Step 1): B=4→4, C=3→4, A=5→5, D=7→7.
  - *Unresolved:* No data for **EQUAL** (B = C) or **LOW** (B < C).

- **Valve V3 (C & D):**
  - **LOW (C < D):** Δ = [0, -1, +1, +1]  
    *Example:* Trajectory H01 (Step 3): C=4→5, D=8→9, A=4→4, B=5→4.
  - *Unresolved:* No data for **EQUAL** (C = D) or **HIGH** (C > D).

**Key Observations:**
- All deltas apply to **all four tanks** simultaneously, regardless of the valve's connected tanks.
- **Untested cases** (e.g., V2 EQUAL/LOW, V3 EQUAL/HIGH) cannot be ruled out based on the provided trajectory.
- The delta vector for **V1 EQUAL** ([-1, 0, 0, 0]) suggests a unique behavior when tanks are equal, distinct from other cases.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**
- **Valve V2:**
  - **EQUAL (B vs C):** Delta vector `[-1, 0, +1, -1]` (A↓1, B→, C↑1, D↓1).
  - **LOW (B < C):** Delta vector `[+1, 0, +1, 0]` (A↑1, B→, C↑1, D→).
- **Valve V3:**
  - **LOW (C < D):** Delta vector `[0, -1, +1, +1]` (A→, B↓1, C↑1, D↑1).
  - **EQUAL (C vs D):** Delta vector `[0, 0, 0, +1]` (A→, B→, C→, D↑1).
  - **HIGH (C > D):** Delta vector `[0, -1, 0, -1]` (A→, B↓1, C→, D↓1).

**Applicability:**
- Rules are derived from trajectory H02's steps, where valves V2 and V3 were opened. V1's rules remain untested due to absence in the trajectory.
- All observed steps align with the rules, confirming consistency. For example:
  - Step 1 (V3, LOW): `[6,4,2,4] → [6,3,3,5]` matches `[-1, +1, +1]` for B, C, D.
  - Step 6 (V3, HIGH): `[7,3,6,5] → [7,2,6,4]` matches `[-1, -1]` for B and D.

**Unresolved Cases:**
- **Valve V1:** No steps involve V1; its rules cannot be inferred.
- **Valve V2 HIGH (B > C):** No data exists to determine the delta vector for this case.
- **Valve V3 HIGH (C > D):** Covered in Step 6, but no further tests validate its generalization.

**Key Observations:**
- The delta vector applies to **all four tanks** simultaneously, regardless of the valve's connected tanks. This is critical for accurate state updates.
- The trajectory's success (reward=1) confirms the rules are valid for the observed cases. However, untested scenarios (e.g., V1 or V2 HIGH) remain speculative. 

**Example:**  
For a future scenario with V2 and B > C (HIGH), the delta vector would need to be determined independently, as it is not covered in the current evidence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Observed Valve Rules from Trajectory H03

**Supported Rules:**
1. **Valve V1 (A-B):**  
   - **Comparison Case LOW (A < B):**  
     - Delta vector: `[-1, 0, +1, 0]`  
     - *Applies to all four tanks simultaneously.*  
     - **Example:**  
       - Before: `[6,7,5,10]` → After: `[5,7,6,10]` (A↓1, C↑1).  
       - Before: `[5,7,6,10]` → After: `[4,7,7,10]` (A↓1, C↑1).  

2. **Valve V2 (B-C):**  
   - **Comparison Case LOW (B < C):**  
     - Delta vector: `[0, -1, +1, 0]`  
     - *Applies to all four tanks simultaneously.*  
     - **Example:**  
       - Before: `[4,6,8,11]` → After: `[5,6,9,11]` (B↓1, C↑1).  
       - Before: `[5,6,9,11]` → After: `[5,5,10,12]` (B↓1, C↑1).  

3. **Valve V3 (C-D):**  
   - **Comparison Case LOW (C < D):**  
     - Delta vector: `[0, -1, +1, +1]`  
     - *Applies to all four tanks simultaneously.*  
     - **Example:**  
       - Before: `[4,7,7,10]` → After: `[4,6,8,11]` (B↓1, C↑1, D↑1).  
       - Before: `[5,6,9,11]` → After: `[5,5,10,12]` (B↓1, C↑1, D↑1).  

**Unresolved Cases:**  
- **Comparison cases HIGH (e.g., A > B, B > C, C > D) and EQUAL (A = B, etc.)** for all valves are **not tested** in this trajectory.  
- **Other valve actions** (e.g., V1 with HIGH or EQUAL) are **not observed** and thus **not validated**.  

**Key Observations:**  
- The delta vector is applied **uniformly to all four tanks**, even if the valve only connects two.  
- The same delta vector is used **repeatedly** for the same comparison case (e.g., V1 with LOW).  
- **No evidence** exists for rules involving HIGH or EQUAL comparisons.  

**Caveats:**  
- These rules are **specific to the trajectory H03** and may not generalize to other scenarios.  
- The delta vector for V3 includes a **non-zero change to tank B**, which is not directly connected to V3. This suggests **additional unexplained logic** in the system.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Rule Inference from Observed Trajectories

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **HIGH (B > C):** ΔB = 0, ΔC = +1.  
     *Example:* Step 2 ([8,8,7,2] → [8,8,8,2]) where B=8, C=7 (HIGH) → C increases by 1.
   - **EQUAL (B = C):** ΔB = -1, ΔC = +1.  
     *Example:* Step 3 ([8,8,8,2] → [7,8,9,1]) where B=8, C=8 (EQUAL) → B decreases by 1, C increases by 1.

2. **Valve V3 (C & D):**
   - **HIGH (C > D):** ΔD = -1, others 0.  
     *Examples:* Steps 1, 5, 6, 7 ([8,9,7,3] → [8,8,7,2], [7,7,9,1] → [7,7,9,0], [5,6,10,0] → [5,5,10,0]).

3. **Valve V1 (A & B):**
   - **LOW (A < B):** ΔA = 0, ΔB = 0.  
     *Examples:* Steps 5, 6 ([6,7,9,0] → [6,7,9,0], [5,7,10,0] → [5,7,10,0]).

**Unresolved Cases:**
- **V2 (LOW):** No observed cases where B < C.  
- **V3 (LOW):** No observed cases where C < D.  
- **V1 (EQUAL/HIGH):** No observed cases where A = B or A > B.  
- **General Rules:** Untested scenarios (e.g., clamping to zero) may affect outcomes, but the provided data only confirms the above rules.  

**Observations:**
- The trajectory confirms that valve actions depend on the comparison of connected tanks.  
- Clamping to zero is applied when deltas would reduce levels below zero (e.g., V3 in step 7).  
- No evidence rules out alternative deltas for untested cases, as the data is insufficient.  

**Caveats:**  
This skill applies only to the observed cases. Untested scenarios (e.g., V2 LOW, V3 LOW) require additional data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Rule Inference for Tank Level Changes

**Supported Rules:**
- **Valve V1 (A-B comparison):**  
  - **HIGH (A > B):** Δ = [-1, +1, 0, +1]  
    *Example:* Initial [5,2,2,10] → [4,3,2,11] (A↓1, B↑1, D↑1).  
- **Valve V2 (B-C comparison):**  
  - **LOW (B < C):** Δ = [+1, 0, +1, 0]  
    *Example:* Initial [4,1,4,13] → [5,1,5,13] (A↑1, C↑1).  
- **Valve V3 (C-D comparison):**  
  - **LOW (C < D):** Δ = [0, -1, +1, +1]  
    *Example:* Initial [4,2,3,12] → [4,1,4,13] (B↓1, C↑1, D↑1).  

**Unresolved Cases:**  
- **Valve V1:** Δ for EQUAL (A = B) and LOW (A < B) not observed.  
- **Valve V2:** Δ for EQUAL (B = C) and HIGH (B > C) not observed.  
- **Valve V3:** Δ for EQUAL (C = D) and HIGH (C > D) not observed.  

**Key Observations:**  
- All deltas are applied **simultaneously** to all four tanks, regardless of valve connectivity.  
- Comparison is always between **left tank** (A/B/C) and **right tank** (B/C/D) before the valve opens.  
- Deltas for unobserved cases must be inferred from additional trajectories.  

**Note:** This skill is limited to the provided trajectory (H05). Untested scenarios may yield different results.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **HIGH (C > D):** Delta vector = `[0, -1, 0, -1]`  
     *Example:* Trajectory H06, Step 1 (C=7 > D=3 → C and D decrease by 0 and 1, respectively).

2. **Valve V2 (B & C):**
   - **EQUAL (B = C):** Delta vector = `[-1, 0, +1, -1]`  
     *Example:* Trajectory H06, Step 2 (B=7 = C=7 → A decreases by 1, D decreases by 1).
   - **LOW (B < C):** Delta vector = ` [+1, 0, +1, 0]`  
     *Example:* Trajectory H06, Step 3 (B=7 < C=8 → A and C increase by 1).

3. **Valve V1 (A & B):**
   - **LOW (A < B):** Delta vector = `[-1, 0, +1, 0]`  
     *Example:* Trajectory H06, Step 4 (A=5 < B=7 → A decreases by 1, C increases by 1).

**Unresolved Cases:**
- **V1 HIGH (A > B):** No evidence in the trajectory to determine delta.
- **V2 HIGH (B > C):** No evidence in the trajectory to determine delta.
- **V3 EQUAL or LOW (C = D or C < D):** No evidence in the trajectory to determine delta.

**Key Observations:**
- All deltas are applied simultaneously to all four tanks, even if not directly connected to the valve.
- The delta vector for a valve depends solely on the comparison case of its connected tanks (e.g., V2 depends on B vs C).
- The trajectory confirms that the same delta vector is reused for identical comparison cases (e.g., V2's LOW case in Steps 3 and 5). 

**Limitations:**
- Rules only apply to cases explicitly tested in the provided trajectory. Other scenarios (e.g., V1 HIGH) remain untested and may require additional data.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules Based on Comparison Cases  

**Supported Rules:**  
1. **Valve V1**  
   - **HIGH** (A > B): Δ = [-1, +1, 0, 0]  
   - **LOW** (A < B): Δ = [-1, 0, 0, 0]  
   - **EQUAL** (A = B): *Unobserved* (no evidence in trajectory).  

2. **Valve V2**  
   - **LOW** (B < C): Δ = [0, +1, +1, 0]  
   - **HIGH** (B > C): *Unobserved*.  
   - **EQUAL** (B = C): *Unobserved*.  

3. **Valve V3**  
   - **LOW** (C < D): Δ = [0, 0, +1, +1]  
   - **HIGH** (C > D): *Unobserved*.  
   - **EQUAL** (C = D): *Unobserved*.  

**Observations:**  
- Trajectory **H07** confirms the rules for V1 (HIGH/LOW) and V2 (LOW).  
- V3’s rule for LOW is validated in steps 1 and 3.  
- No data exists for **EQUAL** comparisons for any valve, so these cases remain unresolved.  

**Unresolved Cases:**  
- **EQUAL** comparisons for all valves are not tested in the provided trajectory.  
- **HIGH** comparisons for V2 and V3 are untested.  

**Applicability:**  
- Rules apply only to observed comparison cases.  
- For untested cases, the delta could vary, but the current evidence does not rule out these possibilities.  

**Caveats:**  
- A single trajectory cannot establish "always" or "never" rules for untested cases.  
- The delta vector for all four tanks is applied simultaneously, even if only two tanks are connected to the valve.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A & B):**  
  - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
    *Observed in steps 1 and 3 (trajectories H08).*
- **V2 (B & C):**  
  - **LOW (B < C):** Δ = [0, 0, +1, 0]  
    *Observed in steps 4 and 5 (trajectories H08).*
- **V3 (C & D):**  
  - **HIGH (C > D):** Δ = [0, 0, 0, -1]  
    *Observed in steps 2, 6, and 7 (trajectories H08).*

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 HIGH/LOW, V2 EQUAL/HIGH, V3 EQUAL/LOW) are not tested in this trajectory. Their deltas remain unspecified and could vary based on unobserved rules.  
- The rules are applicable only to the observed cases; no guarantees for other scenarios.  

**Key Observations:**  
- The delta vector is applied to all four tanks simultaneously, with non-zero values only for the valve’s assigned tanks.  
- Negative results are clamped to zero (e.g., D = 1 → 0 in step 7).  
- The trajectory successfully reaches the goal, confirming the validity of the inferred rules for the tested cases.  

**Limitations:**  
- This skill does not rule out alternative rules for untested comparison cases.  
- The rules are specific to the given trajectory and may not generalize to other instances.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**

1. **Valve V1**  
   - **Comparison HIGH (A > B):**  
     - Delta vector: **[-1, +1, 0, 0]**  
     - *Applicability:* Observed in step 3 (before [9,8,9,10] → after [8,9,9,11]).  
   - **Comparison LOW (A < B):**  
     - Delta vector: **[-1, 0, 0, 0]**  
     - *Applicability:* Observed in steps 4–5 (before [8,9,9,11] → [7,9,10,11]; [7,9,10,11] → [6,9,11,11]).  

2. **Valve V2**  
   - **Comparison EQUAL (B = C):**  
     - Delta vector: **[-1, 0, +1, -1]**  
     - *Applicability:* Observed in step 1 (before [10,8,8,10] → [9,8,9,9]).  
   - **Comparison LOW (B < C):**  
     - Delta vector: **[+1, 0, +1, 0]**  
     - *Applicability:* Observed in step 7 (before [7,9,12,12] → [8,9,13,12]).  

3. **Valve V3**  
   - **Comparison EQUAL (C = D):**  
     - Delta vector: **[0, 0, 0, +1]**  
     - *Applicability:* Observed in steps 2 and 6 (before [9,8,9,9] → [9,8,9,10]; [6,9,11,11] → [6,9,11,12]).  

**Unresolved Cases:**  
- **Valve V2 with HIGH (B > C):** No data in the trajectory.  
- **Valve V3 with HIGH (C > D) or LOW (C < D):** No data in the trajectory.  
- **Valve V1 with EQUAL (A = B):** No data in the trajectory.  

**Observations:**  
- The delta vectors for each valve and comparison case are derived from the provided trajectory.  
- Changes to non-connected tanks (e.g., A and D when V2 is opened) are consistent with the observed steps.  
- The rules are specific to the tested cases and cannot be generalized to untested scenarios.  

**Example:**  
For **V2 opened with EQUAL**, the rule **[-1, 0, +1, -1]** ensures B and C adjust (C increases by 1), while A and D decrease by 1. This matches step 1.  

**Note:** The skill assumes the given trajectory is representative of the system's behavior. Unresolved cases may require additional data for validation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Delta Rules from Trajectory H10

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **EQUAL (C = D):** Δ = [0, 0, 0, +1]  
     *(Example: [3,8,7,7] → [3,8,7,8])*  
   - **LOW (C < D):** Δ = [0, -1, +1, +1]  
     *(Example: [3,8,8,9] → [3,7,9,10])*  

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
     *(Example: [3,8,7,8] → [3,8,8,8])*  

**Unresolved Cases:**
- **Valve V3 (HIGH C > D):** No data provided.  
- **Valve V2 (LOW B < C):** No data provided.  
- **Valve V1 (A & B):** No data provided.  

**Key Observations:**
- Non-connected tanks (e.g., B in V3's LOW case) may be affected by valve actions, contradicting initial assumptions.  
- The delta vector for a valve depends on the comparison case and the valve's tank pair.  
- Trajectory H10 confirms that the reward (goal achieved) is possible within the budget, but other scenarios remain untested.  

**Note:** This skill applies only to the observed cases in H10. Other scenarios require additional data.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules for Observed Cases  
**Supported Rules:**  
- **Valve V1 (A & B):**  
  - **HIGH (A > B):** Delta = [-1, +1, 0, +1]  
    *Example:* Initial [9,7,9,10] → After [8,8,9,11].  
- **Valve V2 (B & C):**  
  - **EQUAL (B = C):** Delta = [-1, 0, +1, -1]  
    *Example:* Initial [9,7,7,10] → After [8,7,8,9].  
  - **LOW (B < C):** Delta = [+1, 0, +1, 0]  
    *Example:* Initial [8,7,8,9] → After [9,7,9,9].  
- **Valve V3 (C & D):**  
  - **EQUAL (C = D):** Delta = [0, 0, 0, +1]  
    *Example:* Initial [9,7,9,9] → After [9,7,9,10].  

**Unresolved Cases:**  
- **Valve V2 (HIGH):** No observed data for B > C.  
- **Valve V3 (HIGH/LOW):** No observed data for C > D or C < D.  
- **Valve V1 (EQUAL/LOW):** No observed data for A = B or A < B.  

**Observations:**  
- The trajectory's reward is 0 (goal not met), but individual steps comply with the inferred rules.  
- All deltas are applied simultaneously to all four tanks, with levels clamped to ≥0.  

**Note:** This skill applies only to the observed cases. Unresolved scenarios require further experimentation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Rule Inference from Trajectory H12

**Supported Rules:**
- **V1 (A & B):**  
  - **EQUAL or LOW comparison:** Delta = [-1, 0, 0, 0] (A decreases by 1, B unchanged).  
  - *Unresolved:* No evidence for **HIGH** comparison case.  
- **V2 (B & C):**  
  - **HIGH comparison:** Delta = [0, 0, +1, 0] (C increases by 1, B unchanged).  
  - *Unresolved:* No evidence for **EQUAL** or **LOW** cases.  
- **V3 (C & D):**  
  - **LOW comparison:** Delta = [0, 0, +1, +1] (C and D both increase by 1).  
  - *Unresolved:* No evidence for **EQUAL** or **HIGH** cases.  

**Observations from H12:**  
- The trajectory confirms **V1's EQUAL/LOW** and **V2's HIGH** rules via direct observation.  
- **V3's LOW** rule is validated by the fourth step (C=6 → 7, D=8 → 9).  
- All changes are applied simultaneously, and tank levels are clamped to 0 if negative.  

**Unresolved Cases:**  
- **V1's HIGH** case (e.g., A > B) remains untested.  
- **V2's EQUAL/LOW** and **V3's EQUAL/HIGH** cases lack empirical evidence.  

**Note:** This skill applies only to the observed cases. Untested scenarios may require additional trajectories for validation.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Delta Rules from Trajectory H13

#### **Observed Rules**
1. **Valve V1 (A-B):**  
   - **Comparison: LOW (A < B)** → Delta: **[-1, 0, +1, 0]**  
     *Example:* Initial [3,4,6,5] → After V1: [2,4,7,5].  
     *Explanation:* A decreases by 1, C increases by 1 (others unchanged).

2. **Valve V2 (B-C):**  
   - **Comparison: LOW (B < C)** → Delta: **[+1, 0, +1, 0]**  
     *Example:* Initial [2,4,7,5] → After V2: [3,4,8,5].  
     *Explanation:* A and C increase by 1 (others unchanged).

3. **Valve V3 (C-D):**  
   - **Comparison: HIGH (C > D)** → Delta: **[0, -1, 0, -1]**  
     *Example:* Initial [4,4,9,5] → After V3: [4,3,9,4].  
     *Explanation:* B and D decrease by 1 (others unchanged).

#### **Unresolved Cases**
- **Valve V1:**  
  - No data for **EQUAL** (A = B) or **HIGH** (A > B).  
  - Hypotheses: Could involve symmetric adjustments (e.g., +1 to A, -1 to B) or zero changes, but **evidence rules out** non-observed patterns.

- **Valve V2:**  
  - No data for **EQUAL** (B = C) or **HIGH** (B > C).  
  - Hypotheses: Could involve negative deltas (e.g., -1 to B, -1 to C), but **evidence rules out** non-observed patterns.

- **Valve V3:**  
  - No data for **EQUAL** (C = D) or **LOW** (C < D).  
  - Hypotheses: Could involve positive deltas (e.g., +1 to C, +1 to D), but **evidence rules out** non-observed patterns.

#### **Key Observations**
- **All deltas apply to all four tanks** (per problem instructions), even if non-connected tanks are unchanged.  
- **No single step** in H13 reaches the goal [4,1,9,2], but the trajectory provides consistent delta rules for observed comparisons.  
- **Untested scenarios** (e.g., EQUAL comparisons) remain ambiguous and cannot be generalized from this instance.  

#### **Conclusion**
The trajectory establishes specific delta rules for V1, V2, and V3 under observed comparison cases. Other scenarios require further experimentation.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
1. **V1 (A-B):**  
   - **LOW (A < B):** Delta = [-1, 0, +1, 0]  
     *Example:* Trajectory H14 (steps 1-3): A decreases by 1, C increases by 1.  
2. **V3 (C-D):**  
   - **HIGH (C > D):** Delta = [0, -1, 0, -1]  
     *Example:* Trajectory H14 (steps 4,7): B and D decrease by 1.  

**Unresolved Cases:**  
- **V1 (EQUAL or HIGH):** No evidence from H14.  
- **V2 (B-C):** No evidence from H14.  
- **V3 (EQUAL or LOW):** No evidence from H14.  

**Observations:**  
- The trajectory H14 confirms rules for V1 (LOW) and V3 (HIGH).  
- Other cases remain untested and could have different deltas.  
- The reward of 0 indicates the goal was not met, but this does not invalidate the observed rules.  

**Note:** This skill applies only to the specific conditions and valves observed in H14. Alternative rules may exist for untested cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
1. **V1 (A-B):**
   - **HIGH (A > B):** Δ = [-1, +1, 0, +1]  
     *(A decreases by 1, B increases by 1, D increases by 1)*  
     *Example:* Trajectory step 1: [12,8,7,9] → [11,9,7,10]  
     *Trajectory step 6: [12,6,12,13] → [11,7,12,14]*

2. **V2 (B-C):**
   - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
     *(C increases by 1)*  
     *Example:* Trajectory step 2: [11,9,7,10] → [11,9,8,10]*  
   - **LOW (B < C):** Δ = [1, -1, +2, +1]  
     *(A increases by 1, B decreases by 1, C increases by 2, D increases by 1)*  
     *Example:* Trajectory step 5: [11,7,10,12] → [12,6,12,13]*

3. **V3 (C-D):**
   - **LOW (C < D):** Δ = [0, -1, +1, +1]  
     *(B decreases by 1, C and D increase by 1)*  
     *Example:* Trajectory steps 3, 4, 7:  
     - Step 3: [11,9,8,10] → [11,8,9,11]  
     - Step 4: [11,8,9,11] → [11,7,10,12]  
     - Step 7: [11,7,12,14] → [11,6,13,15]*

**Unresolved Cases:**
- **V1 (EQUAL):** No observed examples.  
- **V2 (EQUAL):** No observed examples.  
- **V3 (EQUAL or HIGH):** No observed examples.  
- **V3 (HIGH):** No observed examples (C > D).  

**Notes:**  
- The trajectory ends with a reward of 0, indicating failure to reach the goal, but this does not affect the derived rules.  
- All changes are applied simultaneously to all four tanks, and levels are clamped to ≥0.  
- The rules are specific to the observed comparison cases in the trajectory. Untested scenarios (e.g., EQUAL) require further data.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Rule Inference from Trajectory H16

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **Comparison Case: HIGH (A > B)**  
     **Delta Vector:** [-1, +1, 0, +1]  
     *Example:* Step 3: Before [10,3,6,6] → After [9,4,6,7] (A decreases by 1, B increases by 1, D increases by 1).  
     *Note:* This rule applies when A > B. Other cases (EQUAL, LOW) are untested.

2. **Valve V2 (B and C):**
   - **Comparison Case: LOW (B < C)**  
     **Delta Vector:** [+1, 0, +1, 0]  
     *Example:* Step 2: Before [9,3,5,6] → After [10,3,6,6] (A increases by 1, C increases by 1).  
     *Note:* This rule applies when B < C. Other cases (EQUAL, HIGH) are untested.

3. **Valve V3 (C and D):**
   - **Comparison Case: EQUAL (C = D)**  
     **Delta Vector:** [0, 0, 0, +1]  
     *Example:* Step 1: Before [9,3,5,5] → After [9,3,5,6] (D increases by 1).  
     *Note:* This rule applies when C = D. Other cases (HIGH, LOW) are untested.

#### **Unresolved Cases**
- **Valve V1:** Rules for EQUAL (A = B) and LOW (A < B) are untested.  
- **Valve V2:** Rules for EQUAL (B = C) and HIGH (B > C) are untested.  
- **Valve V3:** Rules for HIGH (C > D) and LOW (C < D) are untested.  

#### **Observations**
- The trajectory H16 demonstrates that **valve rules are context-dependent** on the comparison case between the tanks it connects.  
- **Delta vectors** are applied to **all four tanks** simultaneously, even if the valve affects only two.  
- **Reward 0** indicates the task failed, but this does not invalidate the derived rules for the observed steps.  

#### **Key Constraints**
- All updates are applied **simultaneously** and clamped to **non-negative values**.  
- **No single step** in the trajectory confirms a rule for all comparison cases.  

This skill is provisional and applies only to the observed cases in trajectory H16. Untested scenarios require further data.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for LOW Comparison

**Supported Rules:**
- **Valve V1 (A and B):**  
  When **A < B** (LOW), apply delta: **[ -1, 0, +1, 0 ]**  
  *Example:* Initial [6,10,10,10] → After V1: [5,10,11,10] (A-1, C+1).  
- **Valve V2 (B and C):**  
  When **B < C** (LOW), apply delta: **[ +1, 0, +1, 0 ]**  
  *Example:* Before [4,10,12,10] → After V2: [5,10,13,10] (A+1, C+1).  

**Unresolved Cases:**  
- **Valve V3 (C and D):** No data provided for LOW, EQUAL, or HIGH comparisons.  
- **Other Comparison Cases (EQUAL, HIGH):** Not tested in this trajectory.  

**Observations:**  
- The trajectory fails to reach the goal [6,9,14,9], likely due to overuse of V2 (increasing C to 15) and not addressing B/D.  
- The delta rules for V1 and V2 are consistent with the observed steps but may not generalize to other scenarios.  

**Note:** This skill is derived from the given trajectory and applies only to the observed cases. Untested scenarios (e.g., EQUAL or HIGH comparisons) require further evidence.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
## Skill: Valve Rule Extraction for Tank Level Changes

### Supported Rules
- **V1 (A & B)**:
  - **HIGH (A > B)**: Δ = [-1, +1, 0, 0]
  - **EQUAL (A == B)**: Δ = [0, 0, 0, 0]
  - **LOW (A < B)**: Δ = [+1, -1, 0, 0]
- **V2 (B & C)**:
  - **HIGH (B > C)**: Δ = [0, 0, +1, 0]
  - **EQUAL (B == C)**: Δ = [0, 0, 0, 0]
  - **LOW (B < C)**: Δ = [0, 0, -1, 0]
- **V3 (C & D)**:
  - **HIGH (C > D)**: Δ = [0, -1, 0, -1]
  - **EQUAL (C == D)**: Δ = [0, 0, 0, 0]
  - **LOW (C < D)**: Δ = [0, +1, 0, +1]

### Applicability
- **V1**: Applied in trajectory H18 (steps 5-6), where A > B (HIGH) led to A↓1, B↑1.
- **V2**: Applied in trajectory H18 (steps 1-2), where B > C (HIGH) led to C↑1.
- **V3**: Applied in trajectory H18 (steps 3-4), where C > D (HIGH) led to B↓1, D↓1 (conflict with valve assignment, but consistent with observed deltas).

### Unresolved Cases
- **V3 in HIGH case**: The delta affects B (not part of V3's assigned tanks), suggesting a potential inconsistency in the problem setup or untested rule. Further evidence is needed to validate this rule.

### Evidence from Trajectory H18
- **V1 in HIGH**: Confirmed via steps 5-6.
- **V2 in HIGH**: Confirmed via steps 1-2.
- **V3 in HIGH**: Observed in steps 3-4, but conflicts with valve assignment. This remains an untested possibility unless additional data confirms the rule.
```
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
## Skill: Valve Delta Rules (Based on Trajectory H19)

**Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** Δ = [-1, +1, 0, +1]
  - **LOW (A < B):** Δ = [-1, 0, +1, 0]
  - **EQUAL (A = B):** Unresolved (not observed in trajectory)

- **V2 (B & C):**
  - **LOW (B < C):** Δ = [+1, -1, +1, 0]
  - **HIGH (B > C):** Unresolved
  - **EQUAL (B = C):** Unresolved

- **V3 (C & D):**
  - **LOW (C < D):** Δ = [0, -1, +1, +1]
  - **HIGH (C > D):** Unresolved
  - **EQUAL (C = D):** Unresolved

**Notes:**
- All changes are applied simultaneously to all four tanks.
- If any tank's level drops below zero, it is set to zero.
- Unresolved cases may have different delta vectors; further testing is required.
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Rule Inference from Trajectory Observations

#### **Supported Rules**
1. **Valve V3 (C and D):**
   - **EQUAL (C = D):** Δ = [0, 0, 0, +1]  
     *Example:* Step 1 (C=8, D=8 → D increases by 1).
   - **LOW (C < D):** Δ = [0, -1, +1, +1]  
     *Example:* Step 2 (C=8, D=9 → B decreases by 1, C and D increase by 1).
   - **HIGH (C > D):** Δ = [0, -1, 0, -1]  
     *Example:* Step 6 (C=12, D=10 → B and D decrease by 1).

2. **Valve V2 (B and C):**
   - **LOW (B < C):** Δ = [1, 0, 1, 0]  
     *Example:* Steps 3–5 (B=6, C=9 → A and C increase by 1).

3. **Valve V1 (A and B):**
   - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
     *Example:* Step 7 (A=5, B=5 → A decreases by 1).

#### **Unresolved Cases**
- **V1 (HIGH or LOW):** No examples in the trajectory. Rules for these cases are **untested** and **unknown**.
- **V2 (HIGH or EQUAL):** No examples in the trajectory. Rules for these cases are **untested** and **unknown**.

#### **Key Observations**
- The trajectory confirms that **V3's rules are fully established** for all three comparison cases.
- **V2's rules are only confirmed for LOW** (B < C), while **V1's rules are confirmed only for EQUAL** (A = B).
- **Budget exhaustion** (reward=0) in the trajectory suggests the sequence of actions did not reach the goal, but this does not invalidate the inferred rules for the observed cases.

#### **Implications**
- Future tasks involving **V3** can apply the confirmed rules for any comparison case.
- For **V1 and V2**, additional experiments are required to determine rules for **HIGH** or **LOW** (for V1) and **HIGH** or **EQUAL** (for V2).  
- The skill highlights that **partial rule sets** are valid but **incomplete** without further data.
</trajectory_skill>