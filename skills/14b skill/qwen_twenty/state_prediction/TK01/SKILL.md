<trajectory_skill id="H01">


### Skill: Valve Action Patterns from Trajectory H01

**Observed Rules:**
1. **V1 (A-B)**: When **A > B (HIGH)**, increases A by +1 and C by +1 (e.g., Step 1 and 4: `[8,4,2,3]` → `[9,4,3,3]` and `[8,5,2,5]` → `[9,5,3,5]`).
2. **V2 (B-C)**: When **B > C (HIGH)**, increases B by +1 and D by +1 (e.g., Step 2 and 5: `[9,4,3,3]` → `[9,5,3,4]` and `[9,5,3,5]` → `[9,6,3,6]`).
3. **V3 (C-D)**: When **C < D (LOW)**, decreases A by -1 and C by -1, increases D by +1 (e.g., Step 3 and 6: `[9,5,3,4]` → `[8,5,2,5]` and `[9,6,3,6]` → `[8,6,2,7]`).

**Applicability:**  
These rules apply to the observed comparison states in trajectory H01. The changes are consistent across repeated cases (e.g., V1 HIGH in Steps 1 and 4).

**Unresolved Cases:**  
- **Untested possibilities**: The behavior of valves when comparisons are **EQUAL** (e.g., A = B for V1) or the opposite of observed cases (e.g., V3 when C ≥ D) is not determined by this trajectory.  
- **No evidence** for changes in other scenarios (e.g., V1 when A < B or V2 when B ≤ C).

**Conclusion:**  
This trajectory confirms specific valve action patterns for the tested comparison states. Future tasks should verify untested cases (e.g., EQUAL comparisons) to complete the rule set.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
- **V1 when A=B:** Increases B by 1 (observed in H02 step 1).  
- **V1 when A>HIGH B:** Increases A and C by 1 (observed in H02 steps 4 and 6).  
- **V3 when C>HIGH D:** Increases A and C by 1 (observed in H02 steps 2 and 3).  
- **V2 when B<LOW C:** No changes (observed in H02 step 5).  

**Unresolved Cases:**  
- V1's behavior when A < B (LOW) is untested.  
- V3's behavior when C = D or C < D is untested.  
- V2's behavior when B = C or B > C is untested.  

**Evidence:**  
- H02 confirms specific valve responses for observed comparisons.  
- No evidence rules out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** `[A:0, B:+1, C:0, D:0]`  
     *Observed in step 3 (before: [6,6,8,3] → after: [6,7,8,3]).*
   - **HIGH (A > B):** `[A:+1, B:0, C:+1, D:0]`  
     *Observed in step 6 (before: [7,6,10,2] → after: [8,6,11,2]).*

2. **V2 (B-C):**
   - **EQUAL (B = C):** `[A:0, B:0, C:+1, D:0]`  
     *Observed in step 1 (before: [5,6,6,3] → after: [5,6,7,3]).*
   - **LOW (B < C):** `[A:0, B:-1, C:+1, D:-1]`  
     *Observed in step 4 (before: [6,7,8,3] → after: [6,6,9,2]).*

3. **V3 (C-D):**
   - **HIGH (C > D):** `[A:+1, B:0, C:+1, D:0]`  
     *Observed in steps 2 and 5 (before: [5,6,7,3] → after: [6,6,8,3]; before: [6,6,9,2] → after: [7,6,10,2]).*

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **LOW (B > A)**.
- **V2 (B-C):** No evidence for **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **EQUAL (C = D)** or **LOW (C < D)**.

**Trajectory Context:**  
- **H03** confirms the above rules for tested conditions.  
- Other scenarios (e.g., V1 when B > A) remain untested and are not ruled out.  

This skill applies to future tasks in the same instance.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Valve Actions in Trajectory H04

**Supported Rules:**
- **V1 (A vs B):**  
  When **A > B (HIGH)**, the changes are:  
  - A: +1  
  - B: 0  
  - C: +1  
  - D: 0  
  *Observed in steps 1 and 5 of H04.*

