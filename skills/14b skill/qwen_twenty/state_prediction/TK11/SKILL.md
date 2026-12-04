<trajectory_skill id="H01">


### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H01:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1, B increases by 1 (e.g., step 1: [6,6,4,3] → [5,7,4,3]).
   - **LOW (A < B):** A increases by 1, B decreases by 1 (e.g., step 3: [5,7,4,2] → [6,6,4,3]).
   - **HIGH (A > B):** Unconfirmed. Only one example shows B increasing by 1 without A changing (step 5: [6,5,3,3] → [6,6,3,3]), but this may not generalize.

2. **V2 (B-C):**
   - **HIGH (B > C):** C decreases by 1 (e.g., step 2: [5,7,4,3] → [5,7,4,2]).
   - **LOW (B < C):** Not tested in this trajectory.

3. **V3 (C-D):**
   - **HIGH (C > D):** C decreases by 1 (e.g., step 4: [6,6,4,3] → [6,5,3,3]), but D remains unchanged (possibly an error or untested behavior).

**Unresolved Cases:**
- V1’s effect when A > B is unconfirmed (only one example).
- V2’s effect when B < C is untested.
- V3’s effect on D when C > D is unclear (D unchanged in step 4, which may be an error or a rule not yet observed).

**Applicability:**
- The rules for V1 (EQUAL and LOW) and V2 (HIGH) are supported by trajectory H01. Other scenarios remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**

1. **V3 (C-D comparison):**
   - **EQUAL (C=D):**  
     Decrease B by 1, increase C by 1, decrease D by 1 (e.g., step 1: [4,6,4,4] → [4,5,5,3]).
   - **HIGH (C > D):**  
     Decrease B by 1, decrease C by 1 (e.g., steps 2-3: [4,5,5,3] → [4,4,4,3]).
   - **LOW (C < D):**  
     Increase B by 1 (e.g., step 6: [5,1,3,5] → [5,2,3,5]).

2. **V2 (B-C comparison):**
   - **EQUAL (B=C):**  
     Increase A by 1, decrease B by 1, increase D by 1 (e.g., step 4: [4,3,3,3] → [5,2,3,4]).
   - **LOW (B < C):**  
     Decrease B by 1, increase D by 1 (e.g., step 5: [5,2,3,4] → [5,1,3,5]).

**Unresolved Cases:**
- V2 behavior when **B > C** (HIGH) is untested.
- V1 rules are unknown (no steps in this trajectory involved V1).

**Evidence:**
- Rules derived from trajectory H02 steps 1–6, where valve actions and level changes align with the above patterns.
- All changes preserve non-negative levels (e.g., step 4: B=3 → 2, D=3 → 4).
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
    *Evidence from steps 3, 5, 7 of trajectory H03.*  
  - **EQUAL (A = B):** A decreases by 1, B increases by 1, D remains unchanged.  
    *Evidence from steps 4, 6 of trajectory H03.*  
- **V2 (B-C):**
  - **HIGH (B > C):** D decreases by 1.  
    *Evidence from steps 1, 2 of trajectory H03.*  

**Untested Possibilities:**
- **V1 (A-B):** Effects when A is HIGH (A > B) are untested.  
- **V2 (B-C):** Effects when B is EQUAL or LOW (B ≤ C) are untested.  

**Unresolved Cases:**  
No evidence rules out alternative explanations for untested scenarios. This skill applies to the observed conditions in trajectory H03 but cannot generalize beyond them.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H04:**
- **V1 (A-B):**
  - If **A is LOW** (A < B), increase A by 1 and decrease B by 1.
  - If **A is HIGH** (A > B), increase B by 1 (A remains unchanged).
- **V2 (B-C):**
  - If **B is LOW** (B < C), decrease B by 1 and increase C by 1.
- **V3 (C-D):**
  - If **C and D are EQUAL**, increase C by 1 and decrease D by 1.

