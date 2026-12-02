<trajectory_skill id="H01">


### Provisional Skill: Valve Action Patterns from Trajectory H01

**Observed Rules:**
- **V1 (A ↔ B):**
  - **HIGH (A > B):** Decrease A by 1, increase B by 1.  
    *(Observed in step 2: [5,4,4,7] → [4,5,4,8])*  
  - **EQUAL or LOW (A ≤ B):** Decrease A by 1, leave B unchanged.  
    *(Observed in steps 4 and 5: [4,4,5,9] → [3,4,5,9]; [3,4,5,9] → [2,4,6,9])*  

- **V2 (B ↔ C):**  
  - **HIGH (B > C):** Increase C by 1, leave B unchanged.  
    *(Observed in step 1: [5,4,3,7] → [5,4,4,7])*  

- **V3 (C ↔ D):**  
  - **LOW (C < D):** Increase both C and D by 1.  
    *(Observed in step 3: [4,5,4,8] → [4,4,5,9])*  

**Unresolved Cases:**  
- V1's behavior when **EQUAL** (step 4) contradicts intuitive balancing logic (e.g., why not increase A or leave both unchanged?).  
- V3's action for **LOW** (step 3) increases both tanks, which is unexplained by standard balancing rules. These may be specific to this instance or require further data.  

**Applicability:**  
These rules apply to the observed comparisons in trajectory H01. They are not generalizable without additional evidence.  

**Trajectory ID:** H01  
**Key Observations:**  
- V1 consistently decreases A by 1, with B increasing only when A > B.  
- V2 increases C by 1 only when B > C.  
- V3 increases both C and D by 1 when C < D.  

**Limitations:**  
- No data on V1's behavior for **EQUAL** or **LOW** comparisons beyond this trajectory.  
- No data on V2 or V3 for **EQUAL** or other comparison states.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Effects from Trajectory H02

**Observed Rules:**
1. **V3 (C-D Valve):**
   - **LOW (C < D):** C increases by 1, D increases by 1 (e.g., step 1: [2,4] → [3,5]).
   - **EQUAL (C = D):** D increases by 1 (e.g., step 3: [4,4] → [4,5]).
   - **HIGH (C > D):** D decreases by 1, B decreases by 1 (e.g., step 6: [6,5] → [6,4] with B=3→2).

2. **V2 (B-C Valve):**
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1 (e.g., step 2: [3,3] → [3,4] with A=6→5, D=5→4).
   - **LOW (B < C):** A increases by 1, C increases by 1 (e.g., steps 4 and 5: [3,4] → [3,5] with A=5→6, A=6→7).

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H02. For example, V3's HIGH case (C > D) caused D and B to decrease, while V2's LOW case (B < C) caused A and C to increase. 

**Unresolved Cases:**  
- V3's behavior when D is LOW (C > D) is not tested in other scenarios (e.g., C=5, D=3).
- V2's behavior when B > C (HIGH) is untested.
- No evidence for V1's effects, as it was never opened in this trajectory.

**Evidence:**  
Trajectory H02 confirms the above rules for the tested conditions. Other possibilities remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When a valve is opened and the left tank is **LOW** relative to the right, apply the following changes:  
- **V1 (A vs B):** A decreases by 1, C increases by 1 (B and D unchanged).  
- **V2 (B vs C):** A increases by 1, C increases by 1 (B and D unchanged).  
- **V3 (C vs D):** B decreases by 1, C and D increase by 1 (A unchanged).  

**Applicability:**  
This rule is supported by trajectory **H03**, where all valve operations occurred under the **LOW** comparison state. For example:  
- **V1** (A=6 vs B=7 → LOW): A decreased by 1, C increased by 1.  
- **V2** (B=6 vs C=8 → LOW): A increased by 1, C increased by 1.  
- **V3** (C=7 vs D=10 → LOW): B decreased by 1, C and D increased by 1.  

**Unresolved Cases:**  
The trajectory does not test **HIGH** or **EQUAL** comparisons for any valve. Thus, the effects of opening valves in those states remain untested and cannot be generalized from this data. For instance, opening **V1** when A is **HIGH** (A > B) or **EQUAL** (A = B) is not observed here.  