- **V3 (C vs D):**  
  - **C = D (EQUAL):** D increases by 1.  
    *Observed in steps 2 and 6 of H04.*  
  - **C < D (LOW):** A decreases by 1, C decreases by 1, D increases by 1.  
    *Observed in step 3 of H04.*

- **V2 (B vs C):**  
  When **B < C (LOW):** B decreases by 1, C increases by 1, D decreases by 1.  
  *Observed in step 4 of H04.*

**Unresolved Cases:**  
- V1 in **EQUAL** or **LOW** comparisons (A = B or A < B).  
- V2 in **HIGH** (B > C) or **EQUAL** (B = C).  
- V3 in **HIGH** (C > D).  

These untested scenarios remain possible and are not ruled out by the evidence. The rules above are derived directly from the observed steps in H04.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H05:**

1. **V2 (B ↔ C):**
   - **EQUAL (B = C):** C increases by 1, B remains unchanged.  
     *(Observed in Step 1: [6,7,7,5] → [6,7,8,5])*.
   - **LOW (B < C):** B decreases by 1, C increases by 1.  
     *(Observed in Steps 2 and 4: [6,7,8,5] → [6,6,9,4]; [6,7,9,4] → [6,6,10,3])*.

2. **V1 (A ↔ B):**
   - **EQUAL (A = B):** B increases by 1, A remains unchanged.  
     *(Observed in Step 3: [6,6,9,4] → [6,7,9,4])*.

3. **V3 (C ↔ D):**
   - **HIGH (C > D):** C increases by 1, D remains unchanged.  
     *(Observed in Steps 5 and 6: [6,6,10,3] → [7,6,11,3]; [7,6,11,3] → [8,6,12,3])*.

**Unresolved Cases:**
- **V1 (A ↔ B):** No data for HIGH (A > B) or LOW (A < B) comparisons.
- **V2 (B ↔ C):** No data for HIGH (B > C) comparisons.
- **V3 (C ↔ D):** No data for EQUAL (C = D) or LOW (C < D) comparisons.

**Conclusion:**  
The trajectory confirms specific valve behaviors for EQUAL and LOW comparisons in V1, V2, and V3. However, other scenarios (e.g., HIGH comparisons for V1/V2/V3) remain untested and cannot be generalized from this instance. Apply the observed rules where applicable, and avoid assuming effects for untested cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
- **EQUAL comparison**: When a valve is opened and the left tank level equals the right, the **right tank increases by 1** (e.g., V2: B=C → C+1; V1: A=B → B+1; V3: C=D → D+1).
- **LOW comparison**: When the left tank is lower than the right, the **left tank decreases by 1** and the **right increases by 1** (e.g., V1: A < B → A-1, B+1; V3: C < D → C-1, D+1).

**Applicability:**
- These rules align with the observed trajectory **H06**, where all steps with EQUAL or LOW comparisons followed the described changes. For example:
  - Step 1: V2 (B=C=3 → C+1).
  - Step 5: V1 (A=3 < B=4 → A-1, B+1).
  - Step 6: V3 (C=4 < D=5 → C-1, D+1).

**Unresolved Cases:**
- **HIGH comparison** (left > right) is untested in this trajectory. No evidence confirms whether the left tank would increase or decrease, or if the right tank would change. This remains an open possibility requiring further observation.

**Caveats:**
- The rules are derived from a single trajectory and may not generalize to all scenarios. For instance, the HIGH case could involve different behavior (e.g., left tank decreases, right increases, or both change differently).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Behavior Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** A decreases by 1, B increases by 1 (Observed in steps 4 and 6 of H07).
   - **EQUAL (A = B):** B increases by 1, A remains unchanged (Observed in step 2 of H07).

2. **V2 (B-C):**
   - **EQUAL (B = C):** C increases by 1, B remains unchanged (Observed in steps 1 and 3 of H07).

3. **V3 (C-D):**
   - **HIGH (C > D):** C increases by 1, D remains unchanged (Observed in step 5 of H07).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **HIGH (A > B)** behavior.
