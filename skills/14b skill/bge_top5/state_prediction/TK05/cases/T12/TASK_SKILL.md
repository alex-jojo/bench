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

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** `[-1, +1, 0, +1]` (e.g., step 3: [10,8,8,10] → [8,9,9,11]).  
   - **LOW (A < B):** `[-1, 0, +1, 0]` (e.g., steps 4–5: [9,8,9,10] → [6,9,11,11]).  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** `[-1, 0, +1, -1]` (e.g., step 1: [10,8,8,10] → [9,8,9,9]).  
   - **LOW (B < C):** `[+1, 0, +1, 0]` (e.g., steps 7–8: [7,9,12,12] → [8,9,13,12]).  

3. **V3 (C-D):**  
   - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., step 2: [9,8,9,9] → [9,8,9,10]).  

**Unresolved Cases:**  
- **V2 (B-C):** No evidence for **HIGH (B > C)**.  
- **V3 (C-D):** No evidence for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- **H09** confirms the above rules via steps 1–8.  
- All changes respect non-negative levels (e.g., no negative values in final state [8,9,13,12]).  

**Application Guidance:**  
Use the tested rules for V1/V2/V3 in their respective comparison cases. Avoid assuming behavior for untested scenarios (e.g., V2 in HIGH, V3 in LOW/HIGH).
</trajectory_skill>

<trajectory_skill id="H11">


### Observed Valve Rules from Trajectory H11

**Supported Rules:**
- **V2 (B-C):**  
  - **EQUAL (B=C):** Delta = `[-1, 0, +1, -1]` (Observed in step 1: `[9,7,7,10]` → `[8,7,8,9]`).  
  - **LOW (B < C):** Delta = `[+1, 0, +1, 0]` (Observed in step 2: `[8,7,8,9]` → `[9,7,9,9]`).  

- **V3 (C-D):**  
  - **EQUAL (C=D):** Delta = `[0, 0, 0, +1]` (Observed in step 3: `[9,7,9,9]` → `[9,7,9,10]`).  

- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, +1, 0, +1]` (Observed in step 4: `[9,7,9,10]` → `[8,8,9,11]`).  

**Unresolved Cases:**  
- **V1 (A-B):** No data for **LOW (A < B)** or **EQUAL (A=B)**.  
- **V2 (B-C):** No data for **HIGH (B > C)**.  
- **V3 (C-D):** No data for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- Steps 1–4 confirm the above rules for tested cases.  
- The goal `[7,6,10,12]` was not reached, suggesting insufficient exploration of untested rules or alternative paths.  

**Conclusion:**  
Apply the observed deltas for tested valve-comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 with A < B). Further trials are needed to confirm or refute untested possibilities.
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