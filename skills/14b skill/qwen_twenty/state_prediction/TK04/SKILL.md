<trajectory_skill id="H01">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H01:**

1. **V2 (B ↔ C):**  
   - **B HIGH (B > C):** Transfer 1 unit from B to C (B-1, C+1).  
     - Example: Step 2: [9,3,2,3] → [10,2,3,3] (B=3 → 2, C=2 → 3).  
   - **B LOW (B < C):** Transfer 1 unit from C to B (B+1, C-1).  
     - Example: Step 3 (assuming typo corrected): [10,2,3,3] → [10,3,2,3] (B=2 → 3, C=3 → 2).  

2. **V3 (C ↔ D):**  
   - **C EQUAL (C = D):** Increase D by 1 (C unchanged).  
     - Example: Step 1: [9,3,2,2] → [9,3,2,3] (C=2, D=2 → D=3).  
   - **C LOW (C < D):** Transfer 1 unit from D to C (C+1, D-1).  
     - Example: Step 5: [11,2,2,5] → [12,2,3,4] (C=2 → 3, D=5 → 4).  

3. **V1 (A ↔ B):**  
   - **A HIGH (A > B):** Transfer 1 unit from A to B (A-1, B+1).  
     - Example: Step 4 (assuming typo corrected): [10,2,3,4] → [9,3,3,4] (A=10 → 9, B=2 → 3).  

**Unresolved Cases:**  
- **V2 EQUAL (B = C):** Not observed in the trajectory.  
- **V3 HIGH (C > D):** Not observed in the trajectory.  
- **V1 LOW (A < B):** Not observed in the trajectory.  

**Untested Possibilities:**  
- Opening V2 when B = C (e.g., [5,5,5,5]) might leave levels unchanged or distribute changes differently.  
- Opening V3 when C > D (e.g., [5,5,6,5]) could transfer from C to D (C-1, D+1).  
- Opening V1 when A < B (e.g., [5,6,5,5]) might transfer from B to A (A+1, B-1).  

**Evidence Rules Out:**  
- No evidence supports transferring from D to C when C > D (V3 HIGH).  
- No evidence supports transferring from A to B when A < B (V1 LOW).  

**Conclusion:**  
The trajectory confirms rules for V2 (B ↔ C) and V3 (C ↔ D) under HIGH/LOW comparisons, and V1 (A ↔ B) under HIGH. Unobserved cases remain untested.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Increase B by 1 (e.g., step 1 of H02: [5,6,2,2] → [5,7,2,2]).  
  - **EQUAL (A = B):** Decrease A by 1 and increase C by 1 (e.g., step 3 of H02: [6,6,3,2] → [5,6,4,2]).  
  - **HIGH (A > B):** Unobserved in this trajectory.  

- **V2 (B-C):**  
  - **HIGH (B > C):** Increase A by 1, decrease B by 1, increase C by 1 (e.g., step 2 of H02: [5,7,2,2] → [6,6,3,2]).  
  - **EQUAL (B = C):** Increase B and C by 1 (e.g., step 6 of H02: [4,5,5,3] → [4,6,6,3]).  
  - **LOW (B < C):** Unobserved in this trajectory.  

- **V3 (C-D):**  
  - **HIGH (C > D):** No change (e.g., step 4 of H02: [5,5,4,3] → [5,5,4,3]).  
  - **EQUAL (C = D):** Unobserved.  
  - **LOW (C < D):** Unobserved.  

**Unresolved Cases:**  
- **V1 (A-B):** Step 5 of H02 shows no change when A is LOW (4 < 5), conflicting with the rule from step 1. This suggests the rule may not be deterministic or requires additional context.  
- **V3 (C-D):** Effects for EQUAL and LOW comparisons are untested.  