- **V2 (B-C):** No evidence for **LOW (B < C)** or **HIGH (B > C)** behavior.
- **V3 (C-D):** No evidence for **EQUAL (C = D)** behavior.

**Applicability:**  
This skill applies to scenarios where valve actions are triggered by specific tank comparisons (LOW, EQUAL, HIGH). The observed rules are derived from H07's trajectory, but untested cases (e.g., V1 when A > B) remain unresolved. Future tasks should validate these rules or explore untested conditions.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Valve Actions

**Observed Rules:**

1. **V2 (B & C):**
   - **EQUAL (B = C):**  
     Increases C by +1.  
     *(Trajectory H08, Step 2: [2,2,2,7] → [2,2,3,7])*
   - **LOW (B < C):**  
     Decreases B by -1, increases C by +1, decreases D by -1.  
     *(Trajectory H08, Steps 3–4: [2,2,2,7] → [2,1,4,6] and [2,1,4,6] → [2,0,5,5])*  

2. **V3 (C & D):**
   - **LOW (C < D):**  
     Decreases A by -1, decreases C by -1, increases D by +1.  
     *(Trajectory H08, Step 1: [3,2,3,6] → [2,2,2,7])*
   - **HIGH (C > D):**  
     Increases A by +1, increases C by +1.  
     *(Trajectory H08, Step 6: [3,0,6,5] → [4,0,7,5])*  

3. **V1 (A & B):**
   - **HIGH (A > B):**  
     Increases A by +1, increases C by +1.  
     *(Trajectory H08, Step 5: [2,0,5,5] → [3,0,6,5])*  

**Unresolved Cases:**  
- V1 behavior for EQUAL (A = B) or LOW (A < B) comparisons.  
- V3 behavior for EQUAL (C = D) comparisons.  
- V2 behavior for HIGH (B > C) comparisons.  

**Applicability:**  
The rules above apply to the observed comparison cases in the trajectory. Other scenarios remain untested and cannot be ruled out.  

**Example Evidence:**  
- *V2 (LOW):* Steps 3–4 of H08 show consistent -1/-1/+1/+0 changes across B, C, D.  
- *V3 (LOW):* Step 1 of H08 shows -1/-1/+1 changes in A, C, D.  
- *V1 (HIGH):* Step 5 of H08 shows +1/+0/+1 changes in A, C.  

**Note:** All changes occur simultaneously, and negative levels are clamped to zero.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules Based on Trajectory H09

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL**: B increases by 1 (e.g., step 2: [7,7] → [7,8]).
  - **LOW (A < B)**: A decreases by 1, B increases by 1 (e.g., step 3: [7,8] → [6,9]).
- **V2 (B-C):**
  - **HIGH (B > C)**: B increases by 1, C unchanged (e.g., steps 4 and 6: [9,4] → [10,4]; [10,3] → [11,3]).
- **V3 (C-D):**
  - **EQUAL**: D increases by 1 (e.g., step 1: [5,5] → [5,6]).
  - **LOW (C < D)**: C decreases by 1, D increases by 1 (e.g., step 5: [5,6] → [4,7]).

**Unresolved Cases:**
- **V2 (B-C):** No observations for EQUAL or LOW comparisons. These remain untested.
- **V1 (A-B):** No observations for HIGH (A > B) comparisons.
- **V3 (C-D):** No observations for HIGH (C > D) comparisons.

**Applicability:**
These rules apply to the specific comparisons and valves observed in trajectory H09. Untested scenarios (e.g., V2 in EQUAL/LOW, V1/V3 in HIGH) are not ruled out and require further validation. The current rules may not suffice to achieve the goal in this instance.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill: Valve Effects Based on Comparison**

- **V1 (A vs B):**
  - *EQUAL*: B increases by 1 (Observed in H10 step 2).
  - *LOW (A < B)*: A decreases by 1, B increases by 1, C decreases by 1 (Observed in H10 step 3).
  - *HIGH (A > B)*: Not tested; no evidence to rule out.

- **V2 (B vs C):**
  - *HIGH (B > C)*: B increases by 1, D increases by 1 (Observed in H10 steps 5 and 6).
  - *EQUAL* and *LOW*: Not tested; no evidence to rule out.