**Unresolved Cases:**
- **V2** when B is HIGH (B > C) or EQUAL (B = C) is untested in this trajectory.
- **V3** when C is HIGH (C > D) or LOW (C < D) is untested (e.g., step 8 shows no change for C=6, D=8, which may indicate a rule or data inconsistency).

**Evidence:**
- Trajectory H04 confirms the above rules via observed transitions (steps 1, 2, 3, 4, 5, 6, 7, 8). 
- Step 7 (V2, B=4 < C=6 → B=3, C=6, D=8) introduces an inconsistency (D changes despite V2 only affecting B and C). This may reflect a data error or untested behavior. 

**Note:** These rules apply to the specific comparisons and valve actions observed in H04. Other scenarios (e.g., V2 when B ≥ C) remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
### Skill: V1 Behavior Based on A-B Comparison

**Supported Rules:**
- When **A and B are EQUAL**, opening **V1** transfers water from A to B: A decreases by 1, B increases by 1.
- When **A is LOW** (A < B), opening **V1** transfers water from B to A: A increases by 1, B decreases by 1.

**Applicability:**
- These rules apply to **V1** when comparing tanks A and B.
- Observed in trajectory **H05**: 
  - Step 1: EQUAL → [8,8,3,7] → [7,9,3,7].
  - Step 3: LOW (A=7 < B=9) → [7,9,3,6] → [8,8,3,6].

**Unresolved Cases:**
- **V2 and V3** behavior is inconclusive due to inconsistent or conflicting changes in the provided trajectory (e.g., D tank changes in Step 2 despite V2 affecting only B and C).
- **V3** in Step 4 shows no change despite C < D (LOW), which may indicate a rule not tested or an input error.

