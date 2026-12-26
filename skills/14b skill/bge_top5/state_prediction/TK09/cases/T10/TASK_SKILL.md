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

<trajectory_skill id="H13">


### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H13:**
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     - `delta = [0, -1, +1, +1]`  
     - *Example:* Initial `[8,6,3,3]` → After V1: `[8,5,4,4]`  
2. **V2 (B-C):**  
   - **HIGH (B > C):**  
     - `delta = [0, +1, -1, +1]`  
     - *Examples:*  
       - `[8,5,4,4]` → `[8,6,3,5]`  
       - `[8,7,2,6]` → `[8,8,1,7]` (hypothetical)  
3. **V3 (C-D):**  
   - **LOW (C < D):**  
     - `delta = [-1, 0, 0, +1]`  
     - *Examples:*  
       - `[8,7,2,6]` → `[7,7,2,7]`  
       - `[7,8,1,8]` → `[6,8,1,9]`  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons (e.g., V1 when A = B, V2 when B = C, V3 when C = D).  
- No evidence for **LOW** (A < B) or **EQUAL** (B = C) for V1/V2.  
- No evidence for **HIGH** (C > D) for V3.  

**Applicability:**  
- The observed rules apply to the specific comparison cases seen in H13.  
- Other cases (e.g., EQUAL, reverse comparisons) require further testing.  

**Note:** Trajectory H13 confirms the effects of V1 (HIGH), V2 (HIGH), and V3 (LOW) but does not rule out alternative behaviors for untested scenarios.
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

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Trajectory H20

**Established Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply delta `[-1, -1, +1, 0]` (Observed in steps 1 and 6).
   - **HIGH (C > D):** Apply delta `[0, 0, +1, 0]` (Observed in steps 2 and 7).

2. **V2 (B-C comparison):**
   - **LOW (B < C):** Apply delta `[0, 0, 0, +1]` (Observed in steps 3 and 5).

3. **V1 (A-B comparison):**
   - **HIGH (A > B):** Apply delta `[0, -1, +1, +1]` (Observed in steps 4 and 8).

**Unresolved Cases:**
- **V1:** No evidence for EQUAL (A = B) or LOW (A < B) cases.
- **V2:** No evidence for EQUAL (B = C) or HIGH (B > C) cases.
- **V3:** No evidence for LOW (C < D) case.

**Notes:**
- The observed rules align with the trajectory steps (e.g., step 1: V3 EQUAL → [-1, -1, +1, 0]; step 3: V2 LOW → [0, 0, 0, +1]).
- Unresolved cases (e.g., V1 EQUAL, V3 LOW) remain untested and require further data to confirm or refute.
</trajectory_skill>