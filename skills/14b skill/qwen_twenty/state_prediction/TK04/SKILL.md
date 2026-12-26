<trajectory_skill id="H01">


### Skill: Valve Action Effects from Trajectory H01

**Observed Rules:**
- **V3 (C-D):**  
  - **EQUAL (C=D):** `[0, 0, 0, +1]` (e.g., step 1: D increases by 1).  
  - **LOW (C < D):** `[+1, 0, +1, -1]` (e.g., step 5: A and C increase by 1, D decreases by 1).  
- **V2 (B-C):**  
  - **HIGH (B > C):** `[+1, -1, +1, 0]` (e.g., step 2: A and C increase by 1, B decreases by 1).  
  - **LOW (B < C):** `[0, 0, 0, +1]` (e.g., step 3: D increases by 1).  
- **V1 (A-B):**  
  - **HIGH (A > B):** `[+1, 0, -1, +1]` (e.g., step 4: A and D increase by 1, C decreases by 1).  

**Unresolved Cases:**  
- **V3 (C-D):** No evidence for **HIGH (C > D)**.  
- **V2 (B-C):** No evidence for **EQUAL (B=C)**.  
- **V1 (A-B):** No evidence for **EQUAL (A=B)** or **LOW (A < B)**.  

**Evidence Context:**  
Trajectory H01 confirms the above rules through steps 1–5. For example, step 2 (V2, HIGH) and step 3 (V2, LOW) validate distinct deltas for V2. Step 5 (V3, LOW) demonstrates a non-trivial change vector.  

**Limitations:**  
Unobserved comparison cases (e.g., V3 HIGH) remain untested. No single trajectory establishes universal rules, so alternative explanations for untested cases are preserved.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**

1. **V1 (A-B):**  
   - **LOW (A < B):** `[0, +1, 0, 0]` (e.g., step 1: A=5, B=6 → B increases by 1).  
   - **EQUAL (A == B):** `[-1, 0, +1, 0]` (e.g., steps 3 and 5: A and B equal → A decreases by 1, C increases by 1).  
   - **Untested:** HIGH (A > B) case.

2. **V2 (B-C):**  
   - **HIGH (B > C):** `[+1, -1, +1, 0]` (e.g., step 2: B=7, C=2 → A increases by 1, B decreases by 1, C increases by 1).  
   - **EQUAL (B == C):** `[0, +1, +1, 0]` (e.g., step 6: B=5, C=5 → B and C increase by 1).  
   - **Untested:** LOW (B < C) case.

3. **V3 (C-D):**  
   - **HIGH (C > D):** `[0, -1, 0, +1]` (e.g., step 4: C=4, D=2 → B decreases by 1, D increases by 1).  
   - **Untested:** EQUAL (C == D) and LOW (C < D) cases.

**Applicability:**  
- Rules are confirmed by trajectory H02’s successful outcome (`reward: 1`).  
- Unresolved cases (e.g., V1 HIGH, V2 LOW, V3 EQUAL/LOW) remain untested and require further evidence.  

**Caveat:** A single trajectory cannot establish universal rules. Alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Skill: Valve Action Effects from Trajectory H03

**Observed Rules:**
1. **V1 (A-B comparison) when HIGH (A > B):**  
   - `delta = [1, 0, -1, 1]`  
   - **Applies to:** A increases by 1, B unchanged, C decreases by 1, D increases by 1.  
   - **Evidence:** Steps 1, 3, 6 of H03.

2. **V3 (C-D comparison) when LOW (C < D):**  
   - `delta = [1, 0, 1, -1]`  
   - **Applies to:** A increases by 1, B unchanged, C increases by 1, D decreases by 1.  
   - **Evidence:** Steps 2, 4, 5 of H03.

3. **V2 (B-C comparison) when HIGH (B > C):**  
   - `delta = [1, -1, 1, 0]`  
   - **Applies to:** A increases by 1, B decreases by 1, C increases by 1, D unchanged.  
   - **Evidence:** Step 7 of H03.

**Unresolved Cases:**  
- No observations for V1 (EQUAL, LOW), V2 (EQUAL, LOW), or V3 (EQUAL, HIGH).  
- **Untested possibilities:** These cases could have different delta rules, but the evidence does not rule them out.  