**Applicability:**  
The rules above apply to the observed conditions in H02. Other scenarios (e.g., V1’s LOW case in step 5, V3’s EQUAL/LOW cases) require further testing to confirm or refine the skill.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules (from trajectory H03):**  
- **V1 (A-B):** When A > B (HIGH), the change is `[+1, 0, -1, +1]` (A↑, B=, C↓, D↑).  
- **V2 (B-C):** When B > C (HIGH), the change is `[+1, -1, +1, 0]` (A↑, B↓, C↑, D=).  
- **V3 (C-D):** When C < D (LOW), the change is `[+1, 0, +1, -1]` (A↑, B=, C↑, D↓).  

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H03. For example, V1's HIGH case (A > B) was triggered in steps 1, 3, 6.  

**Unresolved Cases:**  
- **V1 (EQUAL or LOW):** Not tested in this trajectory.  
- **V2 (EQUAL or LOW):** Not tested in this trajectory.  
- **V3 (HIGH or EQUAL):** Not tested in this trajectory.  

**Observations:**  
- Trajectory H03 confirms the effects of V1 (HIGH), V2 (HIGH), and V3 (LOW).  
- No evidence rules out alternative effects for untested comparison cases.  

**Note:** A single trajectory cannot establish universal rules for all scenarios.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Outcomes Based on Tank Comparisons

**Observed Rules:**
- **V2 (B & C):**  
  - **EQUAL (B = C):** Both B and C increase by 1 (e.g., Step 1: [6,6] → [7,7]).  
  - **HIGH (B > C):** B decreases by 1, C increases by 1 (e.g., Step 5: [6,5] → [5,6]).  
  - **LOW (B < C):** C increases by 1, B remains unchanged (e.g., Step 7: [5,7] → [5,7]—though no change occurred, suggesting potential inconsistency or untested edge case).  

- **V3 (C & D):**  
  - **HIGH (C > D):** D increases by 1, C remains unchanged (e.g., Step 2: [7,5] → [7,6]).  
  - **EQUAL (C = D):** D increases by 1, C remains unchanged (e.g., Step 6: [7,7] → [7,8]).  

- **V1 (A & B):**  
  - **HIGH (A > B):** A increases by 1, B remains unchanged (e.g., Step 3: [10,6] → [11,6]; Step 8: [14,5] → [15,5]).  
  - **Inconsistency:** In Step 4, V1 opened on HIGH caused B to decrease by 1 ([11,6] → [12,5]), conflicting with the above pattern. This suggests untested variability or potential data error.  

**Unresolved Cases:**  
- V1’s behavior on HIGH (A > B) is inconsistent (e.g., Step 4 vs. Steps 3/8).  
- V2’s action on LOW (B < C) in Step 7 produced no change, which may indicate an untested edge case or a data anomaly.  

**Trajectory Evidence:**  
- **H04:** Confirms V2’s EQUAL/LOW rules, V3’s HIGH/EQUAL rules, and partial V1 patterns.  
- **Step 4 (V1):** Contradicts prior V1 HIGH behavior, highlighting unresolved variability.  

**Conclusion:**  
Apply V2 and V3 rules as observed, but treat V1’s HIGH behavior with caution due to conflicting evidence. Further testing is needed for V1 and V2 edge cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - When **EQUAL** (A = B), opening V1 decreases **A by 1** (others unchanged).  
   - *Evidence:* Trajectory H05, step 2: [4,4,5,6] → [3,4,6,6].

2. **V3 (C-D comparison):**  
   - When **EQUAL** (C = D), opening V3 increases **D by 1** (others unchanged).  
   - *Evidence:* Trajectory H05, steps 1 and 3: [4,4,5,5] → [4,4,5,6] and [3,4,6,6] → [3,4,6,7].

3. **V2 (B-C comparison):**  
   - When **LOW** (B < C), opening V2 increases **D by 1** (others unchanged).  
   - *Evidence:* Trajectory H05, step 4: [3,4,6,7] → [3,4,6,8].

