<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V2 (B-C):**  
  - If **B = C** (EQUAL), apply `[+1, 0, 0, 0]` (A increases by 1).  
  - If **B > C** (HIGH), apply `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).  
- **V3 (C-D):**  
  - If **C > D** (HIGH), apply `[0, +1, -1, +1]` (B increases by 1, C decreases by 1, D increases by 1).  
  - If **C < D** (LOW), apply `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).  
- **V1 (A-B):**  
  - If **A > B** (HIGH), apply `[+1, 0, -1, 0]` (A increases by 1, C decreases by 1).  

**Applicability:**  
These rules are derived from **trajectory H01**, where:  
- V2 was opened during **EQUAL** (B=3, C=3) and **HIGH** (B=5, C=2) comparisons.  
- V3 was opened during **HIGH** (C=3, D=2) and **LOW** (C=2, D=3) comparisons.  
- V1 was opened during **HIGH** (A=11, B=5) comparison.  

**Unresolved Cases:**  
- **V2** when **B < C** (LOW) or **C = D** (EQUAL for V3).  
- **V1** when **A < B** or **A = B**.  

**Observation:**  
The trajectory confirms specific delta vectors for tested comparison cases but does not rule out alternative behaviors for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Skill: Valve Action Effects from Trajectory H03

**Supported Rules:**
1. **V1 (A-B):** When A is LOW compared to B (A < B), opening V1 decreases A by 1.  
   - Observed in steps 3 and 4 (before: [4,10,2,2] → [3,10,2,2], and [3,10,2,2] → [2,10,2,2]).

2. **V3 (C-D):**  
   - If C = D (EQUAL), opening V3 increases A by 1.  
     - Observed in steps 1, 2, and 5 (before: [2,10,2,2] → [3,10,2,2], etc.).  
   - If C > D (HIGH), opening V3 increases B by 1, decreases C by 1, and increases D by 1.  
     - Observed in step 7 (before: [3,10,3,1] → [3,11,2,2]).

