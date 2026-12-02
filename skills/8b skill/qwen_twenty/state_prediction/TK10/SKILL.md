<trajectory_skill id="H01">


### Skill: Valve Adjustment Rules Based on Comparison

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **EQUAL:** Decrease **D** by 1.  
     *Example:* [6, 3, 6, 6] → [6, 3, 6, 5] (step 1).  
   - **HIGH (C > D):** Decrease **C** by 1.  
     *Example:* [6, 3, 6, 5] → [6, 3, 5, 5] (step 2).  

2. **Valve V2 (B & C):**
   - **LOW (B < C):** Increase **D** by 1.  
     *Example:* [6, 4, 5, 5] → [6, 4, 5, 6] (step 3).  

3. **Valve V1 (A & B):**
   - **HIGH (A > B):** Increase **A** by 1.  
     *Example:* [6, 4, 5, 6] → [7, 4, 5, 6] (step 4).  

**Unresolved Cases:**  
- **Valve V2 (B & C) when comparison is EQUAL or HIGH:** No observed data to infer rules.  
- **Valve V3 (C & D) when comparison is LOW (C < D):** No observed data.  
- **Valve V1 (A & B) when comparison is EQUAL or LOW:** No observed data.  

**Applicability:**  
Rules are derived from the trajectory's steps. Other cases remain untested and require further observation.  

**Note:** The observed rules align with the trajectory's outcomes, but assumptions about untested scenarios (e.g., V2's HIGH or EQUAL cases) are speculative.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

**Skill: Valve Effects Based on Tank Comparisons**

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **EQUAL (A == B):** B increases by 1.  
     *Example:* Initial [7,7,5,5] → [7,8,5,5].  
   - **LOW (A < B):** B decreases by 1, D increases by 1.  
     *Example:* Initial [7,8,5,5] → [7,7,5,6].  
   - **HIGH (A > B):** A decreases by 1.  
     *Unverified: No observed case where A > B.*  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B decreases by 1, D decreases by 1.  
     *Example:* Initial [8,9,5,4] → [9,8,5,3].  
   - **LOW (B < C) or EQUAL (B == C):** Untested.  

3. **Valve V3 (C and D):**
   - **LOW (C < D):** D decreases by 1.  
     *Example:* Initial [7,8,5,6] → [7,8,5,5].  
   - **EQUAL (C == D):** D decreases by 1.  
     *Example:* Initial [7,8,5,5] → [8,9,5,4].  
   - **HIGH (C > D):** Untested.  

**Applicability:**  
Rules apply to observed cases in the trajectory. Unresolved scenarios (e.g., V2 with B < C, V3 with C > D) require further testing.  

**Unresolved Cases:**  
- **V1 HIGH (A > B):** No data to confirm effect.  
- **V2 LOW/EQUAL (B < C or B == C):** No data to confirm effect.  
- **V3 HIGH (C > D):** No data to confirm effect.  

**Observation:**  
The trajectory demonstrates that valve actions depend on the comparison between connected tanks, with specific changes to the tanks involved and sometimes others (e.g., D changes during V1 or V2 operations). However, not all comparison scenarios are tested.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Effects Based on Tank Comparisons

#### **Rules Extracted from Trajectory H03**
1. **Valve V1 (A ↔ B):**
   - **LOW (A < B):** Decrease **B** by 1.  
     *(Observed in steps 1, 3, 6.)*
   - **EQUAL (A = B):** Increase **B** by 1.  
     *(Observed in steps 5, 7.)*
   - **HIGH (A > B):** Untested (no data).  
     *(Possibly decrease **A** by 1, but not confirmed.)*

2. **Valve V3 (C ↔ D):**
   - **LOW (C < D):** Decrease **D** by 1.  
     *(Observed in step 2.)*
   - **EQUAL (C = D):** Untested.  
   - **HIGH (C > D):** Untested.  

3. **Valve V2 (B ↔ C):**
   - **LOW (B < C):** Increase **D** by 1.  
     *(Observed in step 4.)*
   - **EQUAL (B = C):** Untested.  
   - **HIGH (B > C):** Untested.  

---