**Evidence:**
- Trajectory H05 confirms V1's behavior in EQUAL and LOW scenarios.
- No evidence rules out other possibilities for V2/V3 due to ambiguous data.
```
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Trajectory H06

**Supported Rules:**
- **V1 (A-B):** When **A is LOW** compared to B (A < B), the changes are:  
  - A: +1  
  - B: -1  
  - D: +1  
  *(Observed in step 4 of H06)*  

- **V2 (B-C):** When **B is HIGH** compared to C (B > C), the changes are:  
  - D: -1  
  *(Observed in steps 1 and 2 of H06)*  

- **V3 (C-D):** When **C is HIGH** compared to D (C > D), the changes are:  
  - B: -1  
  - C: -1  
  *(Observed in steps 3 and 5 of H06)*  

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H06. Other cases (e.g., EQUAL or LOW for these valves, or other valves) are **untested** and **not ruled out** by this evidence.  

**Unresolved Cases:**  
- No data exists for V1 when A is EQUAL or HIGH compared to B.  
- No data exists for V2 when B is EQUAL or LOW compared to C.  
- No data exists for V3 when C is EQUAL or LOW compared to D.  

**Trajectory Evidence:**  
- **H06**: Steps 1–5 confirm the above rules for the observed comparisons.  
- **No conflicting evidence** found in the trajectory.  

**Note:** These rules are provisional and should be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**  
- **V1 (A-B):** When A < B (LOW), A increases by 1, B decreases by 1, and D increases by 1.  
  - *Evidence:* Step 1 of H07: `[8,9,4,9]` → `[9,8,4,10]` (A: +1, B: -1, D: +1).  

- **V2 (B-C):** When B > C (HIGH), D decreases by 1.  
  - *Evidence:* Steps 2–6 of H07 (e.g., `[9,8,4,10]` → `[9,8,4,9]`, `[9,8,4,8]`, etc.).  

- **V3 (C-D):** When C < D (LOW), B increases by 1.  
  - *Evidence:* Step 4 of H07: `[9,8,4,8]` → `[9,9,4,8]` (B: +1).  

**Unresolved Cases:**  
- No observations for V1 (EQUAL, HIGH), V2 (EQUAL), or V3 (EQUAL, HIGH). These remain untested and could have alternative effects.  

**Applicability:**  
- The rules apply to the observed comparison states in H07. Other scenarios require further validation.  

**Note:** Trajectory H07 confirms the above rules but does not rule out variations for untested comparison cases.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H08:**

1. **V1 (A-B):**
   - **HIGH (A > B):** B increases by 1.  
     *Example: Step 2: A=9, B=8 → B becomes 9.*
   - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
     *Example: Step 3: A=9, B=9 → A=8, B=10.*
   - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
     *Example: Step 6: A=8, B=9 → A=9, B=8, D=4.*

2. **V2 (B-C):**
   - **HIGH (B > C):** D decreases by 1.  
     *Examples: Steps 4 and 7: B=10/C=7 or 8/C=6 → D=3.*

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, C decreases by 1.  
     *Examples: Steps 1 and 5: C=8/D=4 or 7/D=3 → B=8→7, C=8→7 or 7→6.*

**Applicability & Unresolved Cases:**
- The above rules are **supported** by the trajectory's steps (H08).  
- **Untested possibilities** include V2 in EQUAL/LOW cases and V3 in EQUAL/LOW cases.  
- No evidence rules out these untested scenarios, as the trajectory does not cover them.  

**Note:** This skill applies only to the valve-comparison cases observed in H08. Other instances may require further validation.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Valve Actions

**Observed Rules for Valve Changes:**

1. **V3 (C-D Pair):**  
   - **EQUAL (C = D):**  
     - B decreases by 1, C increases by 1, D decreases by 1.  
     *(Example: Step 1 of H09: [4,3,5,5] → [4,2,6,4])*  
   - **HIGH (C > D):**  
     - B decreases by 1, C decreases by 1, D remains unchanged.  
     *(Example: Step 3 of H09: [4,1,6,5] → [4,0,5,5])*  
   - **LOW (C < D):**  
     - B increases by 1, C and D remain unchanged.  
     *(Example: Step 5 of H09: [4,0,5,6] → [4,1,5,6])*  

2. **V2 (B-C Pair):**  
   - **LOW (B < C):**  
     - B decreases by 1.  
     - D increases by 1 **only when D is not already at a level that would exceed the goal** (e.g., Step 2 and Step 8 of H09).  
     *(Inconsistent in Step 4 and Step 6 of H09, where D did not change despite B being LOW.)*  

**Unresolved Cases:**  
- The exact condition under which V2 affects D (e.g., when D is "not at a critical level") remains untested.  
- The trajectory does not confirm whether V2's D+1 is a universal rule or context-dependent.  

**Supported Rules:**  
- V3's changes are fully consistent with all observed steps.  
- V2's B-1 is confirmed in all cases where B < C.  

**Trajectory Evidence:**  
- **H09 Steps 1, 3, 5:** Confirm V3's EQUAL, HIGH, and LOW rules.  
- **H09 Steps 2, 8:** Confirm V2's B-1 and D+1 when B < C.  

**Conclusion:**  
Apply V3's changes based on C-D comparison, and V2's B-1 when B < C. Further testing is needed to clarify V2's effect on D.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
### Skill: Valve Action Effects from Trajectory H10

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** Decrease A by 1, increase B by 1 (e.g., step 3: [7,7,9,9] → [6,8,9,9]).
   - **LOW (A < B):** Increase A by 1, decrease B by 1, increase D by 1 (e.g., step 4: [6,8,9,9] → [7,7,9,10]).

2. **V2 (B-C):**
   - **LOW (B < C):** Decrease B by 1, increase D by 1 (e.g., step 2: [7,8,9,8] → [7,7,9,9]).

3. **V3 (C-D):**
   - **HIGH (C > D):** Decrease B by 1, decrease C by 1 (e.g., step 1: [7,9,10,8] → [7,8,9,8]).

**Unresolved Cases:**
- V1 effects for **HIGH (A > B)**, V2 effects for **EQUAL (B = C)** or **HIGH (B > C)**, and V3 effects for **EQUAL (C = D)** or **LOW (C < D)** are untested in this trajectory. No evidence rules them out.

**Applicability:**  
These rules apply to the observed conditions in trajectory H10. Other scenarios require further testing.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H11:**
1. **V1 (A-B comparison):**
   - **EQUAL (A=B):** A-1, B+1, C/D unchanged.
   - **LOW (A < B):** A+1, B-1, D+1, C unchanged.
2. **V3 (C-D comparison):**
   - **HIGH (C > D):** B-1, C-1, A/D unchanged.
3. **V2 (B-C comparison):**
   - **LOW (B < C):** B-1, D+1, A/C unchanged.

**Applicability:**  
These rules apply to the specific comparison states and valve actions observed in H11. For example, when V1 is opened and A=B, the system reduces A and increases B. When V2 is opened and B < C, it reduces B and increases D.

**Unresolved Cases:**  
- No evidence rules out alternative changes for valves in untested comparison states (e.g., V1 in HIGH, V3 in EQUAL/LOW, V2 in HIGH/EQUAL).  
- No data confirms whether these changes are consistent across different initial states or valve usages.  

**Cited Trajectory:** H11 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules (from trajectory H12):**
1. **V1 (A-B):**  
   - If **A > B** (HIGH), **B +1**.  
   - *Untested:* A = B, A < B.

2. **V2 (B-C):**  
   - If **B = C** (EQUAL), **A +1, B -1, D +1**.  
   - If **B > C** (HIGH), **D -1**.  
   - *Untested:* B < C (LOW).

3. **V3 (C-D):**  
   - If **C < D** (LOW), **B +1**.  
   - *Untested:* C = D, C > D.

**Unresolved Cases:**  
- No evidence for V1 when A = B or A < B.  
- No evidence for V2 when B < C.  
- No evidence for V3 when C = D or C > D.  

**Applicability:**  
- Only the tested comparison cases (EQUAL for V2, HIGH for V1/V2, LOW for V3) are confirmed.  
- Other scenarios remain untested and may follow different rules.  
```
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Valve V3