3. **V2 (B-C):** When B > C (HIGH), opening V2 has no effect on all tanks.  
   - Observed in step 6 (before: [3,10,3,1] → [3,10,3,1]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or HIGH (A > B) scenarios.  
- V2 in EQUAL (B = C) or LOW (B < C) scenarios.  
- V3 in LOW (C < D) scenarios.  

**Evidence:**  
- Trajectory H03 confirms the above rules for tested cases but does not rule out alternative behaviors for untested comparisons.  
- No contradictions in observed transitions.  
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects on Tank Levels

**Observed Rules from Trajectory H08:**

1. **Valve V2 (B & C):**
   - **LOW Case (B < C):**  
     Change vector: `[+1, 0, -1, -1]`  
     *Example:* Step 1: `[4,2,3,9]` → `[5,2,2,8]`  
     *Observation:* Increases A by 1, decreases C and D by 1.
   - **EQUAL Case (B == C):**  
     *Unresolved Case:* Two conflicting observations:  
     - `[+1, 0, 0, 0]` (Step 2: `[5,2,2,8]` → `[6,2,2,8]`)  
     - `[0, 0, 0, 0]` (Step 4: `[7,2,2,8]` → `[7,2,2,8]`)  
     *Conclusion:* The EQUAL case may have variable effects, but `[+1, 0, 0, 0]` is supported by Step 2.

2. **Valve V1 (A & B):**
   - **HIGH Case (A > B):**  
     Change vector: `[+1, 0, -1, +1]`  
     *Example:* Step 3: `[6,2,2,8]` → `[7,2,1,9]`  
     *Observation:* Increases A and D, decreases C.

3. **Valve V3 (C & D):**
   - **LOW Case (C < D):**  
     *Untested Case:* Only observed in Step 5: `[7,3,2,7]` → `[7,3,2,7]` (no change).  
     *Hypothesis:* No effect, but further evidence is needed.

**Unresolved Cases:**  
- V2's EQUAL case behavior (conflicting deltas).  
- V3's effect when C < D (only zero change observed).  

**Applicability:**  
- Supported rules apply to the observed comparison cases.  
- Unresolved cases remain untested and require further data to confirm.  

**Cited Trajectory:**  
- H08: Steps 1–2 (V2 LOW/EQUAL), Step 3 (V1 HIGH), Step 5 (V3 LOW).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
1. **V3 (C and D):**
   - **HIGH (C > D):** `[0, +1, -1, +1]` (B↑1, C↓1, D↑1).  
     *Observed in H15-step1: [10,9,9,8] → [10,10,8,9].*
   - **LOW (C < D):** `[0, +1, 0, -1]` (B↑1, D↓1).  
     *Observed in H15-step2: [10,10,8,9] → [10,11,8,8].*

2. **V2 (B and C):**
   - **HIGH (B > C):** `[0, 0, +1, -1]` (C↑1, D↓1).  
     *Observed in H15-steps3,4,8: e.g., [10,11,8,7] → [10,11,9,6].*

3. **V1 (A and B):**
   - **LOW (A < B):** `[-1, 0, 0, 0]` (A↓1).  
     *Observed in H15-steps5,7: e.g., [10,11,10,6] → [9,11,10,6].*

**Unresolved Case:**  
H15-step6 (V3 HIGH) shows no change (`[9,12,9,7]` → `[9,12,9,7]`), conflicting with the expected `[0, +1, -1, +1]` delta. This may indicate an error in the trajectory or an untested edge case (e.g., zero net change due to constraints).  

**Applicability:**  
- Rules apply to the specified valve's assigned tanks (e.g., V1 affects A and B).  
- Changes are applied simultaneously to all four tanks.  
- Levels are clamped to ≥0.  

**Evidence:**  
- **H15-steps1–2:** V3 HIGH/LOW rules.  
- **H15-steps3–4,8:** V2 HIGH rule.  
- **H15-steps5,7:** V1 LOW rule.  

**Note:** The trajectory does not confirm or refute rules for other comparison cases (e.g., V3 EQUAL, V2 EQUAL, V1 HIGH). Alternative explanations remain possible for unobserved scenarios.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Effects from Observed Trajectory H18

**Supported Rules from Evidence:**
1. **V1 (A-B) when A < B (LOW):**  
   - Decreases A by 1, leaves others unchanged.  
   - Observed in step 4: `[4,10,3,3]` → `[4,10,3,3]` (A: 5 → 4).  

2. **V2 (B-C) when B > C (HIGH):**  
   - Increases C by 1, decreases D by 1, leaves others unchanged.  
   - Observed in steps 2, 5, 6: `[5,9,2,5]` → `[5,9,3,4]`, `[4,10,3,3]` → `[4,10,4,2]`, `[4,10,4,2]` → `[4,10,5,1]`.  

3. **V3 (C-D) when C < D (LOW):**  
   - Increases B by 1, decreases D by 1, leaves others unchanged.  
   - Observed in steps 1, 3: `[5,8,2,6]` → `[5,9,2,5]`, `[5,9,3,4]` → `[5,10,3,3]`.  

**Unresolved Cases:**  
- No data exists for V1 when A > B (HIGH) or A = B (EQUAL).  
- No data exists for V2 when B < C (LOW) or B = C (EQUAL).  
- No data exists for V3 when C > D (HIGH) or C = D (EQUAL).  

**Trajectory Evidence:**  
- All observed changes align with the rules above.  
- Unobserved cases (e.g., V2 on B=C) remain untested and cannot be ruled out.  

**Applicability:**  
- Apply the supported rules only when the comparison case matches the observed conditions.  
- Avoid assuming effects for untested cases.  

**Citations:**  
- Trajectory H18 steps 1–6 (ID: H18).
</trajectory_skill>