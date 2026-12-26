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

<trajectory_skill id="H10">


```markdown
### Skill: Valve Action Patterns from Trajectory H10

**Observed Rules:**
1. **V3 (C-D) EQUAL → [A+1, B+1, C0, D-1]**  
   - Confirmed in step 1: C=4, D=4 (EQUAL) → [3→4, 8→9, 4→4, 4→3].

2. **V3 (C-D) HIGH → [A0, B+1, C-1, D0]**  
   - Confirmed in step 3: C=4, D=2 (HIGH) → [5→5, 4→5, 4→3, 2→2].

3. **V2 (B-C) HIGH → [A+1, B-1, C0, D-1]**  
   - Confirmed in step 2: B=9, C=4 (HIGH) → [4→5, 9→8, 4→4, 3→2].

4. **V1 (A-B) LOW → [A0, B-1, C0, D+1]**  
   - Confirmed in step 4: A=5, B=9 (LOW) → [5→5, 9→8, 3→3, 2→3].

**Unresolved Cases:**  
- No evidence for V1 (EQUAL or HIGH), V2 (EQUAL or LOW), or V3 (LOW) scenarios.  
- Cannot confirm if these rules apply universally; further testing required.

**Applicability:**  
- These rules apply to the observed conditions in trajectory H10.  
- Other possibilities remain untested and cannot be ruled out.
```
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