#### **Key Observations**
- **V1's behavior** is fully supported by the trajectory: it adjusts **B** based on the comparison with **A**.  
- **V3's behavior** is partially supported: it decreases **D** when **C < D**.  
- **V2's behavior** is ambiguous: the only observed case (B < C) affects **D**, not **B** or **C**. This could indicate an untested rule or a data inconsistency.  

#### **Unresolved Cases**
- **V2's HIGH and EQUAL comparisons** are untested.  
- **V1's HIGH comparison** (A > B) is untested.  
- **V3's EQUAL and HIGH comparisons** are untested.  

#### **Applicability**
- Use the observed rules for **V1** and **V3** when their respective comparisons are **LOW**.  
- For **V2**, apply the **LOW** rule (increase **D**) if **B < C**. Other cases require further experimentation.  

#### **Evidence Cited**
- **Trajectory H03** steps 1, 2, 3, 4, 5, 6, 7 provide direct evidence for V1, V3, and V2's LOW cases.  
- No other comparisons are tested, so rules for other cases remain unconfirmed.  

This skill is provisional and applies only to the observed patterns in the given trajectory. Untested scenarios may yield different outcomes.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Effect Inference from Trajectory H04

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A increases by 1.  
     *Example:* Step 5 (A=6, B=4 → A=7).
   - **LOW (A < B):** B decreases by 1.  
     *Example:* Step 2 (A=4, B=6 → B=5).
   - **EQUAL (A = B):** Unresolved (no observed case in trajectory).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B decreases by 1.  
     *Example:* Step 3 (B=5, C=3 → B=4).
   - **LOW (B < C):** Unresolved (no observed case in trajectory).
   - **EQUAL (B = C):** Unresolved (no observed case in trajectory).

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** D decreases by 1.  
     *Example:* Step 1 (C=3, D=3 → D=2).
   - **HIGH (C > D):** Unresolved (no observed case in trajectory).
   - **LOW (C < D):** Unresolved (no observed case in trajectory).

**Unresolved Cases:**
- **EQUAL comparisons** for all valves (V1, V2, V3) lack observed data.
- **HIGH/LOW comparisons** for V2 and V3 require further examples to confirm rules.

**Applicability:**
- Rules apply to the observed cases in trajectory H04. Unresolved cases remain hypotheses until additional data is available.  
- The trajectory confirms that opening valves in sequence (V3 → V1 → V2 → V1 → V1 → V1 → V2 → V2) achieves the goal, validating the inferred rules for V1 and V2.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A & B):**  
   - **EQUAL** (A == B): B increases by **+1**.  
     *Example:* Trajectory H05, step 3: [9,9,6,8] → [9,10,6,8] (B increased by 1).  
   - *Unresolved:* No evidence for HIGH (A > B) or LOW (A < B) cases.  

2. **V2 (B & C):**  
   - **HIGH** (B > C): A increases by **+1**, B decreases by **-1**, D decreases by **-1**.  
     *Examples:* Trajectory H05, steps 2 and 4:  
     - Step 2: [8,10,6,9] → [9,9,6,8] (A+1, B-1, D-1).  
     - Step 4: [9,10,6,8] → [10,9,6,7] (A+1, B-1, D-1).  
   - *Unresolved:* No evidence for EQUAL (B == C) or LOW (B < C) cases.  

3. **V3 (C & D):**  
   - **LOW** (C < D): D decreases by **-1**.  
     *Example:* Trajectory H05, step 1: [8,10,6,10] → [8,10,6,9] (D-1).  
   - *Unresolved:* No evidence for HIGH (C > D) or EQUAL (C == D) cases.  

**Applicability:**  
- Rules apply only when the specified valve is opened and the comparison matches the condition (HIGH, EQUAL, LOW).  
- Changes are applied **simultaneously** to all tanks. If a tank's level drops below 0, it is set to 0.  

**Unresolved Cases:**  
- **V2 EQUAL/LOW** and **V3 HIGH/EQUAL** comparisons lack observed examples.  
- **V1 HIGH/LOW** comparisons are untested.  

**Caveats:**  
- A single trajectory cannot establish universal rules (e.g., "V2 always decreases D").  
- Unobserved scenarios may behave differently, requiring further testing.  