- **V3 (C vs D):**
  - *EQUAL*: D increases by 1 (Observed in H10 step 1).
  - *LOW (C < D)*: C decreases by 1, D increases by 1 (Observed in H10 step 4).
  - *HIGH (C > D)*: Not tested; no evidence to rule out.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H11:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** Increases B by 1.  
     *(Observed in step 2: [3,3,2,2] → [3,4,2,3])*  
   - **LOW (A < B):** Decreases A by 1, increases B by 1.  
     *(Observed in step 3: [3,4,2,3] → [2,5,1,3])*  

2. **V2 (B-C):**
   - **HIGH (B > C):** Increases B by 1, leaves C unchanged.  
     *(Observed in steps 4–5: [2,5,1,3] → [2,6,1,4] and [2,6,1,4] → [2,7,1,5])*  

3. **V3 (C-D):**
   - **EQUAL (C = D):** Increases D by 1.  
     *(Observed in step 1: [3,3,2,2] → [3,3,2,3])*  
   - **LOW (C < D):** Decreases C by 1, increases D by 1.  
     *(Observed in step 6: [2,7,1,5] → [1,7,0,6])*  

**Unresolved Cases:**
- **V2 (B-C):** No observations for EQUAL (B = C) or LOW (B < C) comparisons.  
- **V3 (C-D):** No observations for HIGH (C > D) comparisons.  

**Applicability:**  
The rules above apply to the observed comparison states in the trajectory. Unlisted cases (e.g., V2 on EQUAL/LOW, V3 on HIGH) remain untested and may differ.  

**Evidence:**  
- Trajectory H11 confirms the rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (EQUAL/LOW).  
- No contradictions in the recorded steps.  

**Note:** This skill does not claim exclusivity (e.g., "always" or "never") due to limited data.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** When **A is LOW** compared to B (A < B), opening V1 decreases A by 1, increases B by 1, decreases C by 1, and leaves D unchanged.  
  *Observed in steps 3 and 4 of trajectory H12.*  
- **V2 (B-C):**  
  - When **B is LOW** compared to C (B < C), opening V2 decreases B by 1 and increases C by 1.  
    *Observed in step 2 of H12.*  
  - When **B is EQUAL** to C (B = C), opening V2 increases C by 1.  
    *Observed in step 5 of H12.*  
- **V3 (C-D):** When **C is EQUAL** to D (C = D), opening V3 increases D by 1.  
  *Observed in steps 1 and 6 of H12.*  

**Unresolved Cases:**  
- **V1 (A-B):** Effects when A is HIGH (A > B) or EQUAL (A = B) are untested.  
- **V2 (B-C):** Effects when B is HIGH (B > C) are untested.  

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H12. Other scenarios require further testing.  

**Evidence:**  
- Trajectory H12 steps 1–6 confirm the above patterns.  
- No contradictions in the observed changes.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill: Valve Operation Based on Tank Comparisons**

**Supported Rules:**
- **V1 (A-B):** When A is **HIGH** compared to B, opening V1 increases **A by 1** and **C by 1**.  
- **V2 (B-C):** When B is **HIGH** compared to C, opening V2 increases **B by 1** and **D by 1**.  
- **V3 (C-D):** When C is **LOW** compared to D, opening V3 decreases **C by 1** and increases **D by 1**.  

**Applicability:**  
These rules are derived from the successful trajectory **H13**, where the observed changes matched these patterns. For example:  
- In step 3 (V1 opened with A=8 > B=5), A increased to 9 and C increased to 4.  
- In step 2 (V2 opened with B=4 > C=3), B increased to 5 and D increased to 7.  
- In step 1 (V3 opened with C=4 < D=5), C decreased to 3 and D increased to 6.  

**Unresolved Cases:**  
- The effects of **EQUAL** comparisons (e.g., A=B, B=C, C=D) or **LOW** comparisons for V1/V2 are not tested in this trajectory.  
- Alternative explanations for changes (e.g., valve interactions with other tanks) remain possible but are not ruled out by this data.  

