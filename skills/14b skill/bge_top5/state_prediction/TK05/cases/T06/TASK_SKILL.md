<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[A-1, B+1, C+0, D+1]`  
  - **EQUAL (A = B):** `[A-1, B+1, C+0, D+0]`  
  - **LOW (A < B):** `[A-1, B+0, C+1, D+0]`  
  *(Observed in steps 2, 4, 5 of trajectory H01)*  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[A+0, B+0, C+1, D+0]`  
  *(Observed in step 1 of trajectory H01)*  

- **V3 (C-D):**  
  - **LOW (C < D):** `[A+0, B+0, C+1, D+1]`  
  *(Observed in step 3 of trajectory H01)*  

**Unresolved Cases:**  
- V2 (B-C) in **EQUAL** or **LOW** comparison cases.  
- V3 (C-D) in **HIGH** or **EQUAL** comparison cases.  

**Evidence:**  
Trajectory H01 confirms the above rules for V1, V2, and V3 under specific comparison cases. Other scenarios remain untested and require further observation.  

**Note:** The changes for V1 in HIGH/EQUAL/LOW cases include non-targeted tanks (e.g., D in HIGH case), suggesting broader system dynamics beyond direct valve connections.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1.  
     *Observed in step 5: [7,7,9,0] → [6,7,9,0].*
   - **LOW (A < B):** A decreases by 1, C increases by 1.  
     *Observed in step 6: [6,7,9,0] → [5,7,10,0].*

2. **V2 (B-C):**
   - **HIGH (B > C):** C increases by 1.  
     *Observed in step 2: [8,8,7,2] → [8,8,8,2].*
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1.  
     *Observed in step 3: [8,8,8,2] → [7,8,9,1].*

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, D decreases by 1.  
     *Observed in steps 1,4,7,8 (e.g., [8,9,7,3] → [8,8,7,2]).*

**Unresolved Cases:**
- **V1 (HIGH, A > B):** No evidence in this trajectory.
- **V2 (LOW, B < C):** No evidence in this trajectory.
- **V3 (LOW, C < D):** No evidence in this trajectory.

**Conclusion:**  
The trajectory confirms rules for V1 (EQUAL/LOW), V2 (HIGH/EQUAL), and V3 (HIGH). Unobserved cases (e.g., V1 HIGH, V2 LOW, V3 LOW) remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Rules from Trajectory H05

**Supported Rules:**
1. **V1 (A-B) - HIGH (A > B):**  
   - Change vector: `[-1, +1, 0, +1]`  
   - Observed in step 1: `[5,2,2,10]` → `[4,3,2,11]`.  
   - A (5) > B (2) → HIGH → A decreases, B increases, D increases.

2. **V3 (C-D) - LOW (C < D):**  
   - Change vector: `[0, -1, +1, +1]`  
   - Observed in steps 2–3:  
     - Step 2: `[4,3,2,11]` → `[4,2,3,12]` (B decreases, C/D increase).  
     - Step 3: `[4,2,3,12]` → `[4,1,4,13]` (B decreases, C/D increase).

3. **V2 (B-C) - LOW (B < C):**  
   - Change vector: `[+1, 0, +1, 0]`  
   - Observed in step 4: `[4,1,4,13]` → `[5,1,5,13]` (A/C increase, B/D unchanged).

**Unresolved Cases:**  
- Other comparison cases (EQUAL, opposite inequalities) for any valve are **untested** in this trajectory.  
- No evidence rules out alternative change vectors for unobserved cases (e.g., V1 on EQUAL, V3 on HIGH, etc.).  

**Citations:**  
- Trajectory H05 steps 1–4 confirm the above rules.  
- All changes align with the public valve assignments and feedback semantics.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Trajectory H06

**Observed Rules:**
1. **V3 (C-D) when HIGH (C > D):**  
   - Delta: `[0, -1, 0, -1]`  
   - *Evidence:* Step 1: `[5,8,7,3]` → `[5,7,7,2]` (C=7 > D=3).  

2. **V2 (B-C) when EQUAL (B = C):**  
   - Delta: `[-1, 0, +1, -1]`  
   - *Evidence:* Step 2: `[5,7,7,2]` → `[4,7,8,1]` (B=7 = C=7).  

3. **V2 (B-C) when LOW (B < C):**  
   - Delta: `[+1, 0, +1, 0]`  
   - *Evidence:* Steps 3 and 5: `[4,7,8,1]` → `[5,7,9,1]` and `[4,7,10,1]` → `[5,7,11,1]` (B < C in both cases).  

4. **V1 (A-B) when LOW (A < B):**  
   - Delta: `[-1, 0, +1, 0]`  
   - *Evidence:* Step 4: `[5,7,9,1]` → `[4,7,10,1]` (A=5 < B=7).  

**Unresolved Cases:**  
- **V1 (A-B) when HIGH (A > B) or EQUAL (A = B):** No observed evidence.  
- **V2 (B-C) when HIGH (B > C):** No observed evidence.  
- **V3 (C-D) when LOW (C < D) or EQUAL (C = D):** No observed evidence.  

**Conclusion:** The observed rules apply to the tested scenarios. Other cases remain untested and cannot be ruled out. Trajectory H06 confirms the validity of the listed deltas under their respective conditions.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** → `[A-1, B, C, D]`  
  *(Observed in step 7: A=5→4, B=5→5)*  

- **V2 (B-C):**  
  - **LOW** → `[A+1, B, C+1, D]`  
  *(Observed in steps 3–5: B=6→6, C=9→10→11, A=2→3→4)*  

- **V3 (C-D):**  
  - **EQUAL** → `[A, B, C, D+1]`  
  *(Observed in step 1: D=8→9)*  
  - **LOW** → `[A, B-1, C+1, D+1]`  
  *(Observed in step 2: B=7→6, C=8→9, D=9→10)*  
  - **HIGH** → `[A, B-1, C, D-1]`  
  *(Observed in steps 6 and 8: B=6→5→4, D=10→9→8)*  

**Unresolved Cases:**  
- V1's **HIGH** or **LOW** cases (no steps where A ≠ B).  
- V2's **EQUAL** or **HIGH** cases (only **LOW** observed).  
- V3's **EQUAL** and **LOW** cases are confirmed, but **HIGH** is confirmed only in steps 6 and 8.  

**Trajectory Evidence:**  
- **H20** confirms the rules for V1 (EQUAL), V2 (LOW), and V3 (EQUAL, LOW, HIGH).  
- No contradictions in observed steps.  

**Application:**  
Use these deltas for the specified valve and comparison case. Unobserved cases (e.g., V1's HIGH) remain plausible but untested.
</trajectory_skill>