**Evidence:**  
- **H03** confirms the **LOW**-triggered changes for V1, V2, and V3.  
- No evidence rules out alternative behaviors for **HIGH** or **EQUAL** cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H04:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1 (e.g., Step 5: [7,7,9,0] → [6,7,9,0]).
   - **LOW (A < B):** A decreases by 1, C increases by 1 (e.g., Step 6: [6,7,9,0] → [5,7,10,0]).

2. **V2 (B-C):**
   - **HIGH (B > C):** C increases by 1 (e.g., Step 2: [8,8,7,2] → [8,8,8,2]).
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1 (e.g., Step 3: [8,8,8,2] → [7,8,9,1]).

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, D decreases by 1 (clamped to 0 if negative) (e.g., Steps 1, 4, 7, 8).

**Untested Possibilities:**
- V1 when A > B (no observed steps).
- V2 when B < C (no observed steps).
- V3 when C = D or C < D (no observed steps).

**Evidence Summary:**
- The observed rules are confirmed by steps in H04 (e.g., Step 5 for V1-EQUAL, Step 3 for V2-EQUAL).
- Other cases (e.g., V1-HIGH, V2-LOW, V3-EQUAL/LOW) remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Outcomes from Trajectory H05

**Established Rules:**

- **V1 (A-B) when HIGH (A > B):**  
  Changes: `[A-1, B+1, C+0, D+1]`  
  *Observed in Step 1 of H05: Initial [5,2,2,10] → After [4,3,2,11].*

- **V3 (C-D) when LOW (C < D):**  
  Changes: `[A+0, B-1, C+1, D+1]`  
  *Observed in Steps 2–3 of H05: Initial [4,3,2,11] → [4,2,3,12] and [4,1,4,13].*

- **V2 (B-C) when LOW (B < C):**  
  Changes: `[A+1, B+0, C+1, D+0]`  
  *Observed in Step 4 of H05: Initial [4,1,4,13] → After [5,1,5,13].*

**Unresolved Cases:**  
- No evidence for **V1** when A = B or B > A.  
- No evidence for **V2** when B = C or B > C.  
- No evidence for **V3** when C = D or C > D.  

**Applicability:**  
These rules apply **only to the observed comparison states** in H05. Other scenarios remain untested and require further observation.  

**Trajectory Evidence:**  
- H05 Steps 1–4 confirm the above changes for the specific comparison cases.  
- All changes adhere to the constraint: levels cannot drop below zero.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill: Valve Action Patterns Based on Comparison**

- **V2 (B-C):**  
  - If **B = C** (EQUAL), then **A-1, C+1, D-1** (Observed in H06 step 2).  
  - If **B < C** (LOW), then **A+1, C+1, D 0** (Observed in H06 steps 3 and 5).  
  - *Untested:* B > C (HIGH) case.  

- **V1 (A-B):**  
  - If **A < B** (LOW), then **A-1, C+1, D 0** (Observed in H06 step 4).  
  - *Untested:* A = B (EQUAL) or A > B (HIGH) cases.  

- **V3 (C-D):**  
  - If **C > D** (HIGH), then **B-1, D-1** (Observed in H06 step 1).  
  - *Untested:* C = D (EQUAL) or C < D (LOW) cases.  

This skill captures the tested rules from trajectory H06, distinguishing supported patterns from untested possibilities.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H07:**

1. **V1 (A-B):**  
   - **HIGH (A > B):** Decrease A by 1, increase B by 1.  
     *Observed in steps 2 and 5 of H07.*  
   - **LOW (A < B):** Decrease A by 1, leave B unchanged.  
     *Observed in step 6 of H07.*  

2. **V2 (B-C):**  
   - **LOW (B < C):** Increase B and C by 1 each.  
     *Observed in step 4 of H07.*  

3. **V3 (C-D):**  
   - **LOW (C < D):** Increase C and D by 1 each.  
     *Observed in steps 1 and 3 of H07.*  

