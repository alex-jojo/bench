<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H01:**

1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Apply delta `[+1, +1, 0, -1]` (e.g., step 1: [5,2,6,6] → [6,3,6,5]).
   - **HIGH (C > D):** Apply delta `[0, +1, -1, 0]` (e.g., step 2: [6,3,6,5] → [6,4,5,5]).

2. **V2 (B-C Valve):**
   - **LOW (B < C):** Apply delta `[0, 0, 0, +1]` (e.g., step 3: [6,4,5,5] → [6,4,5,6]).
   - **EQUAL (B = C):** Apply delta `[0, -1, 0, +1]` (e.g., step 5: [7,4,4,7] → [7,3,4,8]).

3. **V1 (A-B Valve):**
   - **HIGH (A > B):** Apply delta `[+1, 0, -1, +1]` (e.g., step 4: [6,4,5,6] → [7,4,4,7]).

**Unresolved Cases:**
- **V1 (A-B Valve):** No observed rules for EQUAL (A=B) or LOW (A < B).
- **V2 (B-C Valve):** No observed rules for HIGH (B > C).
- **V3 (C-D Valve):** No observed rules for LOW (C < D).

**Observations from H01:**
- The trajectory confirms the deltas for the tested valve-comparison cases.
- All changes are applied simultaneously, with levels clamped to ≥0.
- The final goal `[7,3,4,8]` was achieved using these rules, earning a reward of 1.

**Application Guidance:**
Use the above deltas when the corresponding comparison case matches the valve's assigned tanks. Unobserved cases (e.g., V1 in EQUAL) remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
In trajectory **H05**, the following valve behaviors are supported:  
- **V2 (B > C, HIGH):** Apply delta `[1, -1, 0, -1]`. Observed in steps 2 and 4 (before: [8,10,6,9] → after: [9,9,6,8]; before: [9,10,6,8] → after: [10,9,6,7]).  
- **V1 (A = B, EQUAL):** Apply delta `[0, +1, 0, 0]`. Observed in step 3 (before: [9,9,6,8] → after: [9,10,6,8]).  
- **V3 (C < D, LOW):** Apply delta `[0, 0, 0, -1]`. Observed in step 1 (before: [8,10,6,10] → after: [8,10,6,9]).  

Unresolved cases include other comparison cases for these valves (e.g., V1 for HIGH/LOW, V2 for EQUAL/LOW, V3 for HIGH/EQUAL). No evidence rules these out yet.  

This skill is derived from the observed transitions in **H05** and applies to the same instance.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** Increases A by 1, decreases C by 1.  
     *Evidence:* Steps 6–8 (trajectory H09).  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Increases A by 1, decreases B by 1, decreases D by 1.  
     *Evidence:* Step 2 (trajectory H09).  
   - **EQUAL (B = C):** Decreases B by 1, increases D by 1.  
     *Evidence:* Step 4 (trajectory H09).  
   - **LOW (B < C):** Increases D by 1.  
     *Evidence:* Step 5 (trajectory H09).  

3. **V3 (C-D):**  
   - **LOW (C < D):** Decreases D by 1.  
     *Evidence:* Steps 1 and 3 (trajectory H09).  

**Unresolved Cases:**  
- **V1 (A-B):** Effects for EQUAL (A = B) or LOW (A < B) are untested.  
- **V3 (C-D):** Effects for HIGH (C > D) or EQUAL (C = D) are untested.  

**Application:** Use the observed rules for the tested comparison cases. Avoid assuming effects for untested scenarios (e.g., V3 in HIGH).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill: Valve Actions and Their Effects Based on Comparison Cases**

From trajectory **H14**, the following rules are supported:

- **V1 (A-B):**  
  - *When A is LOW (A < B):*  
    - **Delta:** `[0, -1, 0, +1]` (A unchanged, B -1, C unchanged, D +1).  
    - *Observed in step 1*: `[8,10,6,3]` → `[8,9,6,4]`.

- **V2 (B-C):**  
  - *When B is HIGH (B > C):*  
    - **Delta:** `[+1, -1, 0, -1]` (A +1, B -1, C unchanged, D -1).  
    - *Observed in step 4*: `[8,10,4,3]` → `[9,10,4,3]`.

- **V3 (C-D):**  
  - *When C is HIGH (C > D):*  
    - **Delta:** `[0, +1, -1, 0]` (A unchanged, B +1, C -1, D unchanged).  
    - *Observed in steps 2, 3, 6, 7*: e.g., `[8,9,6,4]` → `[8,10,5,4]`.  
  - *When C is EQUAL (C = D):*  
    - **Delta:** `[+1, +1, 0, -1]` (A +1, B +1, C unchanged, D -1).  
    - *Observed in step 5*: `[9,11,3,3]` → `[10,12,3,2]`.

**Untested Cases:**  
- V1’s effects when A is EQUAL or HIGH relative to B.  
- V2’s effects when B is EQUAL or LOW relative to C.  
- V3’s effects when C is LOW relative to D.  

These rules are derived from **H14**'s observed transitions. Other scenarios remain untested and may differ.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H15:**

1. **V1 (A-B Valve):**  
   - **HIGH (A > B):**  
     - Δ = `[+1, 0, -1, +1]`  
     - *Example:* Steps 1–3 (before: [4,2,4,3] → after: [5,2,3,4], etc.).  

2. **V2 (B-C Valve):**  
   - **HIGH (B > C):**  
     - Δ = `[+1, -1, 0, -1]`  
     - *Example:* Steps 4, 6 (before: [7,2,1,6] → after: [8,1,1,5], etc.).  
   - **EQUAL (B = C):**  
     - Δ = `[0, 0, 0, +1]`  
     - *Example:* Step 7 (before: [10,0,0,5] → after: [10,0,0,6]).  

3. **V3 (C-D Valve):**  
   - **LOW (C < D):**  
     - Δ = `[0, 0, 0, -1]`  
     - *Example:* Step 8 (before: [10,0,0,6] → after: [10,0,0,5]).  

**Unresolved Cases:**  
- V1's behavior for **EQUAL (A = B)** or **LOW (A < B)** is untested.  
- V2's behavior for **LOW (B < C)** is untested.  
- V3's behavior for **HIGH (C > D)** or **EQUAL (C = D)** is untested.  

**Applicability:**  
- The observed rules apply to the specific comparison cases seen in H15.  
- Other scenarios (e.g., V1 on EQUAL, V2 on LOW) require further evidence to confirm.  

**Evidence:**  
- Trajectory H15 confirms the rules for V1 (HIGH), V2 (HIGH, EQUAL), and V3 (LOW).  
- No contradictions found in the tested cases.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the provided data.
</trajectory_skill>