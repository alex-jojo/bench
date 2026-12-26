<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**

1. **V3 (C-D) EQUAL (C = D):**  
   - **Delta:** `[0, -1, +1, -1]`  
   - **Observation:** Trajectory H02 Step 1 (before: [4,6,4,4] → after: [4,5,5,3]).  
   - **Effect:** B decreases by 1, C increases by 1, D decreases by 1. A remains unchanged.

2. **V3 (C-D) HIGH (C > D):**  
   - **Delta:** `[0, -1, -1, 0]`  
   - **Observation:** Trajectory H02 Steps 2–3 (before: [4,5,5,3] → [4,4,4,3]; [4,4,4,3] → [4,3,3,3]).  
   - **Effect:** B and C decrease by 1. D remains unchanged.

3. **V3 (C-D) LOW (C < D):**  
   - **Delta:** `[0, +1, 0, 0]`  
   - **Observation:** Trajectory H02 Step 6 (before: [5,1,3,5] → after: [5,2,3,5]).  
   - **Effect:** B increases by 1. All others unchanged.

4. **V2 (B-C) EQUAL (B = C):**  
   - **Delta:** `[+1, -1, 0, +1]`  
   - **Observation:** Trajectory H02 Step 4 (before: [4,3,3,3] → after: [5,2,3,4]).  
   - **Effect:** A increases by 1, B decreases by 1, D increases by 1.

5. **V2 (B-C) LOW (B < C):**  
   - **Delta:** `[0, -1, 0, +1]`  
   - **Observation:** Trajectory H02 Step 5 (before: [5,2,3,4] → after: [5,1,3,5]).  
   - **Effect:** B decreases by 1, D increases by 1.

**Unresolved Cases:**
- **V2 (B-C) HIGH (B > C):** No observed instances in H02.  
- **V1 (A-B) any case:** No valve action recorded in H02.

**Applicability:**  
- Rules for V3 are fully supported by H02.  
- V2 rules apply to EQUAL and LOW cases but not HIGH.  
- Trajectory H02 confirms the goal was reached (reward: 1), validating the inferred rules.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill: Valve Action Patterns from Trajectory H09**

- **Observed Rules**:  
  - **V3 (C-D)**:  
    - **EQUAL (C=D)**: `[0, -1, +1, -1]` (e.g., step 1: B↓1, C↑1, D↓1).  
    - **HIGH (C>D)**: `[0, -1, -1, 0]` (e.g., step 3: B↓1, C↓1, D unchanged).  
    - **LOW (C<D)**: `[0, +1, 0, 0]` (e.g., steps 5,7: B↑1, others unchanged).  

  - **V2 (B-C)**:  
    - **LOW (B<C)**: `[0, -1, 0, +1]` (e.g., steps 2,6,8: B↓1, D↑1).  

- **Applicability**:  
  - These rules apply when the valve’s assigned tanks (V2: B-C; V3: C-D) are compared. Changes are applied to all four tanks simultaneously, with clamping to zero if negative.  

- **Unresolved Cases**:  
  - **V2 (EQUAL or HIGH)**: Not tested in this trajectory (e.g., B=C or B>C).  
  - **V1**: Not used in this trajectory.  

**Evidence**:  
- Trajectory H09 confirms V3’s behavior across all comparison cases and V2’s behavior in the LOW case.  
- Clamping is implicit (e.g., step 4: B=0 → no further decrease).  

**Conclusion**:  
Use the observed vectors for V2 (LOW) and V3 (EQUAL/HIGH/LOW) in future tasks. Assume other cases (V2: EQUAL/HIGH) require further testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Valve Actions

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A=B):** Decreases A by 1, increases B by 1, and leaves C/D unchanged.  
     *Observed in H11 step 1: [5,5,9,2] → [4,6,9,2].*
   - **LOW (A < B):** Increases A by 1, decreases B by 1, and increases D by 1.  
     *Observed in H11 step 3: [4,5,8,2] → [5,4,8,3].*

2. **V3 (C-D):**
   - **HIGH (C > D):** Decreases C by 1 and B by 1, leaving A/D unchanged.  
     *Observed in H11 step 2: [4,6,9,2] → [4,5,8,2].*

3. **V2 (B-C):**
   - **LOW (B < C):** Decreases B by 1, increases D by 1, leaving A/C unchanged.  
     *Observed in H11 step 4: [5,4,8,3] → [5,3,8,4].*

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **HIGH (A > B)** or other side effects (e.g., changes to C/D).
- **V2 (B-C):** No evidence for **EQUAL (B=C)** or **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **EQUAL (C=D)** or **LOW (C < D)**.

**Key Insight:**  
Valve actions may affect non-connected tanks (e.g., V1 altering D). These rules apply only to the observed cases in **H11**. Other scenarios remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H12:**

1. **V2 (B vs C) - EQUAL Case**  
   - When B = C:  
     `[A+1, B-1, C+0, D+1]`  
     *Observed in step 1: [7,3,3,3] → [8,2,3,4].*

2. **V2 (B vs C) - HIGH Case**  
   - When B > C:  
     `[A+0, B+0, C+0, D-1]`  
     *Observed in step 4: [8,4,3,4] → [8,4,3,3].*

3. **V3 (C vs D) - LOW Case**  
   - When C < D:  
     `[A+0, B+1, C+0, D+0]`  
     *Observed in steps 2–3: [8,2,3,4] → [8,3,3,4] and [8,3,3,4] → [8,4,3,4].*

4. **V1 (A vs B) - HIGH Case**  
   - When A > B:  
     `[A+0, B+1, C+0, D+0]`  
     *Observed in step 5: [8,4,3,3] → [8,5,3,3].*

**Unresolved Cases:**  
- **V2 (B vs C) - LOW Case** (B < C): No evidence provided.  
- **V3 (C vs D) - EQUAL/High Cases**: No evidence provided.  
- **V1 (A vs B) - EQUAL/LOW Cases**: No evidence provided.  

**Applicability:**  
- Rules apply only to the specific comparison cases observed.  
- Unobserved cases (e.g., V2 when B < C) remain untested and cannot be inferred from this trajectory.  

**Trajectory ID:** H12  
**Evidence:** Steps 1–5 confirm the above rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**  
- **V1 (A vs B):** If A > B (HIGH), increase B by 1.  
- **V2 (B vs C):** If B > C (HIGH), decrease D by 1.  
- **V3 (C vs D):** If C > D (HIGH), decrease B and C by 1.  

**Observations:**  
- These rules are confirmed by **trajectory H18**, where:  
  - V2 (B=6 > C=5) reduced D by 1 (step 1).  
  - V3 (C=5 > D=1) reduced B and C by 1 (step 2).  
  - V2 (B=5 > C=4) reduced D by 1 (step 3).  
  - V3 (C=4 > D=0) reduced B and C by 1 (step 4).  
  - V1 (A=8 > B=4) increased B by 1 (step 6).  

**Unresolved Cases:**  
- **EQUAL** or **LOW** comparisons (e.g., B ≤ C for V2) are untested in this trajectory.  
- No evidence rules out alternative behaviors for these cases.  

**Note:** This skill applies only to the observed HIGH cases. Other scenarios require further testing.
</trajectory_skill>