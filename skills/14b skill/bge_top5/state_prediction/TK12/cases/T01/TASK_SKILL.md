<trajectory_skill id="H04">


### Skill: Valve Action Rules from Observed Trajectory H04

**Observed Rules:**
- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[ -1, 0, +1, 0 ]`  
    *Example:* Step 2 (before [7,8,10,7] → after [6,8,11,7]) and Step 6 (before [6,8,14,4] → after [5,8,15,4]).  
    A decreases by 1, C increases by 1.  

- **V2 (B-C comparison):**  
  - **LOW (B < C):** `[ 0, 0, +1, -1 ]`  
    *Example:* Steps 3–5 (e.g., before [6,8,11,7] → after [6,8,12,6]).  
    C increases by 1, D decreases by 1.  

- **V3 (C-D comparison):**  
  - **HIGH (C > D):** `[ 0, +1, -1, 0 ]`  
    *Example:* Steps 1, 7, 8 (e.g., before [7,7,11,7] → after [7,8,10,7]).  
    B increases by 1, C decreases by 1.  

**Unresolved Cases:**  
- **V1 (EQUAL, HIGH):** No observed cases where A = B or A > B.  
- **V2 (EQUAL, HIGH):** No observed cases where B = C or B > C.  
- **V3 (EQUAL, LOW):** No observed cases where C = D or C < D.  

**Trajectory Evidence:**  
- Trajectory H04 successfully reached the goal `[5,10,13,4]` using the above rules.  
- All observed steps align with the inferred change vectors.  

**Note:** These rules apply to the observed cases but cannot generalize to untested scenarios (e.g., EQUAL or reversed comparisons). Alternative explanations for untested cases remain possible.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Supported Rules:**
1. **V1 (A & B) - EQUAL comparison**:  
   - **Observation**: In step 2, when A=B=8 (EQUAL), opening V1 caused A to decrease by 1 (delta: [-1, 0, 0, 0]).  
   - **Applicability**: Confirmed by trajectory H07 step 2.

2. **V3 (C & D) - HIGH comparison**:  
   - **Observation**: In steps 3 and 6, when C > D (e.g., 6 > 5 or 6 > 4), opening V3 caused B to increase by 1 and C to decrease by 1 (delta: [0, +1, -1, 0]).  
   - **Applicability**: Confirmed by trajectory H07 steps 3 and 6.

3. **V3 (C & D) - EQUAL comparison**:  
   - **Observation**: In step 4, when C=D=5 (EQUAL), opening V3 caused C to increase by 1 (delta: [0, 0, +1, 0]).  
   - **Applicability**: Confirmed by trajectory H07 step 4.

**Unresolved Cases:**
- **V2 (B & C) - HIGH comparison**:  
  - **Inconsistency**: In step 1 (B=9, C=6), delta was [1, -1, -1, -1], but in step 5 (B=9, C=6), delta was [1, -1, 0, -1]. This suggests no fixed rule for V2 in HIGH case.  
  - **Evidence**: Trajectory H07 steps 1 and 5 rule out a consistent delta for V2-HIGH.  

**Alternative Explanations:**  
- The observed changes for V2 may depend on unmeasured factors (e.g., prior state or other valves), but the evidence here does not confirm a fixed rule.  
- The trajectory does not test V2-Low or V2-EQUAL cases, leaving them unverified.  

**Conclusion:**  
The rules for V1-EQUAL and V3-HIGH/EQUAL are supported by the trajectory. V2-HIGH remains unresolved due to inconsistent deltas. Future tasks should validate V2-HIGH and test unobserved cases (e.g., V2-Low, V2-EQUAL).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
1. **V2 (B-C) in LOW case (B < C):**  
   - Change vector: `[0, 0, +1, -1]`  
   - Observed in steps: H09 (initial to [8,3,6,9], then [6,4,8,6], etc.)  
   - Confirmed by consistent application of this delta when B < C.

2. **V1 (A-B) in HIGH case (A > B):**  
   - Change vector: `[-1, 0, +1, -1]`  
   - Observed in steps: H09 (from [8,3,6,9] → [7,3,7,8] and [7,3,7,8] → [6,3,8,7]).  
   - Confirmed by matching deltas when A > B.

3. **V3 (C-D) in HIGH case (C > D):**  
   - Change vector: `[0, +1, -1, 0]`  
   - Observed in step: H09 (from [6,3,8,7] → [6,4,7,7]).  
   - Confirmed by the delta when C > D.

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in LOW/EQUAL) are **untested** in this trajectory.  
- No evidence rules out these possibilities, but they are not supported by the observed data.

**Applicability:**  
- Use the confirmed rules for the observed comparison cases (e.g., V2 LOW, V1 HIGH, V3 HIGH).  
- Avoid assuming behavior for untested cases (e.g., V2 when B ≥ C).  

**Cited Trajectory:** H09 (steps 1–8).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Effects from Trajectory H10

**Supported Rules:**
- **V1 (A-B) HIGH (A > B):**  
  Apply delta `[-1, 0, +1, -1]` to tanks [A, B, C, D].  
  *Observed in step 1 of H10: [8,4,2,10] → [7,4,3,9].*

- **V2 (B-C) HIGH (B > C):**  
  Apply delta `[+1, -1, 0, -1]` to tanks [A, B, C, D].  
  *Observed in step 3 of H10: [8,5,2,9] → [9,4,2,8].*

- **V3 (C-D) LOW (C < D):**  
  Apply delta `[+1, +1, -1, 0]` to tanks [A, B, C, D].  
  *Observed in steps 2 and 4 of H10: [7,4,3,9] → [8,5,2,9] and [9,4,2,8] → [10,5,1,8].*

**Applicability:**  
These rules are confirmed by the trajectory H10. The observed changes align with the valve-comparison cases and their associated delta vectors.

**Unresolved Cases:**  
- No evidence for V1 (EQUAL/LOW), V2 (EQUAL/LOW), or V3 (HIGH/EQUAL).  
- Other scenarios (e.g., V2 in LOW) remain untested in this instance.

**Note:** A single example (H10) confirms these rules but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Operation Effects Based on Tank Comparisons

**Supported Rules:**
1. **V2 (B-C Valve):** When B is **LOW** compared to C (B < C), the change vector is `[0, 0, +1, -1]`.  
   - Observed in steps: H20 (steps 1, 3, 5, 6).  
   - Example: `[7,6,10,5]` → `[7,6,11,4]` (B=6 < C=10).

2. **V3 (C-D Valve):** When C is **HIGH** compared to D (C > D), the change vector is `[0, +1, -1, 0]`.  
   - Observed in steps: H20 (steps 2, 4).  
   - Example: `[7,6,11,4]` → `[7,7,10,4]` (C=11 > D=4).

3. **V1 (A-B Valve):** When A is **LOW** compared to B (A < B), the change vector is `[-1, 0, +1, 0]`.  
   - Observed in step: H20 (step 8).  
   - Example: `[7,8,13,0]` → `[6,8,14,0]` (A=7 < B=8).

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., B=C, C=D, A=B) are untested in this trajectory. No evidence rules them out, but their effects remain unknown.  
- **HIGH comparisons for V2 (B > C)** and **LOW comparisons for V3 (C < D)** are not observed here.  

**Trajectory Evidence:**  
- H20 steps confirm the above rules apply when comparisons are LOW for V2/V1 and HIGH for V3.  
- No contradictions in observed transitions.  

**Conclusion:**  
Apply the inferred change vectors for V1, V2, and V3 based on tank comparisons. Avoid assuming EQUAL or unobserved comparison cases.
</trajectory_skill>