**Unresolved Cases:**  
- **V1 (EQUAL):** No data on A = B.  
- **V2 (HIGH):** No data on B > C.  
- **V3 (HIGH/EQUAL):** No data on C ≥ D.  

**Applicability:**  
The rules apply to the observed comparison states in H07. Other cases remain untested and cannot be ruled out.  

**Evidence:**  
- Trajectory H07 confirms the above changes for the tested conditions.  
- No contradictions found in the steps.  

**Note:** This skill is provisional and limited to the observed comparisons in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H08:**

1. **V1 (A-B):**  
   - **When A = B (EQUAL):** Decrease A by 1.  
   - *Example:* Step 1 and 3: A decreased by 1 when A=B.  
   - *Untested:* Effects for A > B or A < B.

2. **V2 (B-C):**  
   - **When B < C (LOW):** Increase A and C by 1.  
   - *Example:* Steps 4 and 5: A and C increased by 1 when B < C.  
   - *Untested:* Effects for B = C or B > C.

3. **V3 (C-D):**  
   - **When C > D (HIGH):** Decrease B and D by 1 (D ≥ 0).  
   - *Example:* Steps 2, 6, and 7: B and D decreased by 1 (D clamped at 0).  
   - *Untested:* Effects for C = D or C < D.

**Applicability:**  
These rules are supported by the trajectory's observed actions. Other comparison cases (e.g., V1 for A ≠ B, V2 for B ≥ C, V3 for C ≤ D) are untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
### Provisional Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H09:**

1. **V1 (A-B):**
   - **A HIGH (A > B):**  
     `A-1, B+1, D+1, C=0`  
     *(Observed in step 3: [9,8,9,10] → [8,9,9,11])*  
   - **A LOW (A < B):**  
     `A-1, C+1, B=0, D=0`  
     *(Observed in steps 4-5: [9,8,9,10] → [7,9,10,11] → [6,9,11,11])*  

2. **V2 (B-C):**
   - **B = C:**  
     `A-1, C+1, D-1, B=0`  
     *(Observed in step 1: [10,8,8,10] → [9,8,9,9])*  
   - **B < C:**  
     `A+1, C+1, B=0, D=0`  
     *(Observed in steps 7-8: [6,9,11,12] → [7,9,12,12] → [8,9,13,12])*  

3. **V3 (C-D):**
   - **C = D:**  
     `D+1, A=0, B=0, C=0`  
     *(Observed in steps 2 and 6: [9,8,9,9] → [9,8,9,10]; [6,9,11,12] → [6,9,11,12])*  

**Unresolved Cases:**  
- **V1 when A = B:** No observed data.  
- **V2 when B > C:** Not tested in this trajectory.  
- **V3 when C > D or C < D:** Not tested here.  

**Applicability:**  
The rules above are derived from the trajectory's successful steps (H09). They align with the observed transitions and the goal state. However, alternative explanations for untested scenarios remain possible.  

**Evidence:**  
- Trajectory H09 confirms the above patterns.  
- No conflicting observations in this data.  
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Effects from Trajectory H10

**Supported Rules:**
1. **V3 (C-D) EQUAL → D increases by 1:**  
   - Observed in steps 1 and 3. When C = D, opening V3 increases D by 1.  
   - Example: `[3,8,7,7]` (C=7, D=7) → `[3,8,7,8]` (D+1).  

2. **V2 (B-C) HIGH → C increases by 1:**  
   - Observed in step 2. When B > C, opening V2 increases C by 1.  
   - Example: `[3,8,7,8]` (B=8, C=7) → `[3,8,8,8]` (C+1).  

**Unresolved Cases:**  
- **Step 4 (V3, C=8, D=9):** The observed change `[3,8,8,9]` → `[3,7,9,10]` involves B decreasing by 1, which contradicts the rule that V3 only affects C and D. This may indicate an error in the trajectory or an untested rule where V3 affects B under specific conditions (e.g., C < D). However, this is not supported by the problem's valve assignments and remains unverified.  