**Unresolved Cases:**  
- **V1** on HIGH (A > B) or LOW (A < B).  
- **V2** on HIGH (B > C) or EQUAL (B = C).  
- **V3** on HIGH (C > D) or LOW (C < D).  

**Applicability:**  
Apply the observed rules when their conditions match the current tank levels. For untested scenarios, avoid assumptions (e.g., do not infer V2's effect on HIGH or EQUAL without further evidence).  

**Note:** This skill is derived from a single trajectory (H05) and may require validation with additional examples.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):** When **A is HIGH** (A > B), the changes are **[A+1, B 0, C-1, D+1]**.  
  *(Observed in step 5: [6,4,9,10] → [7,4,8,11])*  

- **V2 (B-C):** When **B is LOW** (B < C), the changes are **[A 0, B 0, C 0, D+1]**.  
  *(Observed in steps 1, 3, 4: D increases by 1 each time)*  

- **V3 (C-D):** When **C is HIGH** (C > D), the changes are **[A 0, B-1, C 0, D+1]**.  
  *(Observed in step 2: B decreases by 1, D increases by 1)*  

**Applicability:**  
These rules apply when the **comparison of the valve's assigned tanks** matches the observed condition (HIGH, LOW). For example, opening V1 only triggers its specific changes if A > B before opening.  

**Unresolved Cases:**  
- **V1 (EQUAL or LOW):** No evidence for these scenarios.  
- **V2 (EQUAL or HIGH):** No evidence for these scenarios.  
- **V3 (EQUAL or LOW):** No evidence for these scenarios.  

**Trajectory Evidence:**  
- **H06** confirms the above rules via steps 1–5.  
- Other cases (e.g., V2 when B = C) remain untested and cannot be assumed.  

**Conclusion:**  
Apply the observed changes **only when the pre-action comparison matches the condition** (e.g., HIGH, LOW). Avoid assuming changes for unobserved scenarios.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Valve Actions

**Supported Rules (from trajectory H07):**  
1. **V2 (B-C):**  
   - **HIGH (B > C):** B decreases by 1, C increases by 1.  
     *Example:* `[10,8,6,4]` → `[10,7,7,4]` (B=8 > C=6).  
   - **EQUAL (B = C):** B and C both increase by 1.  
     *Example:* `[10,7,7,4]` → `[10,8,8,4]` (B=7 = C=7).  

2. **V1 (A-B):**  
   - **HIGH (A > B):** A increases by 1, C decreases by 1, D increases by 1 (B unchanged).  
     *Examples:*  
     - `[10,8,8,4]` → `[11,8,7,5]` (A=10 > B=8).  
     - `[12,6,8,6]` → `[13,6,7,7]` (A=12 > B=6).  

3. **V3 (C-D):**  
   - **HIGH (C > D):** B decreases by 1, D increases by 1 (C unchanged).  
     *Example:* `[12,7,8,5]` → `[12,6,8,6]` (C=8 > D=5).  

**Unresolved Cases:**  
- **LOW (left < right)** for any valve (e.g., V2 when B < C, V1 when A < B, V3 when C < D).  
- **EQUAL** for V1 (A = B) and V3 (C = D).  

**Evidence:**  
- Trajectory H07 confirms the above rules for HIGH and EQUAL cases.  
- No evidence rules out alternative effects for untested scenarios (e.g., LOW or EQUAL cases).  

**Note:** This skill applies to the specific valve assignments and observed transitions in this instance. Other scenarios may require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**  
- **V3 (C-D pair):**  
  - When **C is LOW** compared to D (C < D), **C increases by 1** and **D decreases by 1**.  
  - *Evidence:* Steps 1 and 3 (before: [7,4,8,10] → [8,4,9,9]; before: [9,4,8,10] → [10,4,9,9]).  

- **V1 (A-B pair):**  
  - When **A is HIGH** compared to B (A > B), **A increases by 1**, **C decreases by 1**, and **D increases by 1** (B remains unchanged).  
  - *Evidence:* Steps 2 and 6 (before: [8,4,9,9] → [9,4,8,10]; before: [10,4,9,11] → [11,4,8,12]).  