**Trajectory Reference:**  
- **H05** demonstrates successful application of the above rules within the budget (4 steps).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A and B):**  
  - **LOW (A < B):** B decreases by 1.  
  - **HIGH (A > B):** A decreases by 1.  
  - **EQUAL:** No change.  
- **V2 (B and C):**  
  - **HIGH (B > C):** B decreases by 1.  
  - **LOW (B < C):** C decreases by 1.  
  - **EQUAL:** No change.  
- **V3 (C and D):**  
  - **LOW (C < D):** D decreases by 1.  
  - **HIGH (C > D):** C decreases by 1.  
  - **EQUAL:** No change.  

**Observations:**  
- The trajectory confirms consistent behavior for **V2** and **V3**. For example, **V3** reduces D when C < D (step 2) and reduces C when C > D (step 4).  
- **V1** behaves as expected in steps 1 and 5 (B decreases when A < B).  
- **Inconsistency in step 1:** The after-state includes an unexplained increase in D (from 6 to 7) when only V1 is opened. This suggests a potential data error or untested rule (e.g., D might be indirectly affected by V1 under specific conditions).  

**Unresolved Case:**  
- The D increase in step 1 (after V1 opens) is unexplained by the derived rules. This could indicate a missing rule or a typo in the recorded data.  

**Applicability:**  
- The rules apply to all steps except step 1, where the D change remains unexplained. Future tasks should verify consistency of observed changes with these rules.  

**Citation:**  
- Trajectory **H06** demonstrates the rules for V2 and V3, and partial validation for V1. Step 1's anomaly requires further investigation.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects Based on Comparison

**Rules:**
1. **Valve V1 (A and B):**  
   - If **A < B (LOW)**: B decreases by 1.  
   - If **A == B (EQUAL)**: No change.  
   - If **A > B (HIGH)**: B increases by 1.  

2. **Valve V2 (B and C):**  
   - If **B < C (LOW)**: D increases by 1.  
   - If **B == C (EQUAL)**: No change.  
   - If **B > C (HIGH)**: B decreases by 1.  

3. **Valve V3 (C and D):**  
   - If **C < D (LOW)**: D increases by 1.  
   - If **C == D (EQUAL)**: No change.  
   - If **C > D (HIGH)**: C decreases by 1.  

**Applicability:**  
- **V1** and **V2** effects are derived from trajectory H07.  
- **V2**'s impact on **D** (despite being assigned to B and C) is inferred from observed changes in D during V2 openings.  
- **V3** is not tested in this trajectory but follows logical symmetry.  

**Unresolved Cases:**  
- **V2**'s effect on **D** contradicts its assigned tanks (B and C). This suggests a potential error in valve assignments or after-state records.  
- **V3** behavior remains untested and requires further evidence.  

**Example:**  
In trajectory H07, opening **V2** when **B < C** (e.g., step 1: B=7, C=8) caused **D** to increase by 1, despite V2 being connected to B and C. This inconsistency highlights the need for verification.  

**Citation:** Trajectory H07 demonstrates V1's effect on B and V2's indirect influence on D.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**

1. **Valve V1 (A and B):**  
   - **When A > B (HIGH):**  
     - **A increases by 1.**  
     - **C decreases by 1.**  
     - **D increases by 1.**  
   - *Example:* Trajectory ID H08, Step 2 (A=5 > B=3 → A+1, C-1, D+1).

2. **Valve V2 (B and C):**  
   - **When B = C (EQUAL):**  
     - **B decreases by 1.**  
     - **D increases by 1.**  
   - **When B < C (LOW):**  
     - **D increases by 1.**  
   - *Examples:* Trajectory ID H08, Steps 1, 3, 6 (B=C → B-1, D+1); Step 7 (B < C → D+1).

3. **Valve V3 (C and D):**  
   - **When C < D (LOW):**  
     - **D decreases by 1.**  
   - *Example:* Trajectory ID H08, Step 4 (C=3 < D=9 → D-1).

**Unresolved Cases:**  
- **V1:**  
  - **When A = B (EQUAL)** or **A < B (LOW):** No observed outcomes.  