**Applicability:**  
- The rules for V3 EQUAL and V2 HIGH are confirmed by trajectory H10.  
- Other cases (e.g., V3 LOW, V2 EQUAL, V1 scenarios) are not observed in this trajectory and remain untested.  

**Cited Trajectory:**  
- H10: Steps 1–3 confirm the rules; Step 4 contains an unexplained B change.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
- **V2 (B & C):**
  - **EQUAL (B = C):** A-1, B 0, C+1, D-1 (Step 1 of H11).
  - **LOW (B < C):** A+1, B 0, C+1, D 0 (Step 2 of H11).
- **V3 (C & D):**
  - **EQUAL (C = D):** D+1 (Step 3 of H11).
- **V1 (A & B):**
  - **HIGH (A > B):** A-1, B+1, D+1 (Step 4 of H11).

**Applicability:**
- These rules apply to the specific comparison states observed in H11. For example, V2’s EQUAL and LOW cases are confirmed by the trajectory’s steps, but other comparison states (e.g., HIGH for V2) are untested.

**Unresolved Cases:**
- **V2 (B & C):** No evidence for HIGH (B > C) or other valve-comparison interactions.
- **V3 (C & D):** Only EQUAL case observed; LOW (C < D) or HIGH (C > D) effects are untested.
- **V1 (A & B):** Only HIGH case observed; EQUAL (A = B) or LOW (A < B) effects are untested.

**Note:** The trajectory does not confirm whether these rules are universally applicable or context-dependent. Further testing is required to validate or refute these patterns.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
**Skill: Valve Effects Based on Tank Comparisons**

**Observed Rules:**
- **V1 (A-B):**  
  - *EQUAL*: A decreases by 1 (observed in H12 step 1).  
  - *LOW (A < B)*: A decreases by 1, C increases by 1 (observed in H12 steps 3 and 5).  
- **V2 (B-C):**  
  - *HIGH (B > C)*: C increases by 1 (observed in H12 step 2).  
- **V3 (C-D):**  
  - *LOW (C < D)*: B, C, D each increase by 1 (observed in H12 step 4).  

**Unresolved Cases:**  
- V1's effect when A > B (HIGH) is untested.  
- V2's effects when B = C or B < C are untested.  
- V3's effects when C = D or C > D are untested.  

**Applicability:**  
These rules apply to the observed comparisons in H12. Untested scenarios remain possible but are not ruled out by this trajectory.
```
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A & B):** If A is **LOW** compared to B (A < B), then:
  - A decreases by 1 (A-1)
  - C increases by 1 (C+1)
  - B and D remain unchanged.
  - *Observed in trajectory H13 step 1.*

- **V2 (B & C):** If B is **LOW** compared to C (B < C), then:
  - A increases by 1 (A+1)
  - C increases by 1 (C+1)
  - B and D remain unchanged.
  - *Observed in trajectory H13 steps 2 and 3.*

- **V3 (C & D):** If C is **HIGH** compared to D (C > D), then:
  - B decreases by 1 (B-1)
  - D decreases by 1 (D-1)
  - A and C remain unchanged.
  - *Observed in trajectory H13 steps 4 and 6.*

**Unresolved Cases:**
- The effects of **EQUAL** or **HIGH** comparisons for V1 and V2, and **LOW** comparisons for V3 are **untested** in this trajectory. No evidence rules them out.
- No observations confirm whether changes are deterministic or context-dependent beyond the tested cases.

**Applicability:**
- These rules apply to the specific comparison states observed in trajectory H13. Future actions should verify untested scenarios (e.g., V1 when A ≥ B, V3 when C ≤ D).
```
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H14:**

1. **V1 (A-B comparison):**  
   - When **A is LOW** compared to B (A < B), opening V1 results in:  
     - **A decreases by 1**, **C increases by 1**, **B and D remain unchanged**.  
     - *Evidence:* Steps 1–3 of H14 show consistent changes `[A-1, B0, C+1, D0]` when A < B.  