**Observed Rules from Trajectory H13:**
- **When V3 opens and C > D (HIGH):**  
  - B decreases by 1  
  - C decreases by 1  
  - A and D remain unchanged  

- **When V3 opens and C == D (EQUAL):**  
  - B decreases by 1  
  - C increases by 1  
  - D decreases by 1  
  - A remains unchanged  

**Untested Possibility:**  
- The effect of V3 when **C < D (LOW)** is not observed in this trajectory.  

**Evidence from H13:**  
- Steps 1–2 (C > D): Confirmed the HIGH-case changes (B-1, C-1).  
- Steps 3 and 6 (C == D): Confirmed the EQUAL-case changes (B-1, C+1, D-1).  
- No steps tested the LOW case (C < D).  

**Applicability:**  
- These rules apply to V3 based on comparisons between C and D.  
- Changes to A are always 0 for V3.  

**Unresolved Cases:**  
- The LOW case (C < D) for V3 remains untested and requires further observation.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Valve Operations

**Observed Rules (Established by Trajectory H14):**

1. **V1 (A-B Valve):**  
   - *When A > B (HIGH):*  
     - **A:** 0  
     - **B:** +1  
     - **C:** 0  
     - **D:** 0  
   - *Untested Cases:* A == B (EQUAL) or A < B (LOW).

2. **V2 (B-C Valve):**  
   - *When B == C (EQUAL):*  
     - **A:** +1  
     - **B:** -1  
     - **C:** 0  
     - **D:** +1  
   - *When B < C (LOW):*  
     - **A:** 0  
     - **B:** -1  
     - **C:** 0  
     - **D:** +1  
   - *When B > C (HIGH):*  
     - **A:** 0  
     - **B:** 0  
     - **C:** 0  
     - **D:** -1  