**Evidence:**  
- Trajectory **H13** confirms the rules for **HIGH** comparisons in V1/V2 and **LOW** in V3.  
- No evidence contradicts these rules in this instance.  

**Note:** These rules are specific to the observed behavior in this trajectory and may not generalize without further testing.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Valve Effects

**Observed Rules from Trajectory H14:**
1. **V2 (B vs. C) in HIGH (B > C):**  
   - Increases **B** by 1 and **D** by 1.  
   - *Evidence:* Steps 2–7 (all V2 actions when B > C).  

2. **V3 (C vs. D) in LOW (C < D):**  
   - Decreases **A** by 1, **C** by 1, and increases **D** by 1.  
   - *Evidence:* Step 1 (V3 action when C=7 < D=10).  

**Unresolved Cases:**  
- **V2 in EQUAL (B = C)** or **LOW (B < C):** Not tested in H14.  
- **V3 in HIGH (C > D)** or **EQUAL (C = D):** Not tested in H14.  

**Applicability:**  
- Apply the observed rules when the comparison matches the tested condition (e.g., V2 HIGH, V3 LOW).  
- Avoid assuming effects for untested conditions (e.g., V2 EQUAL, V3 HIGH).  

**Example:**  
If B > C and V2 is opened, increase B and D by 1. If C < D and V3 is opened, decrease A and C by 1, increase D by 1.  

**Note:** This skill is based on H14’s trajectory and does not generalize beyond the observed cases.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When opening **V2** with **B < C** (LOW), decrease **B** by 1, increase **C** by 1, and decrease **D** by 1 (observed in H15 steps 2, 4, 5, 7). When opening **V1** with **A > B** (HIGH), increase **A** and **C** by 1 (observed in H15 steps 3 and 8). When opening **V3** with **C > D** (HIGH), increase **C** by 1; when **C = D** (EQUAL), increase **D** by 1 (observed in H15 steps 1 and 6).  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H15. Untested possibilities include **V2** when **B > C** (HIGH) or **V3** when **C < D** (LOW). No evidence rules out alternative effects for untested cases.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
- *V1 (A-B):* When **A > B (HIGH)**, apply **[A+1, B 0, C+1, D 0]** (confirmed in H16 steps 1 and 3).  
- *V2 (B-C):* When **B < C (LOW)**, apply **[B-1, C+1, D-1, A 0]** (confirmed in H16 steps 2 and 4).  
- **Untested:** Rules for V1 (EQUAL, LOW) and V2 (EQUAL, HIGH) are not validated by H16.  
- **Evidence:** H16 demonstrates consistent changes for the tested comparisons but does not exclude alternative behaviors in untested cases.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
# Skill: Valve Effect Inference from Trajectory H17

**Observed Rules:**
- **V1 (A-B comparison):** When A is HIGH (A > B), opening V1 increases A and C by 1, leaving B and D unchanged.  
  *Evidence:* Steps 2–4 (before [6,2,7,3] → after [7,2,8,3], etc.).

- **V2 (B-C comparison):** When B is LOW (B < C), opening V2 decreases B by 1, increases C by 1, and decreases D by 1.  
  *Evidence:* Steps 1 and 5 (before [6,3,6,4] → after [6,2,7,3], and before [9,2,10,3] → after [9,1,11,2]).

**Unresolved Cases:**
- Effects of V1 when A is EQUAL or LOW relative to B.
- Effects of V2 when B is HIGH or EQUAL to C.
- Effects of V3 (C-D comparison) are untested in this trajectory.