- **V2:**  
  - **When B > C (HIGH):** No observed outcomes.  
- **V3:**  
  - **When C = D (EQUAL)** or **C > D (HIGH):** No observed outcomes.  

**Key Observations:**  
- Valve effects may involve changes to **all four tanks**, not just the connected ones.  
- The same tank (e.g., D) can be affected by multiple valves (e.g., V1, V2, V3) depending on the comparison.  
- **Budget constraints** (e.g., 7 steps in H08) may influence the sequence of valve openings, but the skill focuses on the **per-valve rules**.  

**Note:** These rules are derived from observed trajectories and do not account for untested scenarios (e.g., B > C for V2 or C > D for V3). Future tasks must validate these rules with additional data.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Behavior Based on Comparison

**Rules for Each Valve:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - A increases by 1.  
     - C decreases by 1.  
     - D increases by 1.  
   - **LOW (A < B):**  
     - Unobserved; possible changes unknown.  
   - **EQUAL (A = B):**  
     - Unobserved; possible changes unknown.  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     - B decreases by 1.  
     - D decreases by 1.  
   - **LOW (B < C):**  
     - D increases by 1.  
   - **EQUAL (B = C):**  
     - B decreases by 1.  
     - D increases by 1.  

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     - D decreases by 1.  
   - **HIGH (C > D):**  
     - C decreases by 1.  
   - **EQUAL (C = D):**  
     - No change.  

**Unresolved Cases:**  
- For **V1** in **LOW** or **EQUAL** comparisons, no data exists to confirm behavior.  
- For **V2** in **LOW** comparisons, the effect on **B** is unclear (step 5 shows B unchanged, while step 4 shows B decreasing).  
- **C** tank changes are not consistently observed for V2 or V1, suggesting potential untested interactions.  

**Evidence from Trajectory H09:**  
- All observed changes align with the above rules, confirming their validity for the tested cases.  
- The final goal state [9,2,0,8] is achieved through sequential valve openings, validating the rules' applicability.  

**Note:** This skill is limited to the observed patterns in the provided trajectory. Untested scenarios may require further experimentation.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Effect Rule Based on Tank Comparison

**Supported Rule**:  
When a valve is opened, compare the left and right tanks it connects. If the **left tank's level is greater than the right**, subtract **1 from the left tank**. If the **left is less than or equal to the right**, subtract **1 from the right tank**. All changes occur simultaneously, and levels below zero are clamped to zero.

**Applicability**:  
This rule applies to all valves (V1, V2, V3) in this instance. It is validated by **trajectory H10**, where each step's outcome matches the expected changes based on this logic.

**Evidence**:  
- **Trajectory H10** demonstrates that opening V3 when C and D are equal (4 and 4) results in D decreasing by 1 (right tank), aligning with the rule.  
- Opening V2 when B (9) > C (4) reduces B by 1 (left tank), and opening V3 when C (4) > D (2) reduces C by 1 (left tank).  
- Opening V1 when A (5) < B (9) reduces B by 1 (right tank).  

**Unresolved Cases**:  
- If a subtraction results in a negative level (e.g., a tank at 0 with a valve opening), the rule assumes clamping to 0, but no explicit example is provided.  
- The rule does not account for scenarios where multiple valves might interact in complex ways, though this instance only uses single-valve actions.  

**Alternative Explanations**:  
- The rule assumes a fixed subtraction of 1, but other changes (e.g., +1 or 0) could theoretically exist for different comparisons. However, the given trajectory rules out such variations.  

This skill is specific to the observed pattern in H10 and should be applied cautiously to new instances without further validation.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Effect Rules Based on Comparison

**Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1.
  - **LOW (A < B):** B decreases by 1.
  - **EQUAL (A = B):** No change.
- **Valve V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1.
  - **LOW (B < C):** C decreases by 1.
  - **EQUAL (B = C):** No change.
- **Valve V3 (C and D):**
  - **HIGH (C > D):** C decreases by 1.
  - **LOW (C < D):** D decreases by 1.
  - **EQUAL (C = D):** No change.