3. **V3 (C-D Valve):**  
   - *No observations; all cases untested.*

**Unresolved Cases:**  
- V1's behavior when A == B or A < B.  
- V3's behavior for all comparison states (C vs. D).  

**Evidence from H14:**  
- V1's HIGH case (A > B) consistently increases B by 1.  
- V2's changes align with observed transitions for EQUAL, LOW, and HIGH comparisons.  
- The goal [7,5,4,8] was not reached due to insufficient budget or untested rules (e.g., V3).  

**Application:**  
Use established V1 and V2 rules for known comparisons. Avoid assumptions about untested cases (e.g., V1 EQUAL/LOW, V3).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: V1 Low-to-High Adjustment

**Observations from Trajectory H15:**  
- When **V1** is opened and **A is LOW** compared to B (e.g., step 2: [7,10,6,7] → [8,9,6,8], step 5: [8,9,6,5] → [9,8,6,6]), **A increases by 1** and **B decreases by 1**.  
- This pattern is **confirmed by two distinct steps** in the trajectory, indicating a reliable rule for V1 under the "LOW" comparison.  

**Unresolved Cases:**  
- **V2** and **V3** behavior remains **untested** in this trajectory. For example, in step 1 (V2 opened with B=10, C=6), the observed change (D decreases) contradicts the valve's assignment to B and C, suggesting either data inconsistency or unobserved rules.  
- **V2** could have different effects under "HIGH," "EQUAL," or "LOW" comparisons, but no consistent pattern is evident in the given steps.  

**Applicability:**  
- Apply the **V1 LOW rule** when A < B.  
- Avoid assuming V2/V3 rules until further evidence is available.  

**Citations:**  
- Confirmed by steps 2 and 5 of trajectory H15.  
- Inconsistent V2 behavior in steps 1, 3, 6, and 7.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Valve Actions

**Supported Rules:**  
- **V3 (C-D comparison):** When C is HIGH compared to D, opening V3 decreases B and C by 1, leaving A and D unchanged.  
- **V2 (B-C comparison):** When B is LOW compared to C, opening V2 decreases B by 1 and increases D by 1, leaving A and C unchanged.  

**Applicability:**  
These rules apply to the observed cases in trajectory **H16**, where:  
- V3 was opened with C > D (HIGH), resulting in [0, -1, -1, 0] changes.  
- V2 was opened with B < C (LOW), resulting in [0, -1, 0, +1] changes.  

**Unresolved Cases:**  
- No evidence exists for V3 in EQUAL or LOW (C < D) comparisons, or for V2 in HIGH (B > C) or EQUAL comparisons.  
- Other valves (V1) are not tested in this trajectory.  

**Note:** These rules are specific to the observed conditions and do not generalize beyond the tested scenarios.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Effect Rules from Trajectory H17

**Observed Rules:**
1. **V3 (C-D) when C is LOW**:  
   - **B increases by +1** (confirmed in steps 1 and 3 of H17).  
   - Other tanks (A, C, D) remain unchanged.  

2. **V2 (B-C) when B is HIGH**:  
   - **D decreases by -1** (step 2 of H17).  
   - Other tanks (A, B, C) remain unchanged.  

3. **V1 (A-B) when A is LOW**:  
   - **A increases by +1, B decreases by -1, D increases by +1** (step 4 of H17).  

4. **V1 (A-B) when A is EQUAL**:  
   - **A decreases by -1, B increases by +1** (step 5 of H17).  

**Unresolved Cases:**  
- Effects of **V1 when A is HIGH** (untested).  
- Effects of **V2 when B is LOW/EQUAL** (untested).  
- Effects of **V3 when C is HIGH/EQUAL** (untested).  

**Evidence:**  
- Rules 1–4 are derived from observed transitions in H17.  
- Unresolved cases remain **untested** and **not ruled out** by this trajectory.  

