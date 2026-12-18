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