**Applicability:**
- The rules are derived from observed steps in trajectory **H11**, where valve openings consistently adjusted the connected tanks based on their comparison. For example:
  - **V1 (Step 1):** A=3, B=8 → LOW (A < B) → B decreases by 1 (B=7).
  - **V3 (Step 2):** C=3, D=4 → LOW (C < D) → D decreases by 1 (D=3).
  - **V2 (Step 3):** B=7, C=3 → HIGH (B > C) → B decreases by 1 (B=6).
  - **V3 (Step 4):** C=3, D=2 → HIGH (C > D) → C decreases by 1 (C=2).

**Unresolved Cases:**
- **Anomaly in Step 1:** D increased from 3 to 4 after opening V1, which is unrelated to the connected tanks A and B. This suggests an untested possibility that other tanks may be indirectly affected, but the evidence does not clarify this. The rule assumes only the connected tanks are modified.

**Conclusion:**
The rules are validated for V1, V2, and V3 based on their respective steps, but the unexpected change in D during Step 1 introduces an unresolved case. The skill supports the derived rules for valve effects but acknowledges potential unexplained interactions.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
## Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
1. **Valve V2 (B-C):**
   - **Equal (B=C):** B decreases by 1, D increases by 1.
   - **Low (B < C):** B increases by 1, C decreases by 1.
   - **High (B > C):** B decreases by 1, C increases by 1.

2. **Valve V3 (C-D):**
   - **Equal (C=D):** C remains the same, D decreases by 1.
   - **Low (C < D):** C increases by 1, D decreases by 1.
   - **High (C > D):** C decreases by 1, D increases by 1.

3. **Valve V1 (A-B):**
   - **Equal (A=B):** B increases by 1, D increases by 1.
   - **Low (A < B):** A increases by 1, B decreases by 1.
   - **High (A > B):** A decreases by 1, B increases by 1.

**Applicability:**
- These rules are derived from the observed trajectory (H12) where each valve's action aligns with the comparison outcome and results in specific tank level changes. For example, opening V2 when B=C (step 1) caused B to decrease and D to increase, while opening V3 when C=D (step 3) caused D to decrease.

**Unresolved Cases:**
- The effect of valve actions on non-connected tanks (e.g., V2 affecting D) is not fully explained by the standard valve assignments, suggesting potential anomalies or untested scenarios. Further data is needed to confirm these rules across all comparison cases.

**Citations:**
- Trajectory ID: H12
- Observations: Steps 1-5 demonstrate consistent patterns in valve actions based on comparison outcomes.
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Effect Rules Based on Comparison

**Rules for Each Valve:**
- **V1 (A and B):**
  - **HIGH (A > B):** A increases by 1, B remains unchanged.  
    *Example:* Initial [12, 8] → [13, 8] (Step 1).
  - **LOW (A < B):** Untested; possible rule: B increases by 1, A remains unchanged.  
    *Note:* No observed data for this case.
  - **EQUAL (A = B):** Untested; possible rule: No change.  
    *Note:* No observed data for this case.

- **V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C remains unchanged.  
    *Examples:* [13, 8, 1] → [14, 7, 1] (Step 2); [14, 7, 1] → [15, 6, 1] (Step 4).
  - **LOW (B < C):** Untested; possible rule: C decreases by 1, B remains unchanged.  
    *Note:* No observed data for this case.
  - **EQUAL (B = C):** Untested; possible rule: No change.  
    *Note:* No observed data for this case.

- **V3 (C and D):**
  - **LOW (C < D):** D decreases by 1, C remains unchanged.  
    *Examples:* [1, 3] → [1, 2] (Step 3); [1, 3] → [1, 2] (Step 6).  
  - **HIGH (C > D):** Untested; possible rule: C decreases by 1, D remains unchanged.  
    *Note:* No observed data for this case.
  - **EQUAL (C = D):** Untested; possible rule: No change.  
    *Note:* No observed data for this case.

**Observations:**
- The trajectory confirms that **V1 increases A when A > B**, **V2 decreases B when B > C**, and **V3 decreases D when C < D**.  
- **Equal comparisons** and **opposite comparisons** (e.g., V1 when A < B, V2 when B < C, V3 when C > D) are **untested** and not ruled out by the data.  
- The skill applies only to the observed cases and does not generalize to untested scenarios.  