**Applicability:**  
- Apply observed rules to similar valve-comparison states.  
- Avoid assuming effects for untested scenarios (e.g., V3 with C HIGH).  

**Trajectory ID:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Valve Operations

**Observed Rules from Trajectory H18:**
- **V1 (A vs B):** When `A > B` (HIGH), **B increases by 1**.  
  *(Observed in step 6: [8,4,3,0] → [8,5,3,0].)*  
- **V2 (B vs C):** When `B > C` (HIGH), **D decreases by 1** (clamped to 0 if already 0).  
  *(Observed in steps 1, 3: [8,6,5,2] → [8,6,5,1], [8,5,4,1] → [8,5,4,0].)*  
- **V3 (C vs D):** When `C > D` (HIGH), **B and C decrease by 1**.  
  *(Observed in steps 2, 4: [8,6,5,1] → [8,5,4,1], [8,5,4,0] → [8,4,3,0].)*  

**Applicability:**  
These rules apply **only when the comparison between the valve’s assigned tanks is HIGH** (left > right).  

**Unresolved Cases:**  
- **EQUAL or LOW comparisons** for any valve are **untested** in this trajectory.  
- **Interactions** with other valves (e.g., simultaneous changes) are not observed here.  

**Key Constraints:**  
- Changes are applied **simultaneously** to all four tanks.  
- Levels **cannot drop below 0** (e.g., step 5: D = 0 → no further decrease).  

**Evidence:**  
- Trajectory H18 steps 1–6 confirm the above patterns under HIGH conditions.  
- No evidence supports or contradicts rules for EQUAL/LOW comparisons.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill: Valve Behavior from Trajectory H19

**Supported Rules:**
1. **V1 (A-B):** When A is HIGH compared to B, B increases by +1, and A remains unchanged.  
   - Observed in step 4: [6,2,5,5] → [6,3,5,5] (B+1, A=0).  

2. **V3 (C-D):**  
   - When C is HIGH compared to D, C decreases by -1, and D remains unchanged.  
     - Observed in step 3: [6,3,6,5] → [6,2,5,5] (C-1, D=0).  
   - When C is EQUAL to D, C increases by +1, and D decreases by -1.  
     - Observed in step 5: [6,3,5,5] → [6,2,6,4] (C+1, D-1).  

**Unresolved Cases:**  
- **V2 (B-C):** When B is LOW compared to C, the behavior is inconsistent:  
  - Steps 1 and 6: B-1, C=0 (e.g., [6,5,6,3] → [6,4,6,4]).  
  - Step 2: B-1, C-1, D+1 (e.g., [6,4,6,4] → [6,3,6,5]).  
    - **Conflict:** D should not change under V2 (assigned to B-C), suggesting a data anomaly or untested edge case.  

**Untested Possibilities:**  
- V2's effect when B is LOW may depend on other factors (e.g., tank D's state), but this is not supported by evidence.  
- No observations for V2 when B is HIGH or EQUAL.  

**Conclusion:**  
The rules for V1 and V3 are well-supported by trajectory H19. For V2, the LOW comparison case shows partial consistency but requires further testing to resolve contradictions.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When opening a valve, the following changes are observed:  
- **V1 (A vs B):**  
  - **HIGH (A > B):** B increases by 1.  
  - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
  - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
- **V2 (B vs C):**  
  - **EQUAL (B = C):** A increases by 1, B decreases by 1, D increases by 1.  
  - **LOW (B < C):** B decreases by 1, D increases by 1.  
- **V3 (C vs D):**  
  - **LOW (C < D):** B increases by 1.  

**Unresolved Cases:**  
- V2's **HIGH (B > C)** and V3's **HIGH (C > D)** and **EQUAL (C = D)** cases are untested in this trajectory.  
- All observed changes align with trajectory **H20** (e.g., steps 1–8).  

This skill captures confirmed behavior for observed comparisons but does not rule out alternative effects for untested cases.
</trajectory_skill>