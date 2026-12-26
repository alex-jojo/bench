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

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** (A = B): `[0, -1, -1, 0]` (observed in step 1).  
  - **HIGH** (A > B): `[1, 0, -1, 1]` (observed in step 3).  
- **V2 (B-C):**  
  - **EQUAL** (B = C): `[1, 0, 0, 0]` (observed in step 2).  
  - **HIGH** (B > C): `[0, 0, +1, -1]` (observed in step 5).  
- **V3 (C-D):**  
  - **LOW** (C < D): `[0, +1, 0, -1]` (observed in steps 4 and 6).  

**Unresolved Cases:**  
- **V1** when **LOW** (A < B) and **V2** when **LOW** (B < C) are untested.  
- **V3** when **EQUAL** (C = D) or **HIGH** (C > D) are untested.  

**Observations:**  
Trajectory H07 confirms the rules above via step-by-step transitions. For example, opening **V1** when A = B reduces B and C by 1 (step 1), while opening **V2** when B = C increases A by 1 (step 2).  

**Limitations:**  
No evidence rules out alternative deltas for untested comparison cases (e.g., V1 on LOW). Always/never claims cannot be made without further data.  

**Applicability:**  
Use these deltas for the observed comparison cases. For untested cases, apply caution or gather additional evidence.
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

<trajectory_skill id="H20">


### Provisional Skill: Valve Action Rules from Trajectory H20

**Supported Rules:**
- **V1 (A-B)**: When **A > B** (HIGH), the change is **[+1, 0, -1, +1]**.  
  *Observed in steps 1, 2, 5.*  
- **V2 (B-C)**: When **B > C** (HIGH), the change is **[0, 0, +1, -1]**.  
  *Observed in steps 6, 7.*  
- **V3 (C-D)**: When **C < D** (LOW), the change is **[0, +1, 0, -1]**.  
  *Observed in steps 3, 4, 8.*  

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **EQUAL** (A=B) or **LOW** (A < B).  
- **V2 (B-C)**: No evidence for **EQUAL** (B=C) or **LOW** (B < C).  
- **V3 (C-D)**: No evidence for **EQUAL** (C=D) or **HIGH** (C > D).  

**Evidence Context:**
- The trajectory only tested **HIGH** for V1/V2 and **LOW** for V3. Other cases remain untested.  
- No contradictions in observed rules (e.g., consistent deltas across repeated actions).  

**Limitations:**
- Cannot generalize beyond observed comparison cases.  
- No data to infer behavior for EQUAL or reverse comparisons.
</trajectory_skill>