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

<trajectory_skill id="H03">


### Observed Skill for Valve Actions

**Supported Rules:**
- **V1 (A-B):**  
  - *LOW (A < B):* Decreases B by 1, increases D by 1.  
    *(Observed in steps 1, 3, 6 of trajectory H03.)*  
  - *EQUAL (A = B):* Increases B by 1, leaves others unchanged.  
    *(Observed in steps 5, 7 of H03.)*  
- **V3 (C-D):**  
  - *LOW (C < D):* Decreases D by 1.  
    *(Observed in step 2 of H03.)*  
- **V2 (B-C):**  
  - *LOW (B < C):* Increases D by 1.  
    *(Observed in step 4 of H03.)*  

**Unresolved Cases:**  
- **V1 (HIGH, A > B):** No evidence in H03.  
- **V2 (EQUAL, HIGH):** No evidence in H03.  
- **V3 (EQUAL, HIGH):** No evidence in H03.  

**Applicability:**  
The observed rules apply to the comparison cases and valves tested in H03. Other cases remain untested and cannot be generalized from this trajectory alone.  

**Trajectory Evidence:**  
- **H03:** Confirms changes for V1 (LOW, EQUAL), V3 (LOW), and V2 (LOW).  
- **No contradiction** in observed outcomes.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A & B):**
  - *LOW (A < B):* `[0, -1, 0, +1]` (e.g., step 2: A=4, B=6 → A < B → B decreases, D increases).
  - *HIGH (A > B):* `[+1, 0, -1, +1]` (e.g., steps 4–6: A=6, B=4 → A > B → A increases, C decreases, D increases).

- **V2 (B & C):**
  - *HIGH (B > C):* `[+1, -1, 0, -1]` (e.g., steps 3, 7–8: B=5, C=3 → B > C → A increases, B decreases, D decreases).

- **V3 (C & D):**
  - *EQUAL (C = D):* `[+1, +1, 0, -1]` (e.g., step 1: C=3, D=3 → C = D → A/B increase, D decreases).

**Unresolved Cases:**
- V1 when A == B (no observed steps).
- V2 when B < C (no observed steps).
- V3 when C ≠ D (no observed steps).

**Evidence:**
- Trajectory **H04** confirms the above rules via consistent delta vectors across steps.
- Unobserved scenarios (e.g., V1 in EQUAL case) remain untested but not ruled out. 

**Application:** Use these rules for future valve actions, but avoid assuming effects for unobserved comparison cases.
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