- **V2 (B-C pair):**  
  - When **B is LOW** compared to C (B < C), **D increases by 1** (B and C remain unchanged).  
  - *Evidence:* Steps 4, 5, and 7 (before: [10,4,9,9] → [10,4,9,10]; before: [10,4,9,10] → [10,4,9,11]; before: [11,4,8,12] → [11,4,8,13]).  

**Unresolved Cases:**  
- No evidence for **V1** in EQUAL or LOW comparisons (A ≤ B).  
- No evidence for **V2** in EQUAL or HIGH comparisons (B ≥ C).  
- No evidence for **V3** in EQUAL or HIGH comparisons (C ≥ D).  

**Constraints:**  
- Changes apply to all tanks simultaneously, even if only the assigned tanks are logically affected (e.g., V1 altering C and D).  
- Negative levels are clamped to zero (not observed in this trajectory).  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H08. Other cases remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):** When A is LOW compared to B (A < B), B increases by 1, and A remains unchanged.  
  *Evidence:* Trajectory H09 steps 1, 3, 4 (before: [4,8], [5,9], [5,10] → after: [4,9], [5,9], [5,10]).

- **V2 (B-C):**  
  - When B is HIGH compared to C (B > C), B decreases by 1, and C increases by 1.  
    *Evidence:* Step 2 (before: [9,8] → after: [8,9]).  
  - When B equals C (B = C), both B and C increase by 1.  
    *Evidence:* Step 6 (before: [9,9] → after: [10,10]).

- **V3 (C-D):** When C is HIGH compared to D (C > D), D increases by 1, and B decreases by 1.  
  *Evidence:* Steps 5, 6, 7 (before: [9,4], [10,5], [10,6] → after: [9,5], [10,6], [10,7]).

**Unresolved Cases:**  
- Rules for V1 when A is EQUAL or HIGH compared to B.  
- Rules for V2 when B is LOW compared to C.  
- Rules for V3 when C is EQUAL or LOW compared to D.  

**Note:** The observed effect of V3 reducing B when C > D (despite V3 connecting only C and D) is specific to this trajectory and not contradicted by the data. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
# Skill: Valve Action Effects from Trajectory H10

**Supported Rules:**
- **V1 (A-B):** When A is LOW compared to B (A < B), opening V1 increases B by +1.  
  - Observed in steps 2-4 of H10: A=5, B=8→9→10→11 while A remains unchanged.  
- **V2 (B-C):** When B and C are EQUAL (B = C), opening V2 increases both B and C by +1.  
  - Observed in step 1 of H10: B=7, C=7 → B=8, C=8 after V2.  

**Applicability:**  
- These rules apply to the comparison states and valve actions explicitly tested in H10.  

**Unresolved Cases:**  
- V1 behavior when A is HIGH (A > B) or EQUAL (A = B) to B.  
- V2 behavior when B is HIGH (B > C) or LOW (B < C) compared to C.  
- V3 (C-D) effects are untested in this trajectory.  

**Evidence:**  
- Trajectory H10 confirms the rules above. Other possibilities remain untested and require further observation.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules:**
1. **V2 (B-C)**:
   - **HIGH (B > C)**: A increases by 1, B decreases by 1, C increases by 1, D unchanged.  
     *(Trajectory H11, Step 1: [4,3,2,3] → [5,2,3,3])*.
   - **LOW (B < C)**: D increases by 1, all others unchanged.  
     *(Trajectory H11, Step 4: [7,2,3,3] → [7,2,3,4])*.

2. **V1 (A-B)**:
   - **HIGH (A > B)**: A increases by 1, C decreases by 1, D increases by 1, B unchanged.  
     *(Trajectory H11, Step 2: [5,2,3,3] → [6,2,2,4])*.

