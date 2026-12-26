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

<trajectory_skill id="H05">


### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Increases C by +1 (e.g., step 1: [5,3,4,4] → [5,3,5,4]).
   - **HIGH (C > D):** Increases B by +1, decreases C by -1 (e.g., step 2: [5,3,5,4] → [5,4,4,4]).

2. **V1 (A-B Valve):**
   - **HIGH (A > B):** Decreases A by -1, increases C by +1, decreases D by -1 (e.g., step 3: [5,4,4,4] → [4,4,5,3]).
   - **EQUAL (A = B):** Decreases A by -1 (e.g., step 4: [4,4,5,3] → [3,4,5,3]).

**Unresolved Cases:**
- **V1 (LOW, A < B):** No observed examples in trajectory H05.
- **V2 (B-C Valve):** No steps involving V2 in this trajectory.
- **V3 (LOW, C < D):** No observed examples in trajectory H05.

**Observations:**
- Trajectory H05 confirms specific delta patterns for V1 (HIGH/EQUAL) and V3 (EQUAL/HIGH).
- Alternative explanations for untested cases (e.g., V1 LOW, V2) remain possible due to insufficient data.

**Applicability:**
- Rules derived from H05 apply to the observed comparison cases but cannot generalize to untested scenarios.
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

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Established Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
    *(Observed in step 2: A=6→5, B=5→5, C=4→5, D=4→3)*  
  - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`  
    *(Observed in step 3: A=5→4, B=5→5, C=5→5, D=3→3)*  
  - **LOW (A < B):** Delta = `[-1, 0, +1, 0]`  
    *(Observed in step 4: A=4→3, B=5→5, C=5→6, D=3→3)*  

- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, +1, -1, 0]`  
    *(Observed in step 1: A=6→6, B=4→5, C=5→4, D=4→4)*  

**Unresolved Cases:**  
- **V3 (C-D):** No evidence for EQUAL (C=D) or LOW (C < D) cases.  
- **V2 (B-C):** No observations in this trajectory.  

**Evidence Source:**  
Trajectory `H11` confirms the above rules for V1 and V3 in specific comparison cases. Other possibilities remain untested.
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