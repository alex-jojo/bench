<trajectory_skill id="H04">


### Skill: Valve Operation Rules Based on Tank Comparisons

**Observed Rules (from trajectory H04):**  
1. **V1 (A-B):**  
   - When **A > B** (HIGH), apply `[+1, 0, -1, +1]`.  
   - *Unobserved cases:* EQUAL (A=B) or LOW (A < B).  

2. **V2 (B-C):**  
   - When **B > C** (HIGH), apply `[+1, -1, +1, 0]`.  
   - When **B = C** (EQUAL), apply `[0, +1, +1, 0]`.  
   - When **B < C** (LOW), apply `[0, 0, 0, 0]`.  

3. **V3 (C-D):**  
   - When **C > D** (HIGH), apply `[0, -1, 0, +1]`.  
   - When **C < D** (LOW), apply `[0, 0, 0, -1]`.  
   - *Unobserved case:* EQUAL (C=D).  

**Applicability & Evidence:**  
- The rules above are confirmed by the steps in **trajectory H04**, where each valve action matched the observed changes.  
- **Untested possibilities:** V1 with EQUAL/LOW comparisons, and V3 with EQUAL comparisons. These cases cannot be ruled out or confirmed based on this trajectory alone.  

**Example:**  
In step 1 of H04, V2 was opened when B=C (EQUAL), resulting in `[0, +1, +1, 0]`. In step 5, V2 was opened when B > C (HIGH), applying `[+1, -1, +1, 0]`.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the evidence provided.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Trajectory H05

**Observed Rules:**
1. **V1 (A-B valve)**: When **A = B** (EQUAL), the change vector is **[-1, 0, +1, 0]**.  
   - **A decreases by 1**, **C increases by 1**.  
   - *Evidence*: Step 2 of trajectory H05.

2. **V2 (B-C valve)**: When **B < C** (LOW), the change vector is **[0, 0, 0, +1]**.  
   - **D increases by 1**.  
   - *Evidence*: Step 4 of trajectory H05.

3. **V3 (C-D valve)**: When **C = D** (EQUAL), the change vector is **[0, 0, 0, +1]**.  
   - **D increases by 1**.  
   - *Evidence*: Steps 1 and 3 of trajectory H05.

**Applicability and Unresolved Cases:**
- These rules apply **only to the observed comparison cases** in the provided trajectory.  
- **Untested possibilities**:  
  - V1 behavior when A > B (HIGH) or A < B (LOW).  
  - V2 behavior when B = C (EQUAL) or B > C (HIGH).  
  - V3 behavior when C > D (HIGH) or C < D (LOW).  
- **No evidence rules out** these untested scenarios. A single trajectory cannot establish universal rules for all cases.  

**Conclusion**: The observed rules are specific to the comparison cases seen in H05. Future tasks should verify these patterns with additional data.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H09:**

1. **V1 (A-B Valve):**  
   - **If A < B (LOW):** Increases B by 1.  
     *Evidence:* Steps 1, 3, 4 (e.g., `[4,8,8,4]` → `[4,9,8,4]` when A=4 < B=8).

2. **V2 (B-C Valve):**  
   - **If B > C (HIGH):** Decreases B by 1, increases C by 1.  
     *Evidence:* Step 2 (e.g., `[4,9,8,4]` → `[5,8,9,4]` when B=9 > C=8).  
   - **If B = C (EQUAL):** No change.  
     *Evidence:* Step 6 (e.g., `[5,10,10,5]` → `[5,10,10,5]` when B=10 = C=10).

3. **V3 (C-D Valve):**  
   - **If C > D (HIGH):** Decreases B by 1, increases D by 1.  
     *Evidence:* Steps 5, 7, 8 (e.g., `[5,10,9,4]` → `[5,9,9,5]` when C=9 > D=4).

**Unresolved Cases:**  
- **V1 when A > B (HIGH):** Not tested in H09.  
- **V2 when B < C (LOW):** Not tested in H09.  
- **V3 when C < D (LOW) or C = D (EQUAL):** Not tested in H09.

**Conclusion:**  
The observed rules for V1, V2, and V3 apply to their respective comparison cases (LOW/HIGH/EQUAL) based on H09. However, alternative explanations for untested scenarios remain possible.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules from Trajectory H14

**Supported Rules:**
- **V1 (A-B)**: When **A < B** (LOW), increase **B** by 1.  
  *Evidence*: Step 2: `[6,8,12,4]` → `[6,9,12,4]` (B +1).  
- **V2 (B-C)**: When **B < C** (LOW), increase **D** by 1.  
  *Evidence*: Step 1: `[6,8,12,3]` → `[6,8,12,4]` (D +1); Step 7: `[6,7,12,7]` → `[6,7,12,8]` (D +1).  
- **V3 (C-D)**: When **C > D** (HIGH), decrease **B** by 1 and increase **D** by 1.  
  *Evidence*: Steps 3, 5, 6: `[6,9,12,4]` → `[6,8,12,5]`, `[6,9,12,5]` → `[6,8,12,6]`, `[6,8,12,6]` → `[6,7,12,7]` (B -1, D +1).  

**Unresolved Cases:**  
- No observations for **V1** when **A > B** (HIGH) or **A = B** (EQUAL).  
- No observations for **V2** when **B > C** (HIGH) or **B = C** (EQUAL).  
- No observations for **V3** when **C < D** (LOW) or **C = D** (EQUAL).  

**Conclusion:** The rules above apply to the observed conditions in trajectory H14. Other cases remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Delta `[+1, 0, -1, +1]` (observed in steps 3–5).  
   - **Unconfirmed Exception:** Step 7 shows `[+1, 0, 0, 0]` for V1 in HIGH case, which is an untested possibility.  

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** Delta `[+1, -1, +1, 0]` (observed in steps 2 and 6).  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** Delta `[+1, 0, +1, -1]` (observed in steps 1 and 8).  

**Unresolved Cases:**  
- The inconsistency in step 7 (V1 HIGH case) does not contradict the rule but introduces an untested possibility. No evidence rules out alternative deltas for V1 in HIGH cases.  

**Trajectory Evidence:**  
- Steps 3–5 (V1 HIGH) and steps 2,6 (V2 HIGH) confirm consistent deltas.  
- Step 7 (V1 HIGH) shows a divergent delta, indicating the need for further testing.  

This skill applies to the given instance, leveraging observed patterns while acknowledging unresolved edge cases.
</trajectory_skill>