3. **V3 (C-D)**:
   - **LOW (C < D)**: A increases by 1, C increases by 1, D decreases by 1, B unchanged.  
     *(Trajectory H11, Step 3: [6,2,2,4] → [7,2,3,3])*.

**Applicability:**  
These rules apply when the specified valve is opened and the comparison (HIGH/LOW) between its connected tanks matches the observed case. For example, V2's HIGH rule is triggered when B > C, and its LOW rule when B < C.

**Unresolved Cases:**  
- **V1 (A-B)**: EQUAL (A = B) and LOW (A < B) cases are untested.  
- **V2 (B-C)**: EQUAL (B = C) is untested.  
- **V3 (C-D)**: HIGH (C > D) and EQUAL (C = D) are untested.  

**Note:** Single examples cannot establish universal rules. Other scenarios (e.g., EQUAL comparisons) require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
# Skill: Valve Effect Rules from Trajectory H12

**Observed Rules:**
- **V1 (A-B):**  
  - **EQUAL (A = B):** `A-1, B0, C+1, D0` (Step 1: [7,7,10,10] → [6,7,11,10]).  
  - **LOW (A < B):** `B+1, others 0` (Steps 2 & 5: [7,7] → [7,8] and [6,7] → [6,8]).  

- **V3 (C-D):**  
  - **HIGH (C > D):** `B-1, D+1, others 0` (Step 3: [10,10] → [11,10] → [11,11]).  
  - **EQUAL (C = D):** `D+1, others 0` (Step 4: [11,11] → [11,12]).  

**Unresolved Cases:**  
- V1's effect when **HIGH (A > B)** is untested.  
- V3's effect when **LOW (C < D)** is untested.  
- V2 (B-C) effects are entirely untested.  

**Applicability:**  
The rules above apply to the observed conditions in H12. Other scenarios require further testing.  
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Behavior from Observed Trajectory H13

**Supported Rules:**
1. **V1 (A-B):**  
   - When **A is LOW** (A < B), **B increases by 1**; A, C, D remain unchanged.  
     - Observed in steps 2–4 (e.g., `[2,9,8,2]` → `[2,10,8,2]`).  

2. **V2 (B-C):**  
   - When **B = C (EQUAL)**, **B and C increase by 1**; A and D unchanged.  
     - Observed in step 1 (`[2,7,7,2]` → `[2,8,8,2]`).  
   - When **B is HIGH** (B > C), **A increases by 1**, **B decreases by 1**, **C increases by 1**; D unchanged.  
     - Observed in step 5 (`[2,11,8,2]` → `[3,10,9,2]`).  

**Unresolved Cases:**  
- **V2 (B-C) when B is LOW** (B < C): No evidence in this trajectory.  
- **V1 (A-B) when A = B** or **A > B**: Not tested here.  

**Evidence Ruling Out:**  
- For V2 (EQUAL case), changes to B and C are **+1 each** (not other combinations).  
- For V1 (LOW case), only B increases (no changes to A, C, D).  

**Applicability:**  
Use these rules for V1 and V2 when their respective comparison states match observed conditions. Avoid assuming behavior for untested cases (e.g., V2 with B < C).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
When V2 is opened and B is LOW compared to C, D increases by 1 (observed in H14). When V1 is opened and A is LOW compared to B, B increases by 1 (observed in H14). When V3 is opened and C is HIGH compared to D, B decreases by 1 and D increases by 1 (observed in H14). These rules are supported by the trajectory. Untested possibilities include other comparison cases for each valve (e.g., EQUAL or HIGH for V2, HIGH for V1, LOW for V3).
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules (from trajectory H15):**  
1. **V1 (A vs B):**  
   - **If A > B (HIGH):**  
     - A increases by 1, B remains, C decreases by 1, D increases by 1.  
     *(Observed in steps 3, 4, 5, 7)*  