**Unresolved Cases:**  
- Rules for **EQUAL** comparisons and **LOW**/**HIGH** in reverse (e.g., V1 when A < B) remain speculative.  
- The trajectory’s reward of 0 (failure) does not affect the validity of the observed rules but indicates the goal was not achieved.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Effects Based on Comparison

**Supported Rules:**
1. **Valve V3 (C and D):**
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.
   - **EQUAL (C = D):** D decreases by 1.
   - **LOW (C < D):** Untested; no observed case in the trajectory.

2. **Valve V1 (A and B):**
   - **LOW (A < B):** B decreases by 1, A remains unchanged.
   - **HIGH (A > B) and EQUAL (A = B):** Untested; no observed cases in the trajectory.

3. **Valve V2 (B and C):**
   - **HIGH (B > C):** Unresolved; step 4 shows no clear effect on B or C, suggesting either an error in the data or an untested rule.
   - **LOW (B < C) and EQUAL (B = C):** Untested.

**Observations:**
- The trajectory confirms V3's behavior for HIGH and EQUAL comparisons. For example, in steps 2, 3, and 5, V3's opening reduces C by 1 when C > D, and reduces D by 1 when C = D.
- V1's effect for LOW (A < B) is confirmed in step 1 (B decreases by 1).
- V2's behavior remains untested due to ambiguous step 4, where no clear change in B or C occurs despite a HIGH comparison.

**Unresolved Cases:**
- **V2's effect for HIGH (B > C):** The step 4 trajectory shows no change in B or C, contradicting the expected rule. This could indicate an error in the data or an untested rule where the valve has no effect in this scenario.
- **V3's effect for LOW (C < D):** No observed case in the trajectory to establish a rule.

**Applicability:**
- The derived rules for V1 and V3 apply to their respective comparison cases. For V2, further data is required to confirm its behavior.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Effect Rules Based on Tank Comparisons

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - A increases by 1.  
     - B remains unchanged.  
     - C decreases by 1.  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 1 (A=4, B=2 → A=5, B=2, C=3, D=4).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     - A increases by 1.  
     - B decreases by 1.  
     - C remains unchanged.  
     - D decreases by 1.  
     *Example:* Trajectory H15, Step 4 (B=2, C=1 → A=8, B=1, C=1, D=5).  
   - **EQUAL (B = C):**  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 7 (B=0, C=0 → D=5 → 6).

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     - D decreases by 1.  
     *Example:* Trajectory H15, Step 8 (C=0, D=6 → D=5).  
   - **EQUAL (C = D):**  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 7 (C=0, D=5 → D=6).

**Unresolved Cases:**
- **V1 (A and B):**
  - **EQUAL (A = B):** No observed examples.  
  - **LOW (A < B):** No observed examples.  
- **V2 (B and C):**
  - **LOW (B < C):** No observed examples.  
- **V3 (C and D):**
  - **HIGH (C > D):** No observed examples.  

**Applicability:**  
The rules apply when the specified valve is opened, and the comparison between its assigned tanks matches the condition (HIGH, EQUAL, LOW). Unresolved cases cannot be inferred from the given trajectory and may require additional evidence.  

**Citations:**  
- Trajectory H15 steps 1–8 provide evidence for the supported rules.  
- No evidence exists for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H16">


```markdown
## Skill: Valve Effect Inference for Comparison Cases

### Supported Rules
- **Valve V2 (B and C):**
  - **HIGH (B > C):** A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1.
  - **EQUAL (B == C):** Untested; no examples in trajectory.
  - **LOW (B < C):** Untested; no examples in trajectory.

- **Valve V3 (C and D):**
  - **HIGH (C > D):** B increases by 1, C decreases by 1, D remains unchanged, A remains unchanged.
  - **EQUAL (C == D):** Untested; no examples in trajectory.
  - **LOW (C < D):** Untested; no examples in trajectory.

### Applicability
- The rules for **V2 HIGH** and **V3 HIGH** are validated by the trajectory (e.g., steps 1–3 and step 4). 
- Other cases (EQUAL, LOW) are **untested** and cannot be ruled out based on the provided data.

### Unresolved Cases
- **V2 EQUAL/LOW** and **V3 EQUAL/LOW** remain unresolved. The trajectory does not provide examples for these scenarios, so alternative explanations are possible but not confirmed.

### Evidence
- Trajectory ID: H16, steps 1–4 confirm the **V2 HIGH** and **V3 HIGH** rules.
- No evidence contradicts these rules, but other cases are not tested.
```
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Effect Rules Based on Tank Comparisons

**Rules:**
- **V1 (A and B):**  
  - If **A < B (LOW)**: B decreases by 1.  
  - If **A > B (HIGH)**: A decreases by 1.  
  - If **A == B (EQUAL)**: No change.  

- **V2 (B and C):**  
  - If **B < C (LOW)**: C decreases by 1.  
  - If **B > C (HIGH)**: B decreases by 1.  
  - If **B == C (EQUAL)**: No change.  

- **V3 (C and D):**  
  - If **C < D (LOW)**: D decreases by 1.  
  - If **C > D (HIGH)**: C decreases by 1.  
  - If **C == D (EQUAL)**: No change.  

**Applicability:**  
These rules fit the observed trajectory (H17). For example:  
- **V3** in the first step (C=7 < D=10 → D↓1) and second step (C=7 < D=9 → D↓1).  
- **V1** in the third step (A=8 < B=10 → B↓1).  
- **V2** in the fourth step (B=9 > C=7 → B↓1).  

**Unresolved Cases:**  
- The fifth step (V2 opened with B=8 > C=7 → B↓1) shows unexpected changes in A and D. This may indicate an error in the trajectory or an untested rule (e.g., A increases by 1 when B > C). However, the evidence rules out any changes to A or D based on the valve's assigned tanks.  

**Evidence:**  
- Trajectory H17 confirms the rules for V1, V2, and V3 in the first four steps.  
- The fifth step's outcome (A↑1, D↓1) remains unexplained, suggesting alternative explanations (e.g., external factors or incorrect data).  

**Conclusion:**  
The rules are consistent with the observed data, but the fifth step introduces ambiguity. Future tests should verify whether additional tank interactions exist or if the trajectory contains errors.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules Based on Tank Comparisons

**Applicability:**  
This skill applies to the specific instance where valves V1, V2, and V3 are connected to tanks as follows:  
- **V1** connects **A** and **B**.  
- **V2** connects **B** and **C**.  
- **V3** connects **C** and **D**.  

**Rules Derived from Trajectory H18:**  
1. **V1 (A vs B):**  
   - **LOW (A < B):** B decreases by 1, **D increases by 1**.  
   - **HIGH (A > B):** B increases by 1, **D decreases by 1**.  
   - **EQUAL (A = B):** Unobserved in trajectory.  

2. **V2 (B vs C):**  
   - **LOW (B < C):** B increases by 1, C decreases by 1.  
   - **HIGH (B > C):** B decreases by 1, C increases by 1.  
   - **EQUAL (B = C):** B decreases by 1, C remains unchanged.  

3. **V3 (C vs D):**  
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
   - **LOW (C < D):** C increases by 1, D decreases by 1.  
   - **EQUAL (C = D):** C decreases by 1, D decreases by 1.  

**Observations from Trajectory H18:**  
- **V1** and **V3** actions consistently alter **D** even when not directly connected, suggesting indirect effects (e.g., D changes when V1 or V2 are opened). This may indicate a system-wide adjustment rule not explicitly stated.  
- **V2** actions (EQUAL case) only affect **B**, aligning with its direct connection to **B** and **C**.  
- **Unresolved Cases:**  
  - **V1** EQUAL case: No data to confirm behavior.  
  - **V3** LOW case: No data to confirm behavior.  

**Untested Possibilities:**  
- Indirect effects on non-connected tanks (e.g., D changes when V1 or V2 are opened).  
- Additional rules for EQUAL comparisons on V1 or V3.  

**Evidence Rules Out:**  
- **V2** EQUAL case does not involve **D**.  
- **V1** and **V3** actions may have unobserved rules for EQUAL comparisons.  

**Note:** This skill is based on the observed trajectory and may not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Impact Rules Based on Tank Comparison

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** Increase tank A by 1, tank B remains unchanged.
   - **LOW (A < B):** Increase tank B by 1, tank A remains unchanged.
   - **EQUAL (A = B):** No change to either tank.

2. **Valve V3 (C and D):**
   - **HIGH (C > D):** Decrease tank C by 1, tank D remains unchanged.
   - **LOW (C < D):** Increase tank D by 1, tank C remains unchanged.
   - **EQUAL (C = D):** No change to either tank.

3. **Valve V2 (B and C):**
   - **HIGH (B > C):** Increase tank B by 1, tank C remains unchanged.
   - **LOW (B < C):** Increase tank C by 1, tank B remains unchanged.
   - **EQUAL (B = C):** No change to either tank.

#### **Applicability**
- **V1:** Observed in steps 2, 4, 5, 6, and 7. When A > B, A increases by 1 (e.g., [6,3] → [7,3]).
- **V3:** Observed in step 1. When C > D, C decreases by 1 (e.g., [8,5] → [7,5]).
- **V2:** Observed in step 3. When B < C, C increases by 1 (e.g., [3,6] → [3,6] → [3,7] **(implied)**).

#### **Unresolved Cases**
- **V2 Behavior:** In step 3, the after state shows D increased by 1, which contradicts the expected effect of V2 (B and C). This suggests an inconsistency in the provided trajectory or an untested rule for V2.
- **V1 in Step 7:** The after state shows B decreased by 1, which does not align with the rule (A > B → A increases). This may indicate an untested case or a typo in the data.

#### **Evidence from Trajectory**
- **Trajectory H19 (ID: H19):** The recorded steps validate the rules for V1 and V3. However, the anomaly in step 3 (V2 affecting D) and step 7 (V1 affecting B) highlight unresolved possibilities. These cases cannot establish definitive rules but suggest the need for further testing.

#### **Conclusion**
The skill supports the rules for V1 and V3 based on the observed patterns. For V2, the evidence is inconclusive, and additional data is required to confirm its behavior. Always verify the comparison state before applying valve effects, and be cautious of anomalies that may indicate untested scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
# Skill: Valve Impact Rules from Trajectory H20

## Supported Rules
- **V2 (B & C comparison):**
  - **EQUAL (B = C):** B decreases by 1, D increases by 1.  
    *(Observed in step 1: [10,2,2,2] → [10,1,2,3])*  
  - **HIGH (B > C):** B decreases by 1, D decreases by 1.  
    *(Observed in step 7: [13,1,0,4] → [14,0,0,3])*  
  - **LOW (B < C):** **Untested** (no observed cases).

- **V1 (A & B comparison):**
  - **HIGH (A > B):** A increases by 1, C decreases by 1, D increases by 1.  
    *(Observed in steps 2, 3, 5: e.g., [10,1,2,3] → [11,1,1,4])*  
  - **EQUAL/LOW (A = B or A < B):** **Untested** (no observed cases).

- **V3 (C & D comparison):**
  - **LOW (C < D):** D decreases by 1.  
    *(Observed in steps 4, 6, 8: e.g., [12,1,0,5] → [12,1,0,4])*  
  - **EQUAL/HIGH (C = D or C > D):** **Untested** (no observed cases).

## Applicability
- Rules apply only to the observed comparison cases in **trajectory H20**.  
- **Unresolved cases** (e.g., V2 when B < C, V1 when A ≤ B, V3 when C ≥ D) remain untested and could vary.  
- Changes are applied **simultaneously** to all four tanks, with levels clamped to zero if negative.

## Evidence
- **Trajectory H20** provides consistent patterns for HIGH/EQUAL cases but lacks data for LOW cases for all valves.  
- The terminal reward of 0 indicates the goal [13,0,0,2] was not achieved, but this does not invalidate the derived rules.  
- Individual steps may contain correct changes (e.g., V1's HIGH case) even if the overall sequence fails.
```
</trajectory_skill>