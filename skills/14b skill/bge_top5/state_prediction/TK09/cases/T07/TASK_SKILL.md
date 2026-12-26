<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[0, -1, -1, 0]`  
    *Observed in step 1: A=4, B=8 → B higher. After V1, B decreased by 1, C decreased by 1.*  
- **V2 (B-C comparison):**  
  - **HIGH (B > C):** `[0, +1, -1, +1]`  
    *Observed in steps 3, 6, 7: B=7/8/9, C=1/0/0 → B higher. After V2, B increased by 1, C decreased by 1, D increased by 1.*  
- **V3 (C-D comparison):**  
  - **LOW (C < D):** `[-1, 0, 0, +1]`  
    *Observed in steps 2, 4, 5, 8: C=1/0/0/0, D=6/7/9/12 → D higher. After V3, A decreased by 1, D increased by 1.*  

**Unresolved Cases:**  
- No observations for **EQUAL** comparisons (e.g., A=B, B=C, C=D) or **HIGH** for V1/V3.  
- No data on **LOW** for V2 (B < C).  

**Applicability:**  
- Rules apply only to the tested comparison cases. Other scenarios (e.g., V1 with A=B, V2 with B < C) remain untested and require further evidence.  

**Evidence Source:**  
- Trajectory H04 (steps 1–8). All changes align with the derived rules, confirming their validity in the observed contexts.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Trajectory H09

**Supported Rules:**
1. **V3 (C < D)**: When C is LOW relative to D, opening V3 decreases A by 1 and increases D by 1 (e.g., steps 1, 2, 5, 6 of H09).  
2. **V2 (B > C)**: When B is HIGH relative to C, opening V2 increases B by 1, decreases C by 1, and increases D by 1 (e.g., steps 3, 4, 8 of H09).  
3. **V1 (A < B)**: When A is LOW relative to B, opening V1 decreases B by 1 and decreases C by 1 (e.g., step 7 of H09).  

**Unresolved Cases:**
- Other comparison cases (HIGH, EQUAL) for V1, V2, and V3 are untested in this trajectory.  
- No evidence rules out alternative delta vectors for unobserved scenarios.  

**Observations from H09:**  
- V3’s effect on A and D when C < D is confirmed.  
- V2’s simultaneous changes to B, C, and D when B > C are confirmed.  
- V1’s impact on B and C when A < B is confirmed.  

**Note:** A single trajectory cannot establish universal rules. These conclusions apply only to the observed cases in H09.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Outcomes from Trajectory H11

**Observed Rules (Tested Cases):**  
1. **V2 (B-C EQUAL):**  
   - **Delta:** `[A-1, B0, C+1, D0]`  
   - *Evidence:* Step 1 of H11: `[6,4,4,8]` → `[5,4,5,8]`  

2. **V2 (B < C):**  
   - **Delta:** `[A0, B0, C0, D+1]`  
   - *Evidence:* Step 2 of H11: `[5,4,5,8]` → `[5,4,5,9]`  

3. **V3 (C < D):**  
   - **Delta:** `[A-1, B0, C0, D+1]`  
   - *Evidence:* Step 3 of H11: `[5,4,5,9]` → `[4,4,5,10]`  

4. **V1 (A = B):**  
   - **Delta:** `[A0, B0, C-1, D0]`  
   - *Evidence:* Step 4 of H11: `[4,4,5,10]` → `[4,4,4,10]`  

**Unresolved Cases:**  
- **V2 (B > C):** No observed data.  
- **V1 (A ≠ B):** Not tested (e.g., HIGH/LOW cases).  
- **V3 (C = D or C > D):** Not tested.  

**Conclusion:**  
The tested rules align with the trajectory’s steps. Untested scenarios (e.g., V2 in HIGH, V1 in LOW) remain **plausible but unconfirmed**. Avoid assuming universal rules from single examples.  

---  
*Trajectory ID: H11*  
*Observations: Steps 1–4 confirm deltas for V2 (EQUAL/LOW), V3 (LOW), and V1 (EQUAL).*
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
1. **V1 (A-B) in LOW (A < B):**  
   - **Change Vector:** `[0, -1, 0, 0]`  
   - **Evidence:** Trajectory **H18**, step 1: `before = [7,9,10,2]` → `after = [7,8,9,2]`.  
   - **Explanation:** When A < B, opening V1 decreases B by 1.

2. **V2 (B-C) in LOW (B < C):**  
   - **Change Vector:** `[0, 0, 0, +1]`  
   - **Evidence:** Trajectory **H18**, steps 2–5: `before = [7,8,9,2]` → `after = [7,8,9,3]` (repeated +1 to D).  
   - **Explanation:** When B < C, opening V2 increases D by 1.

3. **V3 (C-D) in HIGH (C > D):**  
   - **Change Vector:** `[0, 0, +1, 0]`  
   - **Evidence:** Trajectory **H18**, step 6: `before = [7,8,9,6]` → `after = [7,8,10,6]`.  
   - **Explanation:** When C > D, opening V3 increases C by 1.

**Unresolved Cases:**  
- No evidence for **V1** in EQUAL or HIGH cases.  
- No evidence for **V2** in EQUAL or HIGH cases.  
- No evidence for **V3** in EQUAL or LOW cases.  

**Conclusion:**  
These rules are supported by the observed steps in **H18**. Other cases remain untested and require further data to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V2 (B and C) in LOW (B < C):**  
   - Delta: `[0, 0, 0, +1]`  
   - Observed in steps: 1, 5, 6.  
   - **Effect:** Only D increases by 1.  

2. **V3 (C and D) in LOW (C < D):**  
   - Delta: `[-1, 0, 0, +1]`  
   - Observed in steps: 2, 3.  
   - **Effect:** A decreases by 1, D increases by 1.  

3. **V1 (A and B) in LOW (A < B):**  
   - Delta: `[0, -1, +1, 0]`  
   - Observed in step: 4.  
   - **Effect:** B decreases by 1, C increases by 1.  

4. **V1 (A and B) in EQUAL (A = B):**  
   - Delta: `[0, 0, -1, 0]`  
   - Observed in step: 7.  
   - **Effect:** C decreases by 1.  

**Unresolved Cases:**  
- **V2 in HIGH (B > C):** No data.  
- **V2 in EQUAL (B = C):** No data.  
- **V1 in HIGH (A > B):** No data.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** No data.  

**Applicability:**  
- Use observed rules for their specific comparison cases.  
- Avoid assumptions for untested scenarios (e.g., V2 when B ≥ C).  

**Trajectory Evidence:**  
- Trajectory `H19` confirms the above rules via steps 1–7.  
- No conflicts in observed outcomes.  

**Note:** This skill applies only to the valve-comparison cases explicitly tested in `H19`.
</trajectory_skill>