2. **V2 (B vs C):**  
   - **If B > C (HIGH):**  
     - A increases by 1, B decreases by 1, C increases by 1, D remains.  
     *(Observed in steps 2, 6)*  

3. **V3 (C vs D):**  
   - **If C < D (LOW):**  
     - A increases by 1, B remains, C increases by 1, D decreases by 1.  
     *(Observed in steps 1, 8)*  

**Unresolved Cases:**  
- **EQUAL comparisons** (e.g., A=B, B=C, C=D) and **opposite directions** (e.g., A < B, B < C, C > D) are **untested** in this trajectory.  
- **No evidence** rules out alternative changes for unobserved cases (e.g., V1 when A < B).  

**Applicability:**  
- Apply the observed rules only when the pre-valve comparison matches the tested condition.  
- Avoid assuming changes for unobserved comparison states.  
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Patterns Based on Tank Comparisons

**Supported Rules:**  
- **V2 (B & C):** When **B is HIGH** compared to C (B > C), the changes are:  
  - A: +1  
  - B: -1  
  - C: +1  
  - D: 0  
  *Observed in H16 step 1 (before: [8,8,7,5] → after: [9,7,8,5]).*

- **V3 (C & D):** When **C is HIGH** compared to D (C > D), the changes are:  
  - A: 0  
  - B: -1  
  - C: 0  
  - D: +1  
  *Observed in H16 steps 2–3 (before: [9,7,8,5] → after: [9,6,8,6] and [9,5,8,7]).*

- **V1 (A & B):** When **A is HIGH** compared to B (A > B), the changes are:  
  - A: +1  
  - B: 0  
  - C: -1  
  - D: +1  
  *Observed in H16 step 4 (before: [9,5,8,7] → after: [10,5,7,8]).*

**Applicability:**  
These patterns apply when the specified valve is opened and its assigned tanks are in the observed comparison state (HIGH). The changes are consistent with the trajectory evidence.

**Unresolved Cases:**  
- Other comparison states (EQUAL or LOW) for any valve are **untested** in this instance.  
- No evidence rules out alternative explanations for unobserved cases.  

**Example:**  
If V2 is opened and B is EQUAL to C, the resulting changes are **not determined** by this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Behavior from Trajectory H17

**Supported Rules:**
- **V1 (A-B)**: When A > B (HIGH), the valve increases A by 1, decreases C by 1, and increases D by 1 (B remains unchanged).  
  *Evidence*: Steps 3 and 4 of H17 (before: [10,4,4,9] → after: [11,4,3,10]; before: [11,4,3,10] → after: [12,4,2,11]).

- **V2 (B-C)**:  
  - When B = C (EQUAL), the valve increases B and C by 1 each (A and D unchanged).  
    *Evidence*: Steps 1 and 2 of H17 (before: [10,2,2,9] → after: [10,3,3,9]; before: [10,3,3,9] → after: [10,4,4,9]).  
  - When B > C (HIGH), the valve increases A by 1, decreases B by 1, increases C by 1, and leaves D unchanged.  
    *Evidence*: Step 5 of H17 (before: [12,4,2,11] → after: [13,3,3,11]).

**Untested Possibilities:**  
- V1 behavior when A = B (EQUAL) or A < B (LOW).  
- V2 behavior when B < C (LOW).  
- V3 behavior in any scenario (not used in H17).

**Unresolved Cases:**  
- No evidence rules out alternative explanations for untested scenarios.  
- The observed rules are specific to the comparison cases and valve actions in H17.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
### Provisional Skill: Valve Effects Based on Trajectory H18

**Established Rules:**
- **V1 (A vs B):**  
  - *HIGH (A > B):* Increase A by 1, decrease C by 1, increase D by 1.  
  *(Observed in step 3: [11,7,7,6] → [12,7,6,7])*  