2. **V3 (C-D comparison):**  
   - When **C is HIGH** compared to D (C > D), opening V3 results in:  
     - **B decreases by 1**, **D decreases by 1**, **A and C remain unchanged**.  
     - *Evidence:* Steps 4 and 7 of H14 show consistent changes `[A0, B-1, C0, D-1]` when C > D.  

**Unresolved Cases:**  
- **V1** (EQUAL or HIGH comparisons for A-B) and **V3** (EQUAL or LOW comparisons for C-D) are **untested** in this trajectory. No evidence rules them out.  
- The observed changes are specific to the tested comparison states and may vary for other cases.  

**Applicability:**  
- Use the above rules when the valve's assigned tanks match the observed comparison (e.g., V1 for A < B, V3 for C > D).  
- Avoid assuming these rules apply to untested comparison states (e.g., V1 for A ≥ B, V3 for C ≤ D).  

**Trajectory Support:**  
- Confirmed by H14 steps 1–3 (V1 LOW) and steps 4,7 (V3 HIGH).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: V3 LOW → B-1, C+1, D+1

**Supported Rule:**  
When valve **V3** is opened and **C < D** (LOW comparison), the following changes occur simultaneously:  
- **B decreases by 1**  
- **C increases by 1**  
- **D increases by 1**  

**Evidence:**  
- Observed in steps **3,4,5,8** of trajectory **H15**.  
- In all cases, **C < D** before opening V3, and the four-tank changes matched **B-1, C+1, D+1**.  

**Untested Possibilities:**  
- Other comparison states for **V3** (HIGH or EQUAL) are not observed in this trajectory.  
- Effects of **V1** and **V2** under different comparisons remain unresolved due to inconsistent or insufficient data (e.g., V1's D+1 in step 1 vs. no change in step 7).  

**Applicability:**  
This rule applies to **V3** when **C < D**. Other valve behaviors require further evidence to confirm.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** If A is HIGH compared to B (A > B), then **A decreases by 1** and **B increases by 1**.  
  *Evidence from step 3 of trajectory H16: [10,3,6,6] → [9,4,6,7].*

- **V2 (B-C):** If B is LOW compared to C (B < C), then **C increases by 1**.  
  *Evidence from steps 2 and 4 of trajectory H16: [3,5] → [3,6] and [4,6] → [4,7].*

- **V3 (C-D):** If C and D are EQUAL (C = D), then **D increases by 1**.  
  *Evidence from step 1 of trajectory H16: [5,5] → [5,6].*

**Unresolved Cases:**
- Other comparison outcomes (e.g., V1 when A < B, V2 when B > C or EQUAL, V3 when C > D or C < D) are **untested**.  
- The observed changes to **A** in steps 2 and 4 of H16 (e.g., A increasing from 9 to 10) are **inconsistent** with the valve assignments (V2 affects B and C only). These may indicate **data anomalies** or unobserved rules.  

**Applicability:**  
Apply the observed rules for the tested comparison cases. Avoid assumptions about untested scenarios. For example, if V2 is opened and B > C, the effect is **not determined** by this evidence.  

**Trajectory ID:** H16  
**Observations:** Confirmed rules for V1 (HIGH), V2 (LOW), and V3 (EQUAL). Inconsistencies in A changes during V2 steps remain unresolved.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B)**: When A is **LOW** compared to B, opening V1 decreases A by 1 and increases C by 1.  
  *(Observed in H17 steps 1–2: A → A-1, C → C+1)*  
- **V2 (B-C)**: When B is **LOW** compared to C, opening V2 increases A by 1 and increases C by 1.  
  *(Observed in H17 steps 3–5: A → A+1, C → C+1)*  

**Applicability:**  
These rules apply to the specific comparison states and valve actions seen in trajectory **H17**.  

**Unresolved Cases:**  
- Effects of **V1** when A is **HIGH** or **EQUAL** to B.  
- Effects of **V2** when B is **HIGH** or **EQUAL** to C.  
- Effects of **V3** (C-D) under any comparison state.  

**Evidence:**  
- H17 confirms the above rules for V1 (LOW A-B) and V2 (LOW B-C).  
- No evidence contradicts these rules in this trajectory.  

