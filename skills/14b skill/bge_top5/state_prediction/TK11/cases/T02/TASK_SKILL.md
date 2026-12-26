<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Observations

**Supported Rules:**
- **V1 (A-B Valve):**
  - **EQUAL (A = B):** Decrease A by 1, increase B by 1 (e.g., `[-1, +1, 0, 0]`). Observed in trajectory **H05** (step 1).
  - **LOW (A < B):** Increase A by 1, decrease B by 1 (e.g., `[+1, -1, 0, 0]`). Observed in trajectory **H05** (step 3).

- **V2 (B-C Valve):**
  - **HIGH (B > C):** Decrease C by 1 (e.g., `[0, 0, -1, 0]`). Observed in trajectory **H05** (step 2).

**Unresolved Case:**
- **V3 (C-D Valve):** No consistent rule is established due to conflicting data. In trajectory **H05** (step 4), opening V3 with **LOW (C < D)** should affect C and D, but the observed change (B increases) contradicts this. This may indicate a data inconsistency or untested behavior for V3.

**Evidence Summary:**
- Trajectory **H05** confirms V1 and V2 rules under specific comparison cases.
- V3's behavior remains ambiguous due to inconsistent results in **H05** (step 4). Alternative explanations (e.g., valve mislabeling or data entry error) are possible but not confirmed.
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

<trajectory_skill id="H14">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, opening V1 increases **B by +1**.  
  *Evidence:* Trajectory H14 steps 3-6 (e.g., [7,2,4,10] → [7,3,4,10], [7,3,4,10] → [7,4,4,10], etc.).
  
- **V2 (B-C):**  
  - **B = C (EQUAL):** Opens V2 → **A +1, B -1, D +1**.  
    *Evidence:* Step 1 of H14 ([6,4,4,8] → [7,3,4,9]).  
  - **B < C (LOW):** Opens V2 → **B -1, D +1**.  
    *Evidence:* Step 2 of H14 ([7,3,4,9] → [7,2,4,10]).  
  - **B > C (HIGH):** Opens V2 → **D -1**.  
    *Evidence:* Step 6 of H14 ([7,5,4,10] → [7,5,4,9]).  

**Unresolved Cases:**  
- V1's **EQUAL** (A=B) and **LOW** (A < B) scenarios are untested in this trajectory.  
- V3 (C-D) rules are not observed in the provided data.  

**Applicability:**  
The rules above apply to the observed comparison cases in H14. Unobserved cases remain hypotheses.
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