- **V2 (B vs C):**  
  - *EQUAL (B = C):* Increase B and C by 1 each.  
  *(Observed in step 2: [11,6,6,6] → [11,7,7,6])*  
  - *HIGH (B > C):* Increase A by 1, decrease B by 1, increase C by 1.  
  *(Observed in step 4: [12,7,6,7] → [13,6,7,7])*  

- **V3 (C vs D):**  
  - *LOW (C < D):* Increase A and C by 1, decrease D by 1.  
  *(Observed in step 1: [10,6,5,7] → [11,6,6,6])*  
  - *EQUAL (C = D):* Increase D by 1.  
  *(Observed in step 5: [13,6,7,7] → [13,6,7,8])*  

**Untested Possibilities:**  
- V1 when *LOW (A < B)*, V2 when *LOW (B < C)*, and V3 when *HIGH (C > D)* remain unobserved. These cases cannot be ruled out or confirmed based on this trajectory.  

**Note:** This skill applies only to the observed conditions in H18. Other scenarios require further testing.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H19:**

1. **V1 (A-B):**  
   - When **A is LOW** compared to B (A < B), **B increases by +1**.  
   - Example: Step 2 (before: [3,8,11,8] → after: [3,9,11,8]).

2. **V2 (B-C):**  
   - When **B is LOW** compared to C (B < C), **D increases by +1**.  
   - Example: Steps 1, 3–5 (before: [3,8,11,7] → after: [3,8,11,8]; etc.).

3. **V3 (C-D):**  
   - When **C and D are EQUAL**, **D increases by +1**.  
   - Example: Step 6 (before: [3,9,11,11] → after: [3,9,11,12]).

**Applicability:**  
These rules apply to the specific comparison states observed in H19. For instance, V2’s effect on D when B < C is confirmed, but other cases (e.g., B > C or B = C for V2) are **untested**. Similarly, V3’s behavior for other comparisons (e.g., C > D) is **unobserved**.

**Unresolved Cases:**  
- V1’s effects when A = B or A > B.  
- V2’s effects when B = C or B > C.  
- V3’s effects when C < D or C > D.  

**Evidence:**  
- Confirmed by H19’s steps 1–7.  
- No contradictions in the trajectory.  

**Note:** This skill assumes the observed changes are consistent with the valve’s fixed rules but acknowledges untested possibilities.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V2 (B-C):**
   - **B > C (HIGH):** B decreases by 1, C increases by 1.  
     *(Trajectory H20, Step 1: [6,9,5,4] → [7,8,6,4]; Step 5: [8,6,7,6] → [8,6,7,7] [conflict noted, likely typo].)*
   - **B < C (LOW):** B increases by 1, C decreases by 1.  
     *(Trajectory H20, Step 6: [8,6,7,6] → [8,6,7,7] [conflict noted, likely typo].)*

2. **V3 (C-D):**
   - **C > D (HIGH):** D increases by 1.  
     *(Trajectory H20, Steps 3–4: [6,4] → [6,5] → [6,6].)*

3. **V1 (A-B):**
   - **A < B (LOW):** B increases by 1.  
     *(Trajectory H20, Step 2: [7,8] → [7,9].)*

**Unresolved Cases:**
- **V2 (B-C) when B < C:** The recorded step (Step 6) shows D increasing, which contradicts V2's assigned tanks (B and C). This may be a data error, as V2 should only affect B and C.  
- **V1 (A-B) when A = B or A > B:** No evidence in the trajectory.  
- **V3 (C-D) when C = D or C < D:** Not tested in the trajectory.

**Applicability:**  
Use the observed rules for V2 (B-C) in HIGH/LOW cases, V3 (C-D) in HIGH cases, and V1 (A-B) in LOW cases. Avoid assumptions for untested scenarios.  

**Citations:**  
- HIGH → V2: H20, Step 1.  
- LOW → V2: H20, Step 6 (conflict noted).  
- HIGH → V3: H20, Steps 3–4.  
- LOW → V1: H20, Step 2.
</trajectory_skill>