**Untested Possibilities:**  
- Other comparison states (HIGH, EQUAL) for any valve.  
- Interactions involving **V3** (C-D).  

This skill supports actions in scenarios matching the observed conditions but cannot guarantee outcomes for untested cases.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When a valve is opened, the water levels change based on the comparison between its assigned tanks.  
- **V1 (A and B):** If A is HIGH compared to B, A decreases by 1 and B increases by 1.  
- **V2 (B and C):** If B is HIGH compared to C, C increases by 1.  
- **V3 (C and D):** If C is HIGH compared to D, B decreases by 1 and D decreases by 1.  

**Applicability:**  
These rules are supported by trajectory H18, where the comparison was HIGH in each case.  

**Unresolved Cases:**  
The effects of valves when the comparison is EQUAL or LOW are not determined by this data and may vary.  

**Observations:**  
- Trajectory H18 confirms the above rules for HIGH comparisons.  
- No evidence rules out alternative behaviors for EQUAL or LOW comparisons.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - When **A > B (HIGH)**, **A decreases by 1** and **B increases by 1**.  
   - Example: Trajectory `H19` Step 1: `[10,8,5,7]` → `[9,9,5,8]` (A-1, B+1).  

2. **V3 (C-D):**  
   - When **C < D (LOW)**, **both C and D increase by 1**.  
   - Example: Trajectory `H19` Step 2: `[9,9,5,8]` → `[9,8,6,9]` (C+1, D+1).  
   - Confirmed again in Step 6: `[6,9,8,10]` → `[6,8,9,11]` (C+1, D+1).  

**Untested Possibilities:**  
- **V1 (A-B) when A < B (LOW):** The trajectory shows inconsistent behavior (e.g., Step 3: `[9,8,6,9]` → `[8,9,6,10]` suggests A-1 and D+1, which may be an error or untested rule).  
- **V2 (B-C):** Only one instance exists (Step 7: `[6,8,9,11]` → `[7,8,10,11]`), where B remains unchanged, C increases, and A increases. This may indicate an untested or incomplete rule.  

**Conclusion:**  
- The rules for **V1 (HIGH)** and **V3 (LOW)** are supported by multiple observations in `H19`.  
- **V2** and **V1 (LOW)** require further testing to confirm consistent behavior.  

**Trajectory Evidence:**  
- `H19` Steps 1, 2, 6 confirm V1 (HIGH) and V3 (LOW) effects.  
- Ambiguity in Steps 3–5 suggests potential data inconsistencies or untested valve behaviors.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Behavior Based on Tank Comparisons

**Supported Rules:**
- **V3 (C-D):**
  - **EQUAL:** D increases by 1 (observed in trajectory H20 step 1).
  - **LOW (C < D):** B decreases by 1, C increases by 1, D increases by 1 (observed in H20 steps 2 and 8).
  - **HIGH (C > D):** B decreases by 1, D decreases by 1 (observed in H20 step 6).
- **V2 (B-C):**
  - **LOW (B < C):** A increases by 1, C increases by 1 (observed in H20 steps 3–5).
- **V1 (A-B):**
  - **EQUAL:** A decreases by 1 (observed in H20 step 7).

**Applicability:**
- Rules apply when the valve is opened **exactly once** and the comparison (HIGH, EQUAL, LOW) between the assigned tanks matches the observed case. Changes to non-connected tanks (e.g., B during V3) are inferred from trajectory data.

**Unresolved Cases:**
- **V1:** No observations for HIGH (A > B) or LOW (A < B) comparisons.
- **V2:** No observations for EQUAL (B = C) or HIGH (B > C) comparisons.
- **V3:** No observations for cases where changes to A or B occur beyond the established patterns (e.g., C > D with A or B changes).

**Evidence:**
- Trajectory H20 confirms the above rules for V3 (steps 1, 2, 6, 8), V2 (steps 3–5), and V1 (step 7). Other possibilities (e.g., V1 HIGH) remain untested.
</trajectory_skill>