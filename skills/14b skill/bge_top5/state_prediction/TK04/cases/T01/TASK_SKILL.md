<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B comparison):** When A > B (HIGH), applying V1 increases A by 1, decreases C by 1, and increases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 2 and 6 confirm this pattern.)*

- **V2 (B-C comparison):** When B < C (LOW), applying V2 increases D by 1. All other tanks remain unchanged.  
  *(Trajectory H08 steps 4 and 5 confirm this pattern.)*

- **V3 (C-D comparison):** When C < D (LOW), applying V3 increases A by 1, increases C by 1, and decreases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 1 and 3 confirm this pattern.)*

**Unresolved Cases:**  
- No evidence exists for V1 in EQUAL or LOW cases, or for V2/V3 in HIGH or EQUAL cases.  
- The trajectory does not test scenarios where valve actions might fail (e.g., negative deltas leading to zeroing).  

**Applicability:**  
These rules apply strictly to the observed comparison cases in the provided trajectory. Other scenarios require further testing.  

**Citations:**  
- Trajectory H08 steps 1, 2, 3, 4, 5, 6.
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

<trajectory_skill id="H10">


### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A-B Valve):** When **A is LOW** relative to B (A < B), opening V1 increases **B by +1** and leaves A, C, D unchanged.  
   - Evidence: Steps 2-4 of H10 (B increments from 8 → 11 while A remains 5).

2. **V2 (B-C Valve):** When **B is EQUAL** to C (B = C), opening V2 increases **B and C by +1** each.  
   - Evidence: Step 1 of H10 (B and C both increase from 7 → 8).

**Unresolved Cases:**  
- No evidence for V1 when A is HIGH or EQUAL to B.  
- No evidence for V2 when B is HIGH or LOW relative to C.  
- No evidence for V3 (C-D Valve) in this trajectory.

**Applicability:**  
- Use the observed rules for V1 (LOW case) and V2 (EQUAL case) in future tasks.  
- Avoid assuming rules for untested cases (e.g., V1 with A ≥ B, V2 with B ≠ C).  

**Cited Trajectory:** H10 (steps 1–4).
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