**Note:** The observed rules are specific to the comparison states and valves in this trajectory. Other scenarios (e.g., V3 actions, different comparison outcomes) remain untested and require further data.
```
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Outcomes from Observed Trajectory H18

**Supported Rules:**
- **V2 (B vs C):**
  - **EQUAL (B=C):** `[0, 0, +1, 0]` (e.g., step 1: B=6, C=6 → C increases by 1).
  - **LOW (B < C):** `[0, -1, +1, -1]` (e.g., steps 3–4: B=6, C=8 → B decreases by 1, C increases by 1, D decreases by 1).
- **V1 (A vs B):**
  - **HIGH (A > B):** `[+1, 0, +1, 0]` (e.g., steps 5–6: A=6, B=4 → A increases by 1, C increases by 1).
- **V3 (C vs D):**
  - **HIGH (C > D):** `[+1, 0, +1, 0]` (e.g., step 2: C=7, D=2 → A increases by 1, C increases by 1).

**Unresolved Cases:**
- **V2 (B vs C):** No observed cases for **HIGH (B > C)**.
- **V1 (A vs B):** No observed cases for **EQUAL (A=B)** or **LOW (A < B)**.
- **V3 (C vs D):** No observed cases for **EQUAL (C=D)** or **LOW (C < D)**.

**Observations from H18:**  
The trajectory confirms specific four-tank changes for the tested comparison cases. However, untested scenarios (e.g., V2 when B > C) remain uncertain. Future actions should avoid assuming rules for unobserved conditions.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H19:**

1. **V2 (B-C Valve):**  
   - When **B is LOW** compared to C (B < C):  
     - **B decreases by 1**, **C increases by 1**.  
     - **D may decrease by 1** (unconfirmed pattern in step 4).  
   - *Untested:* Effects when B is HIGH or EQUAL to C.

2. **V3 (C-D Valve):**  
   - When **C is HIGH** compared to D (C > D):  
     - **C increases by 1**, **A increases by 1**.  
   - *Untested:* Effects when C is LOW or EQUAL to D.

3. **V1 (A-B Valve):**  
   - When **A is HIGH** compared to B (A > B):  
     - **A increases by 1**, **C increases by 1**.  
   - *Untested:* Effects when A is LOW or EQUAL to B.

**Limitations & Unresolved Cases:**  
- The observed patterns involve **non-local changes** (e.g., V3 affecting A, V1 affecting C), which are not directly tied to the valve’s assigned tanks. These may be coincidental or part of a broader rule not tested here.  
- **No evidence** for valve behavior in other comparison cases (e.g., V2 when B = C or B > C).  
- **Unconfirmed** whether D’s changes (e.g., step 4) are systematic or anomalies.  

**Trajectory Evidence:**  
- Steps 2, 4 (V2: B LOW → B-1, C+1).  
- Steps 3, 6 (V3: C HIGH → A+1, C+1).  
- Steps 5, 7 (V1: A HIGH → A+1, C+1).  

**Conclusion:**  
These rules apply **only to the observed conditions** in H19. Further testing is required to confirm or refute their generality.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Effect Patterns from Trajectory H20

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - When **A is HIGH** compared to B (e.g., A=8, B=6), opening V1 increases A and C by 1, leaving B and D unchanged: `[+1, 0, +1, 0]`.

2. **V2 (B-C comparison):**  
   - When **B is LOW** compared to C (e.g., B=7, C=9), opening V2 decreases B by 1, increases C by 1, and decreases D by 1, leaving A unchanged: `[0, -1, +1, -1]`.

3. **V3 (C-D comparison):**  
   - When **C is HIGH** compared to D (e.g., C=10, D=9), opening V3 increases A and C by 1, leaving B and D unchanged: `[+1, 0, +1, 0]`.

**Applicability:**  
These rules apply to the observed comparisons in trajectory H20. The changes are consistent across multiple steps for each valve and comparison case.

**Unresolved Cases:**  
- No evidence exists for **V1 when A is EQUAL or LOW** to B, **V2 when B is EQUAL or HIGH** to C, or **V3 when C is EQUAL or LOW** to D. These scenarios remain untested and cannot be ruled out.  

**Citations:**  
- Trajectory H20 steps confirm the above rules for comparisons:  
  - V1 (A HIGH): Steps 3, 4, 8.  
  - V2 (B LOW): Steps 1, 6.  
  - V3 (C HIGH): Steps 2, 4, 5, 7, 8.  

**Note:** The skill reflects confirmed patterns but avoids overgeneralization beyond the observed comparisons.
</trajectory_skill>