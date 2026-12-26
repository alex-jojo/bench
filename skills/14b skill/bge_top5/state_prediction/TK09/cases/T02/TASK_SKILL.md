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