**Applicability:**  
- The rules above are supported by the trajectory H03.  
- Other scenarios require further testing to confirm or refute these patterns.
```
</trajectory_skill>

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

<trajectory_skill id="H06">


### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H06:**

1. **V2 (B-C valve) in LOW (B < C):**  
   - **Change vector:** `[0, 0, 0, +1]`  
   - **Effect:** Increases **D** by 1.  
   - **Evidence:** Steps 1, 3, 4 (B < C, D increases by 1).

2. **V3 (C-D valve) in HIGH (C > D):**  
   - **Change vector:** `[0, -1, 0, +1]`  
   - **Effect:** Decreases **B** by 1, increases **D** by 1.  
   - **Evidence:** Step 2 (C=9 > D=7, B drops to 4, D rises to 8).

3. **V1 (A-B valve) in HIGH (A > B):**  
   - **Change vector:** `[+1, 0, -1, +1]`  
   - **Effect:** Increases **A** by 1, decreases **C** by 1, increases **D** by 1.  
   - **Evidence:** Step 5 (A=6 > B=4, A→7, C→8, D→11).

**Unresolved Cases:**  
- No data exists for other comparison cases (EQUAL, HIGH) for V1, V2, or V3.  
- No evidence for V2 in EQUAL (B=C) or HIGH (B > C) cases.  

**Application Guidance:**  
- Use observed vectors for **V2 (LOW)**, **V3 (HIGH)**, and **V1 (HIGH)**.  
- Avoid assuming rules for untested cases (e.g., V2 in HIGH, V1 in LOW).  

**Trajectory ID:** H06  
**Key Observations:**  
- D consistently increases in all steps, often tied to valve actions.  
- B decreases only when V3 is opened in HIGH (C > D).  
- C decreases only when V1 is opened in HIGH (A > B).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Delta Rules from Trajectory H07

**Supported Rules:**
- **V2 (B-C) HIGH (B > C):** `[+1, -1, +1, 0]`  
  Observed in step H07-1 (before: [9,8,6,4] → after: [10,7,7,4]) and step H07-4 (before: [11,8,7,5] → after: [12,7,8,5]).
- **V2 (B-C) EQUAL (B = C):** `[0, +1, +1, 0]`  
  Observed in step H07-2 (before: [10,7,7,4] → after: [10,8,8,4]).
- **V1 (A-B) HIGH (A > B):** `[+1, 0, -1, +1]`  
  Observed in step H07-3 (before: [10,8,8,4] → after: [11,8,7,5]) and step H07-6 (before: [12,6,8,6] → after: [13,6,7,7]).
- **V3 (C-D) HIGH (C > D):** `[0, -1, 0, +1]`  
  Observed in step H07-5 (before: [12,7,8,5] → after: [12,6,8,6]).

**Applicability:**
- These rules apply when the specified valve is opened **exactly once** and the comparison between its assigned tanks matches the observed case (HIGH, EQUAL).
- Trajectory H07 confirms that these deltas, when applied simultaneously and clamped to ≥0, achieve the goal state.

**Unresolved Cases:**
- **V1 (A-B) LOW (A < B):** Not tested in this trajectory. No evidence supports or rules out a specific delta.
- **V3 (C-D) EQUAL (C = D) or LOW (C < D):** Not tested. No evidence for these cases.
- **V2 (B-C) LOW (B < C):** Not tested. No evidence for this case.

**Conclusion:**  
Use the observed delta vectors for V1, V2, and V3 in their respective HIGH/EQUAL comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 LOW, V3 EQUAL/LOW, V2 LOW). Trajectory H07 validates these specific rules but does not generalize to all possible comparison states.
</trajectory_skill>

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

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
1. **V2 (B-C) in HIGH (B > C):**  
   - **Delta:** `[+1, -1, +1, 0]`  
   - **Effect:** A↑1, B↓1, C↑1, D unchanged.  
   - **Evidence:** Step 1: `[4,3,2,3]` → `[5,2,3,3]`.  

2. **V2 (B-C) in LOW (B < C):**  
   - **Delta:** `[0, 0, 0, +1]`  
   - **Effect:** D↑1, others unchanged.  
   - **Evidence:** Step 4: `[7,2,3,3]` → `[7,2,3,4]`.  

3. **V1 (A-B) in HIGH (A > B):**  
   - **Delta:** `[+1, 0, -1, +1]`  
   - **Effect:** A↑1, C↓1, D↑1, B unchanged.  
   - **Evidence:** Step 2: `[5,2,3,3]` → `[6,2,2,4]`.  

4. **V3 (C-D) in LOW (C < D):**  
   - **Delta:** `[+1, 0, +1, -1]`  
   - **Effect:** A↑1, C↑1, D↓1, B unchanged.  
   - **Evidence:** Step 3: `[6,2,2,4]` → `[7,2,3,3]`.  

**Unresolved Cases:**  
- **EQUAL comparisons** for any valve (e.g., V1 when A=B, V2 when B=C, V3 when C=D) are **untested** in this trajectory.  
- **Other valve-comparison combinations** (e.g., V1 in LOW, V3 in HIGH) are **not observed** here.  

**Conclusion:**  
The trajectory confirms specific valve-comparison rules but does not rule out alternative effects for untested cases. Apply observed deltas only when the comparison case matches.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
# Skill: Valve Action Effects from Trajectory H12

## Supported Rules
- **V1 (A-B comparison):**
  - **EQUAL (A=B):** Decreases A by 1, increases C by 1.  
    *(Observed in H12 step 1: [7,7,10,10] → [6,7,11,10])*  
  - **LOW (A < B):** Increases B by 1.  
    *(Observed in H12 steps 2 and 5: [6,7,11,10] → [6,8,11,10] and [6,7,11,12] → [6,8,11,12])*  

- **V3 (C-D comparison):**
  - **HIGH (C > D):** Decreases B by 1, increases D by 1.  
    *(Observed in H12 step 3: [6,8,11,10] → [6,7,11,11])*  
  - **EQUAL (C=D):** Increases D by 1.  
    *(Observed in H12 step 4: [6,7,11,11] → [6,7,11,12])*  

## Unresolved Cases
- **V1 (HIGH case, A > B):** No observed data in H12.  
- **V2 (B-C comparison):** No actions on V2 in H12.  
- **V3 (LOW case, C < D):** No observed data in H12.  

## Notes
- Rules apply only to the specific comparison cases and valves tested in H12.  
- Other possibilities (e.g., V1 HIGH, V2 cases, V3 LOW) remain untested and require further evidence.
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
- **V1 (A-B valve):**  
  - When **A is LOW** (A < B), opening V1 increases B by 1.  
    *Evidence: Steps 2–4 (H13) show B increases by 1 each time A=2 < B=8/9/10/11.*  

- **V2 (B-C valve):**  
  - When **B and C are EQUAL** (B = C), opening V2 increases B and C by 1.  
    *Evidence: Step 1 (H13) transitions [2,7,7,2] → [2,8,8,2] (B=C=7 → B=C=8).*  
  - When **B is HIGH** (B > C), opening V2 increases A and C by 1, decreases B by 1.  
    *Evidence: Step 5 (H13) transitions [2,11,8,2] → [3,10,9,2] (B=11 > C=8 → A=3, B=10, C=9).*  

**Unresolved Cases:**  
- **V2 when B is LOW** (B < C): No observed evidence (trajectory never tests this scenario).  
- **V3 (C-D valve):** No actions involving V3 in this trajectory; rules for V3 are untested.  

**Applicability:**  
- The rules apply **only to the observed comparison cases** (V1: A< B; V2: B=C or B> C).  
- Other scenarios (e.g., V2 with B < C) remain unverified and may follow different rules.  

**Trajectory Reference:**  
- **H13** demonstrates these rules in steps 1–6, but the budget was exhausted before reaching the goal.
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

<trajectory_skill id="H16">


### Skill: Valve Operation Rules from Trajectory H16

**Supported Rules:**  
- **V1 (A-B)**: When **HIGH** (A > B), apply delta `[+1, 0, -1, +1]`.  
- **V2 (B-C)**: When **HIGH** (B > C), apply delta `[+1, -1, +1, 0]`.  
- **V3 (C-D)**: When **HIGH** (C > D), apply delta `[0, -1, 0, +1]`.  

**Applicability:**  
These rules are derived from the observed steps in trajectory **H16**, where each valve was opened in the **HIGH** comparison case. The changes in levels strictly followed the above delta vectors.  

**Unresolved Cases:**  
- **EQUAL** or **LOW** comparison cases for any valve are **untested** in this trajectory. No evidence rules them out, but they cannot be generalized from this data.  

**Observations:**  
- Trajectory H16 used the above rules correctly in all steps, but failed to reach the goal. The steps are consistent with the valve rules inferred.  

**Note:** A single trajectory cannot confirm or refute rules for untested comparison cases (e.g., EQUAL or LOW). Alternative explanations for those cases remain possible.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects from Trajectory H17

**Observed Rules:**
1. **V2 (B-C comparison):**
   - **EQUAL**: Opens when B = C. Adds +1 to B and C.  
     *Example*: H17 Step 1: `[10,2,2,9]` → `[10,3,3,9]` (delta: `[0, +1, +1, 0]`).
   - **HIGH (B > C)**: Opens when B > C. Adds +1 to A, -1 to B, +1 to C.  
     *Example*: H17 Step 5: `[12,4,2,11]` → `[13,3,3,11]` (delta: `[+1, -1, +1, 0]`).

2. **V1 (A-B comparison):**
   - **HIGH (A > B)**: Opens when A > B. Adds +1 to A, -1 to C, +1 to D.  
     *Example*: H17 Step 3: `[10,4,4,9]` → `[11,4,3,10]` (delta: `[+1, 0, -1, +1]`).

**Unresolved Cases:**
- **V1** and **V3** rules for EQUAL/LOW comparisons are untested in this trajectory.
- **V3** (C-D comparison) has no observed actions in H17.

**Conclusion:**  
The observed rules apply to V2 (EQUAL/HIGH) and V1 (HIGH) in H17. Other valve/comparison scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Trajectory H18

**Observed Rules:**
1. **V1 (A-B comparison):**
   - **HIGH (A > B):** `[+1, 0, -1, +1]`  
     *Evidence:* Step 3 (before: [11,7,7,6] → after: [12,7,6,7]).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** `[0, +1, +1, 0]`  
     *Evidence:* Step 2 (before: [11,6,6,6] → after: [11,7,7,6]).
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Evidence:* Step 4 (before: [12,7,6,7] → after: [13,6,7,7]).

3. **V3 (C-D comparison):**
   - **LOW (C < D):** `[+1, 0, +1, -1]`  
     *Evidence:* Step 1 (before: [10,6,5,7] → after: [11,6,6,6]) and Step 6 (before: [13,6,7,8] → after: [14,6,8,7]).
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Evidence:* Step 5 (before: [13,6,7,7] → after: [13,6,7,8]).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for LOW (A < B) or EQUAL (A = B).
- **V2 (B-C):** No evidence for LOW (B < C).
- **V3 (C-D):** No evidence for HIGH (C > D).

**Conclusion:**  
The observed rules apply to the tested comparison cases in trajectory H18. Untested cases (e.g., V1's LOW/EQUAL, V2's LOW, V3's HIGH) remain possible but cannot be confirmed by this data.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Effects Based on Tank Comparisons

**Observed Rules:**  
- **V1 (A-B):** When A < B (LOW), B increases by 1.  
  - Example: Trajectory H19, step 2: [3,8,11,8] → [3,9,11,8].  
- **V2 (B-C):** When B < C (LOW), D increases by 1.  
  - Example: Trajectory H19, steps 1, 3–5: [3,8,11,7] → [3,8,11,8], etc.  
- **V3 (C-D):** When C == D (EQUAL), D increases by 1.  
  - Example: Trajectory H19, step 6: [3,9,11,11] → [3,9,11,12].  

**Applicability:**  
These rules apply to the observed comparison cases in the provided trajectory. The changes are applied **simultaneously** to all four tanks, with unmentioned tanks unchanged and negative levels clamped to zero.  

**Unresolved Cases:**  
- **V1 (A-B):** Effects for A > B (HIGH) or A == B (EQUAL) are untested.  
- **V2 (B-C):** Effects for B > C (HIGH) or B == C (EQUAL) are untested.  
- **V3 (C-D):** Effects for C > D (HIGH) or C < D (LOW) are untested.  

**Evidence:**  
- Trajectory H19 confirms the rules for the observed cases.  
- No evidence contradicts these rules in the provided data.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations (e.g., valve-specific deltas for other comparison cases) remain possible.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Behavior Based on Comparison Cases

**Observed Rules:**
1. **V2 (B-C):**  
   - **HIGH (B > C):** `[+1, -1, +1, 0]` (A↑, B↓, C↑, D unchanged).  
     *Evidence:* Trajectory H20 steps 1, 5.  
   - **LOW (B < C):** `[0, 0, 0, +1]` (D↑ only).  
     *Evidence:* Trajectory H20 steps 6–8.  
   - **EQUAL (B = C):** Unobserved; no rule established.  

2. **V1 (A-B):**  
   - **LOW (A < B):** `[0, +1, 0, 0]` (B↑ only).  
     *Evidence:* Trajectory H20 step 2.  
   - **HIGH (A > B) or EQUAL:** Unobserved; no rule established.  

3. **V3 (C-D):**  
   - **HIGH (C > D):** `[0, -1, 0, +1]` (B↓, D↑).  
     *Evidence:* Trajectory H20 steps 3–4.  
   - **LOW (C < D) or EQUAL:** Unobserved; no rule established.  

**Unresolved Cases:**  
- No evidence for EQUAL comparisons (e.g., V2 when B = C).  
- No evidence for HIGH comparisons (e.g., V1 when A > B).  

**Constraints:**  
- Changes are applied simultaneously; negative levels are clamped to 0.  
- Rules are provisional; single examples do not confirm universal behavior.  

**Trajectory IDs:** H20 (steps 1–8).
</trajectory_skill>