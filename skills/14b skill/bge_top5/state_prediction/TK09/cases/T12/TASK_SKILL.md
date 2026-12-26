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

<trajectory_skill id="H05">


```markdown
### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V1 (A-B valve) when A > B (HIGH):**  
   - B decreases by 1.  
   - C increases by 1.  
   - D increases by 1.  
   - A remains unchanged.  
   *(Observed in steps 1–3 of H05.)*

2. **V2 (B-C valve) when B < C (LOW):**  
   - D increases by 1.  
   - A, B, and C remain unchanged.  
   *(Observed in step 4 of H05.)*

**Applicability:**  
- These rules apply when the specified valve is opened **exactly once** under the observed comparison conditions.  
- The changes are applied **simultaneously** to all four tanks.  

**Unresolved Cases:**  
- **V1 in EQUAL (A = B) or LOW (A < B):** Not tested in H05.  
- **V2 in HIGH (B > C) or EQUAL (B = C):** Not tested in H05.  
- **V3 (C-D valve):** No evidence from H05.  

**Evidence:**  
- Trajectory H05 confirms the rules for V1 (HIGH) and V2 (LOW).  
- Other possibilities remain **untested** and cannot be ruled out based on this data alone.  
```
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