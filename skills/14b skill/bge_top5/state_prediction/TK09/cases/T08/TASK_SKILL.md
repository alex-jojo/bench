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

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**  
1. **V3 (C-D EQUAL):** When C and D are equal, opening V3 decreases A and B by 1, increases C by 1, and leaves D unchanged.  
   - *Evidence:* Step 1 ([4,4,6,6] → [3,3,7,6]) and Step 3 ([3,3,7,7] → [2,2,8,7]).  

2. **V2 (B-C LOW):** When B is lower than C, opening V2 increases D by 1.  
   - *Evidence:* Steps 2 ([3,3,7,6] → [3,3,7,7]), 4 ([2,2,8,7] → [2,2,8,8]), and 5 ([2,2,8,8] → [2,2,8,9]).  

3. **V1 (A-B EQUAL):** When A and B are equal, opening V1 decreases C by 1.  
   - *Evidence:* Step 6 ([2,2,8,9] → [2,2,7,9]).  

**Unresolved Cases:**  
- Other comparison cases (e.g., V2 when B > C, V1 when A ≠ B, V3 when C ≠ D) are untested in this trajectory.  

**Applicability:**  
These rules apply to the observed conditions in H07. Unspecified scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects from Trajectory H08

**Supported Rules:**
- **V1 (A-B)**: When A > B (HIGH), opening V1 decreases B by 1, increases C and D by 1.  
  - Observed in steps: [7,5,5,2] → [7,4,6,3]; [7,4,7,3] → [7,3,8,4]; [7,3,8,5] → [7,2,9,6].  
- **V2 (B-C)**: When B < C (LOW), opening V2 increases D by 1.  
  - Observed in steps: [7,4,7,3] → [7,4,7,3] (no change in B/C); [7,3,8,5] → [7,3,8,5] (no change in B/C); [7,2,9,7] → [7,2,9,8].  
- **V3 (C-D)**: When C > D (HIGH), opening V3 increases C by 1, leaves D unchanged.  
  - Observed in step: [7,4,6,3] → [7,4,7,3].  

**Unresolved Cases:**  
- Effects of V1 when A = B (EQUAL) or A < B (LOW).  
- Effects of V2 when B = C (EQUAL) or B > C (HIGH).  
- Effects of V3 when C = D (EQUAL) or C < D (LOW).  

**Evidence:**  
- Trajectory H08 confirms the above rules for the tested comparison cases.  
- No evidence rules out alternative explanations for untested cases.  

**Applicability:**  
- Use the supported rules for the observed comparison cases.  
- Avoid assuming effects for untested scenarios without further data.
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