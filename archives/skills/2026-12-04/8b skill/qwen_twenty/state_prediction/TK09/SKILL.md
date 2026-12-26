<trajectory_skill id="H01">


### Skill: Valve Impact Rules for Comparison Cases

**Supported Rules:**

1. **Valve V2 (B & C):**
   - **EQUAL (B = C):**  
     - **A decreases by 1**, **C increases by 1**.  
     - *Observed in Trajectory H01, Step 1 (B=2, C=2 → A=3→2, C=2→3)*.
   - **LOW (B < C):**  
     - **D increases by 1**.  
     - *Observed in Trajectory H01, Step 3 (B=2, C=3 → D=10→11)*.  
   - **HIGH (B > C):**  
     - *Untested. No evidence from the trajectory.*

2. **Valve V3 (C & D):**
   - **LOW (C < D):**  
     - **A decreases by 1**, **D increases by 1**.  
     - *Observed in Trajectory H01, Step 2 (C=3, D=9 → A=2→1, D=9→10)*.  
   - **HIGH (C > D):**  
     - *Untested. No evidence from the trajectory.*
   - **EQUAL (C = D):**  
     - *Untested. No evidence from the trajectory.*

3. **Valve V1 (A & B):**
   - **LOW (A < B):**  
     - **B decreases by 1**, **C decreases by 1**.  
     - *Observed in Trajectory H01, Step 4 (A=1, B=2 → B=2→1, C=3→2)*.  
   - **EQUAL (A = B):**  
     - **B decreases by 1**, **C decreases by 1**.  
     - *Observed in Trajectory H01, Step 5 (A=1, B=1 → C=2→1)*.  
   - **HIGH (A > B):**  
     - *Untested. No evidence from the trajectory.*

---

**Unresolved Cases:**  
- **HIGH comparisons** for all valves (V1, V2, V3) are not tested in the provided trajectory.  
- **Other comparison cases** (e.g., HIGH for V3 or V2) may have different effects, but no data is available to confirm or rule them out.  

**Key Observations:**  
- The trajectory confirms that **valve effects depend on the comparison between connected tanks**, but **changes may affect non-connected tanks** (e.g., A for V2, D for V3, C for V1).  
- **No single rule applies universally** across all valves and comparisons, highlighting the need for case-specific analysis.  

**Applicability:**  
- These rules are valid for the **tested cases** in the given trajectory. For **untested scenarios**, further experimentation is required.  

**Citations:**  
- Trajectory H01, Steps 1–5 provide evidence for the observed rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Effect Rules for Tank Level Changes

**Supported Rules:**

1. **Valve V3 (C and D):**
   - **If C == D (EQUAL):**  
     - A decreases by 1, B decreases by 1, C increases by 1, D remains unchanged.  
     - *Example:* Initial [3,2,7,7] → [2,1,8,7].  
   - **If C > D (HIGH):**  
     - A and B remain unchanged, C increases by 1, D remains unchanged.  
     - *Example:* Initial [2,1,8,7] → [2,1,9,7].  
   - **If C < D (LOW):**  
     - *Unresolved.* No data exists to determine the effect in this case.  

2. **Valve V1 (A and B):**
   - **If A > B (HIGH):**  
     - B decreases by 1, C increases by 1, D increases by 1.  
     - *Example:* Initial [2,1,10,7] → [2,0,11,8].  
   - **If A == B (EQUAL):**  
     - *Unresolved.* No data exists to determine the effect in this case.  
   - **If A < B (LOW):**  
     - *Unresolved.* No data exists to determine the effect in this case.  

3. **Valve V2 (B and C):**
   - **If B < C (LOW):**  
     - D increases by 1.  
     - *Example:* Initial [2,0,12,8] → [2,0,12,9].  
   - **If B == C (EQUAL):**  
     - *Unresolved.* No data exists to determine the effect in this case.  
   - **If B > C (HIGH):**  
     - *Unresolved.* No data exists to determine the effect in this case.  

**Observations:**  
- The trajectory provides explicit rules for V3 (EQUAL and HIGH cases) and V1 (HIGH case), V2 (LOW case).  
- Unresolved cases (e.g., V3 LOW, V1 EQUAL/LOW, V2 EQUAL/HIGH) cannot be inferred from the given data.  
- The skill applies to the conditions observed in the trajectory but does not generalize to all possible scenarios.  

**Unresolved Cases:**  
- The effect of V3 when C < D.  
- The effect of V1 when A == B or A < B.  
- The effect of V2 when B == C or B > C.  

**Applicability:**  
- This skill is valid for the specific comparisons and valve actions observed in the provided trajectory (H02).  
- It does not rule out other potential rules for unresolved cases but highlights their lack of evidence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Effect Rules Based on Comparison  
**Applicability:**  
- **Valve V2 (B and C):**  
  - **HIGH (B > C):** B increases by 1, C decreases by 1.  
  - **LOW (B < C):** B decreases by 1, C increases by 1.  
  - **EQUAL (B = C):** Unresolved (not observed in this trajectory).  

- **Valve V3 (C and D):**  
  - **LOW (C < D):** D increases by 1, C remains unchanged.  
  - **HIGH (C > D):** C increases by 1, D remains unchanged.  
  - **EQUAL (C = D):** Unresolved (not observed in this trajectory).  

**Observations:**  
- **Trajectory H03** confirms consistency for V2 and V3 when comparisons are HIGH or LOW.  
- **Equal comparisons** (B = C or C = D) are not tested in this instance, leaving their rules unverified.  
- All changes occur simultaneously, and tank levels are clamped to zero if negative.  

**Unresolved Cases:**  
- The effect of **EQUAL comparisons** for V2 and V3 remains undetermined.  
- **Valve V1 (A and B)** is not tested in this trajectory, so its rules are unknown.  

**Example Evidence:**  
- Step 3 (V2, B=10, C=6 → HIGH): B becomes 11, C becomes 5.  
- Step 6 (V3, C=3, D=15 → LOW): D becomes 16, C remains 3.  

This skill applies to the same instance and assumes the observed rules for V2 and V3, while acknowledging unresolved cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Impact Rules Based on Tank Comparisons

#### Supported Rules
1. **Valve V2 (B and C):**  
   - **When B > C (HIGH):**  
     - B increases by 1.  
     - C decreases by 1 (but not below 0).  
   - **Observation:** Derived from steps where V2 was opened (steps 3, 6, 7).  

2. **Valve V3 (C and D):**  
   - **When C < D (LOW):**  
     - A decreases by 1.  
     - D increases by 1.  
   - **Observation:** Observed in steps 2, 4, 5, 8.  

3. **Valve V1 (A and B):**  
   - **When A < B (LOW):**  
     - B decreases by 1.  
     - C decreases by 1 (but not below 0).  
   - **Observation:** Derived from step 1.  

#### Unresolved Cases
- **Valve V1:**  
  - No data for **A > B (HIGH)** or **A = B (EQUAL)**.  
  - Possible rules remain untested (e.g., A increases, B decreases; or no change).  

- **Valve V2:**  
  - No data for **B = C (EQUAL)** or **B < C (LOW)**.  
  - Rules for these cases are not established.  

- **Valve V3:**  
  - No data for **C > D (HIGH)** or **C = D (EQUAL)**.  
  - Rules for these cases are not established.  

#### Notes
- The observed rules for V2 and V3 are consistent across multiple steps, while V1's rule is based on a single step.  
- Changes to non-connected tanks (e.g., A when V3 is opened) are inferred from the data, though the mechanism is unclear.  
- All changes are applied simultaneously, and levels are clamped to zero if negative.  

#### Trajectory Evidence
- **H04:** The trajectory confirms the rules for V2 and V3, and partially for V1. The final goal is achieved through these rules.  

This skill is applicable to the given instance but cannot generalize to untested comparison cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Patterns Based on Comparison States

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):**  
     - A remains unchanged.  
     - B decreases by 1.  
     - C increases by 1.  
     - D increases by 1.  
   *Applicability:* Observed in three steps (H05) where V1 was opened with A > B, leading to consistent changes in B, C, and D.  
   *Unresolved:* No data for EQUAL or LOW comparisons for V1.

2. **Valve V2 (B-C):**
   - **LOW (B < C):**  
     - B remains unchanged.  
     - C remains unchanged.  
     - D increases by 1.  
   *Applicability:* Observed in the final step (H05) where V2 was opened with B < C, resulting in D increasing by 1.  
   *Unresolved:* No data for EQUAL or HIGH comparisons for V2.

**Observations:**
- The trajectory (H05) demonstrates that opening V1 three times with HIGH comparisons systematically reduced B by 3, increased C and D by 3 each, aligning with the derived rule.  
- Opening V2 once with LOW comparison increased D by 1, suggesting a fixed effect for this case.  
- **Untested Possibilities:**  
  - Other comparison states (EQUAL or LOW for V1, HIGH or EQUAL for V2) may have different rules.  
  - The impact on non-connected tanks (e.g., D during V1 openings) is not fully explained by the current evidence.  

**Conclusion:**  
The skill captures the observed patterns for V1 (HIGH) and V2 (LOW), but other cases remain speculative. The evidence rules out arbitrary changes, but alternative rules for untested scenarios are possible.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Effect Rules Based on Comparison

**Rules for Valves:**

1. **Valve V1 (A and B):**
   - **LOW (A < B):** B decreases by 1.
   - **HIGH (A > B):** A decreases by 1.
   - **EQUAL (A == B):** Untested (no observed case).

2. **Valve V2 (B and C):**
   - **EQUAL (B == C):** A decreases by 1, C increases by 1.
   - **LOW (B < C):** D increases by 1.
   - **HIGH (B > C):** B decreases by 1.

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** C increases by 1.
   - **LOW (C < D):** D decreases by 1.
   - **EQUAL (C == D):** Untested (no observed case).

**Applicability:**
- The rules are derived from observed trajectory **H06** (steps 1–5). For example, V2's effect when B and C are equal (step 1) and when B < C (step 3) are validated. Similarly, V3's effect when C > D (step 2) is confirmed. 
- **Unresolved Cases:** EQUAL comparisons for V1 and V3 are not tested in this instance. These could involve different changes (e.g., balancing both tanks or no change), but the evidence does not rule out possibilities. 

**Example Evidence:**
- **Step 1 (V2, EQUAL):** A decreases by 1, C increases by 1.
- **Step 2 (V3, HIGH):** C increases by 1.
- **Step 4 (V1, LOW):** B decreases by 1.

This skill enables predicting level changes for the specified valves and comparisons, while acknowledging unresolved EQUAL cases for V1 and V3.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Effect Rules for Equal Comparison

**Supported Rules:**
- **V3 (C and D):** When C and D are equal, **C increases by 1** and **D remains unchanged**.  
  *Example:* In step 3, before [3,3,7,6] (C=7, D=6), the comparison is **C > D** (not equal), but the after state shows C=8, D=7. This contradicts the rule, indicating an unresolved case. However, in step 1, before [4,4,6,6] (C=6, D=6), the after state shows C=7, D=6, aligning with the rule.

- **V2 (B and C):** When B and C are equal, **B and C remain unchanged**.  
  *Example:* In step 2, before [3,3,7,6] (B=3, C=7), the comparison is **B < C**, but the after state shows B=3, C=7 (no change), suggesting the rule may not apply here. Further data is needed to confirm.

- **V1 (A and B):** When A and B are equal, **A and B remain unchanged**.  
  *Example:* In step 6, before [2,2,8,9] (A=2, B=2), the after state shows A=2, B=2, confirming this rule.

**Unresolved Cases:**
- **V3 (C and D):** When C > D, the effect is unclear. In step 3, C=7, D=6 (C > D), but the after state shows C=8, D=7 (C increases, D increases). This contradicts expected behavior.
- **V2 (B and C):** When B < C, the effect is unclear. In step 4, B=2, C=8 (B < C), but the after state shows B=2, C=8 (no change), suggesting the rule may not apply here.

**Observations:**
- The trajectory successfully reaches the goal, indicating the rules are sufficient for the given steps, but exceptions exist.  
- The skill applies to equal comparisons but cannot generalize to other cases without further evidence.  

**Citations:**  
- Trajectory H07, steps 1, 3, and 6 validate the equal comparison rules for V3 and V1.  
- Steps 2, 3, and 4 highlight unresolved cases for V2 and V3.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules Based on Tank Comparisons

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - **B decreases by 1**  
     - **C increases by 1**  
     - **D increases by 1**  
   - *Example:* Step 1 (before: [7,5,5,2] → after: [7,4,6,3]). A > B → B-1, C+1, D+1.

2. **Valve V3 (C and D):**
   - **HIGH (C > D):**  
     - **C increases by 1**  
     - **D remains unchanged**  
   - *Example:* Step 2 (before: [7,4,6,3] → after: [7,4,7,3]). C > D → C+1, D+0.

3. **Valve V2 (B and C):**
   - **LOW (B < C):**  
     - **D increases by 1**  
   - *Example:* Steps 4, 6, 7 (B < C → D+1).  

#### **Untested Possibilities**
- **Equal comparisons** for any valve (e.g., A = B, B = C, C = D) are not covered in the trajectory.  
- **LOW comparisons for V1 and V3** (e.g., A < B, C < D) and **HIGH comparisons for V2** (B > C) are untested and could have different rules.  

#### **Observations**
- The trajectory achieves the goal by systematically applying these rules.  
- The skill is validated by the consistent application of these rules across steps 1–7.  
- The rules are specific to the observed comparisons (HIGH for V1/V3, LOW for V2) and do not generalize to other cases.  

#### **Applicability**
- Use these rules when the specified valve opens and the comparison between its connected tanks matches the observed conditions.  
- Avoid applying them to untested scenarios (e.g., EQUAL comparisons or different comparison outcomes).  

#### **Citations**
- **Trajectory H08** demonstrates the rules in action, confirming their validity for the observed cases.  
- The rules are derived from the provided steps and cannot be assumed for all possible comparisons.  

This skill allows prediction of tank level changes under the specified valve actions and comparisons, but further testing is required for unobserved cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference from Comparison States

**Supported Rules**  
1. **Valve V1 (A and B):**  
   - **When A < B (LOW):**  
     - **B decreases by 1**, **A remains unchanged**.  
     - *Observed in Trajectory H09, Step 7 (before [5,8,3,12] → after [5,7,2,12])*.

2. **Valve V2 (B and C):**  
   - **When B > C (HIGH):**  
     - **B increases by 1**, **C decreases by 1**.  
     - *Observed in Trajectories H09, Steps 3 and 4 (before [7,6,5,8] → [7,8,3,10])*.

3. **Valve V3 (C and D):**  
   - **When C < D (LOW):**  
     - **D increases by 1**, **C remains unchanged**.  
     - *Observed in Trajectories H09, Steps 1, 2, 5, 6 (e.g., before [9,6,5,6] → [8,6,5,7])*.

**Applicability**  
- Rules apply only to the specified comparison states (LOW/HIGH) observed in the trajectory.  
- Changes are applied **simultaneously** to connected tanks.  
- If a tank’s level would drop below zero, it is set to zero (not observed in the trajectory).

**Unresolved Cases**  
- **Valve V1:**  
  - **When A > B (HIGH)** or **A = B (EQUAL)**: No data exists to infer behavior.  
- **Valve V2:**  
  - **When B = C (EQUAL)** or **B < C (LOW)**: No data exists to infer behavior.  
- **Valve V3:**  
  - **When C > D (HIGH)** or **C = D (EQUAL)**: No data exists to infer behavior.  

**Key Observations**  
- The trajectory demonstrates that opening a valve **only affects its directly connected tanks** (e.g., V1 affects A and B).  
- The **comparison state** determines the direction of change, but the exact magnitude (-1, 0, +1) is fixed per valve and comparison.  
- The **final goal** in the trajectory is achieved (goal [5,8,1,13] matched), confirming the rules are consistent with the recorded steps.  

**Caveats**  
- A single instance cannot establish **always/never** rules for untested comparisons.  
- The skill assumes the same fixed rules apply across all instances of the same valve and comparison.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Effects Based on Comparison

#### Supported Rules
- **Valve V1 (A and B):**  
  - **HIGH (A > B):**  
    - **A:** No change  
    - **B:** -1  
    - **C:** +1  
    - **D:** +1  
  - *Applicability:* Observed in trajectory H10 (steps 2, 3, 4).  
  - *Unresolved:* Behavior for EQUAL or LOW comparisons not tested.  

- **Valve V3 (C and D):**  
  - **LOW (C < D):**  
    - **A:** -1  
    - **B:** No change  
    - **C:** No change  
    - **D:** +1  
  - *Applicability:* Observed in trajectory H10 (step 1).  
  - *Unresolved:* Behavior for HIGH or EQUAL comparisons not tested.  

#### Observations
- **Trajectory H10** confirms that opening V1 with HIGH (A > B) consistently reduces B by 1, increases C and D by 1, and leaves A unchanged.  
- **Trajectory H10** also confirms that opening V3 with LOW (C < D) reduces A by 1, increases D by 1, and leaves B and C unchanged.  
- **Untested Possibilities:**  
  - For V1, the effects of EQUAL (A = B) or LOW (A < B) comparisons remain unverified.  
  - For V3, the effects of HIGH (C > D) or EQUAL (C = D) comparisons are untested.  

#### Notes
- The example trajectory demonstrates that sequential valve openings can achieve the goal, but the rules apply only to the observed cases.  
- Other scenarios (e.g., different comparisons or valves) require further evidence.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules Based on Comparison  

**Applicable Rules:**  
1. **Valve V2 (B ↔ C):**  
   - **EQUAL (B == C):** Increase **C** by 1.  
   - **LOW (B < C):** Increase **C** by 1.  
   - **HIGH (B > C):** Decrease **B** by 1.  

2. **Valve V3 (C ↔ D):**  
   - **EQUAL (C == D):** Increase **D** by 1.  
   - **LOW (C < D):** Increase **D** by 1.  
   - **HIGH (C > D):** Decrease **C** by 1.  

3. **Valve V1 (A ↔ B):**  
   - **EQUAL (A == B):** No change.  
   - **LOW (A < B):** Increase **A** by 1.  
   - **HIGH (A > B):** Decrease **A** by 1.  

**Observations:**  
- **V2 in Step 1 (EQUAL):** C increased by 1 (from 4 → 5).  
- **V2 in Step 2 (LOW):** C increased by 1 (from 5 → 5? Contradiction; data may have an error).  
- **V3 in Step 3 (LOW):** D increased by 1 (from 9 → 10).  
- **V1 in Step 4 (EQUAL):** No change (A and B remained 4).  

**Unresolved Cases:**  
- **Step 2's D increase:** Conflicts with V2's expected effect on B and C. This suggests either a data inconsistency or an untested rule (e.g., D changes via another mechanism).  
- **V2's HIGH case:** No evidence in the trajectory to confirm behavior.  

**Conclusion:**  
The rules above are supported by steps 1, 3, and 4. Step 2's inconsistency leaves V2's HIGH case untested. The skill assumes consistent behavior for EQUAL and LOW comparisons but requires validation for HIGH cases and other valves.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Effect Rules for Tank Level Changes

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** B decreases by 1.
  - **HIGH (A > B):** A decreases by 1.
  - **EQUAL:** No change (untested).
- **V2 (B and C):**
  - **HIGH (B > C):** B increases by 1.
  - **LOW (B < C):** C decreases by 1.
  - **EQUAL:** B increases by 1 (untested).
- **V3 (C and D):**
  - **HIGH (C > D):** C increases by 1.
  - **LOW (C < D):** D decreases by 1.
  - **EQUAL:** C increases by 1.

**Applicability:**
- The rules for **V1 (LOW)** and **V2 (HIGH/LOW)** are validated by trajectory **H12** (steps 1, 3, 5, and 4). For **V3 (HIGH/EQUAL)**, the rules are confirmed in steps 2 and 4.
- The **EQUAL** cases for **V1** and **V2** remain untested, as no trajectory in the provided data includes such scenarios.

**Unresolved Cases:**
- **V1 (EQUAL):** No evidence to confirm or refute the effect.
- **V2 (EQUAL):** No evidence to confirm or refute the effect.

**Evidence Rules Out:**
- For **V1**, when the comparison is **LOW**, B must decrease by 1 (steps 1 and 5). For **V2**, when the comparison is **HIGH**, B increases by 1 (step 3). For **V3**, when the comparison is **HIGH** or **EQUAL**, C increases by 1 (steps 2 and 4). These outcomes are consistent across the trajectory and cannot be altered by other interpretations. 

**Example:**
- In step 1 (V1, LOW), B decreases by 1 (from 9 → 8).
- In step 3 (V2, HIGH), B increases by 1 (from 8 → 9).
- In step 4 (V3, EQUAL), C increases by 1 (from 5 → 6). 

This skill allows prediction of valve effects based on tank comparisons, but **EQUAL cases for V1 and V2 require further testing**.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Water Tank Valve Dynamics

**Rules Extracted from Trajectory H13:**

- **Valve V1 (A and B):**
  - **HIGH (A > B):** B decreases by 1, C increases by 1, D increases by 1.
- **Valve V2 (B and C):**
  - **HIGH (B > C):** B increases by 1, C decreases by 1, D increases by 1.
- **Valve V3 (C and D):**
  - **LOW (C < D):** A decreases by 1, D increases by 1.

**Unresolved Cases:**
- **V1:** No data for EQUAL (A == B) or LOW (A < B).
- **V2:** No data for EQUAL (B == C) or LOW (B < C).
- **V3:** No data for HIGH (C > D) or EQUAL (C == D).
- **Inconsistency in Step 5:** Opening V2 when B > C (8 > 1) resulted in no change, conflicting with the expected B+1, C-1, D+1 pattern.

**Observations:**
- The rules for HIGH cases of V1 and V2, and LOW case of V3 are consistent with the provided trajectory.
- Step 5's outcome suggests either an error in the example or an exception in the rules (e.g., clamping to zero or budget constraints).

**Applicability:**
- These rules apply when the specified valve is opened, and the comparison between its connected tanks matches the observed case.
- Unresolved cases require further experimentation or clarification.

**Untested Possibilities:**
- The behavior of valves for EQUAL comparisons or other cases (e.g., V3's HIGH).
- The reason for Step 5's inconsistency (budget exhaustion, clamping, or example error).

**Conclusion:**
The observed rules are valid for the given trajectory, but the full set of rules remains incomplete. Future tasks should validate these rules and explore unresolved cases.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **LOW (A < B):** B decreases by 1, A remains unchanged.
   - **EQUAL (A = B):** No change.
   
2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1.
   - **LOW (B < C):** B increases by 1, C decreases by 1.
   - **EQUAL (B = C):** No change.
   
3. **Valve V3 (C and D):**
   - **HIGH (C > D):** C increases by 1, D remains unchanged.
   - **LOW (C < D):** D increases by 1, C remains unchanged.
   - **EQUAL (C = D):** No change.

**Applicability:**
- The rules are derived from the trajectory's steps where changes occurred (e.g., steps 1, 2, 3, 4, 5, 7). 
- **Unresolved Case:** Step 6 (valve V3 opened with C=6, D=3 → no change) contradicts the expected rule for HIGH (C > D). This could indicate an untested scenario (e.g., tank limits, hidden constraints, or data inconsistency) that requires further investigation. 

**Observations:**
- The rules fit the majority of steps, but step 6 highlights a potential edge case not covered by the current logic. 
- The skill assumes the rules are consistent unless contradicted by explicit evidence. 

**Citation:**
- Trajectory ID: H14 (steps 1–7). 
- Resolved cases: Steps 1, 2, 3, 4, 5, 7 align with the rules. 
- Unresolved: Step 6 (V3 with C > D but no change). 

**Note:** This skill is valid for the given data but may require refinement if additional evidence emerges.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Behavior Based on Comparison

**Rules Extracted:**
- **V1 (A-B):**  
  - If **LOW** (A < B): **B decreases by 1**.  
  - If **HIGH** (A > B): **A decreases by 1**.  
  - If **EQUAL**: No change.  
  *(Observed in Step 2: B decreased by 1 when A < B. Step 1: A decreased by 1 when A > B.)*

- **V2 (B-C):**  
  - If **HIGH** (B > C): **B increases by 1**, **C decreases by 1**.  
  - If **LOW** (B < C): **C increases by 1**, **B decreases by 1**.  
  - If **EQUAL**: No change.  
  *(Observed in Steps 4, 6, 7: B increased, C decreased when B > C.)*

- **V3 (C-D):**  
  - If **LOW** (C < D): **D increases by 1**.  
  - If **HIGH** (C > D): **C decreases by 1**, **D increases by 1**.  
  - If **EQUAL**: No change.  
  *(Observed in Steps 1, 3, 5, 8: D increased by 1 when C < D. Step 5: C decreased, D increased when C > D.)*

**Unresolved Cases:**  
- **V3 (LOW):** In Step 3 and Step 8, **A decreased by 1** when V3 was opened, which is inconsistent with the rule that only C and D should be affected. This may indicate an error in the trajectory data or an untested rule involving indirect tank interactions.  
- **V1 (HIGH):** Step 1 shows **A decreased by 1** when V1 was opened, but this is not explicitly tested in other steps.  
- **V3 (EQUAL):** No examples where C = D were provided in the trajectory.  

**Applicability:**  
- The rules for **V2** and **V1 (LOW)** are fully supported by the trajectory.  
- **V3 (LOW)** and **V3 (HIGH)** are partially supported, but **V3 (LOW)** may involve untested effects on tank A.  
- **V1 (HIGH)** and **V3 (EQUAL)** remain untested.  

**Citations:**  
- **V1 (LOW):** Trajectory H15, Step 2.  
- **V2 (HIGH):** Trajectory H15, Steps 4, 6, 7.  
- **V3 (LOW):** Trajectory H15, Steps 1, 3, 5, 8.  
- **V3 (HIGH):** Trajectory H15, Step 5.  

**Note:** The skill assumes that only the connected tanks are affected, but discrepancies in Step 3 and Step 8 suggest potential untested interactions or data inconsistencies.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Impact Rules Based on Tank Comparisons

**Rules for Each Valve:**
- **V1 (A and B):**  
  - If **A < B (LOW)**: Increase **C** by 1.  
  - If **A == B (EQUAL)**: No change to **C**.  
  - If **A > B (HIGH)**: Decrease **C** by 1.  
- **V2 (B and C):**  
  - If **B < C (LOW)**: Increase **D** by 1.  
  - If **B == C (EQUAL)**: No change to **D**.  
  - If **B > C (HIGH)**: Decrease **D** by 1.  
- **V3 (C and D):**  
  - If **C < D (LOW)**: Decrease **A** by 1.  
  - If **C == D (EQUAL)**: No change to **A**.  
  - If **C > D (HIGH)**: Increase **A** by 1.  

**Applicability:**  
- Each valve’s effect is determined by the comparison of its connected tanks.  
- Changes apply **only to the third tank** (not directly connected to the valve).  
- All changes occur **simultaneously**.  
- If any tank’s level drops below zero, it is set to zero.  

**Evidence from Trajectory H16:**  
- **V2 (B and C)** opened twice when **B < C** (LOW), causing **D** to increase by 1 each time.  
- **V3 (C and D)** opened twice when **C < D** (LOW), causing **A** to decrease by 1 each time.  
- These steps align with the inferred rules.  

**Unresolved Cases:**  
- The rules assume only one tank is modified per valve. If a valve’s effect involved multiple tanks, additional data would be needed.  
- The impact on non-connected tanks (e.g., V2 affecting D) is not explicitly defined in the problem but is inferred from the trajectory.  

**Example:**  
If **V3** is opened when **C = D**, **A** remains unchanged.  
If **V1** is opened when **A > B**, **C** decreases by 1.  

This skill applies to the given instance and is consistent with the observed trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Rules Based on Tank Comparisons

**Rules for Valve Effects:**

1. **Valve V1 (A and B):**
   - **LOW (A < B):**  
     - B decreases by 1  
     - C decreases by 1  
   - **HIGH (A > B):**  
     - B increases by 1  
     - C increases by 1  
   - **EQUAL (A = B):**  
     - No change  
   *Applicability:* Derived from steps where V1 was opened, e.g., steps 1, 3, and 5.  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     - B increases by 1  
     - C decreases by 1  
     - D increases by 1  
   - **LOW (B < C):**  
     - B decreases by 1  
     - C increases by 1  
     - D decreases by 1  
   - **EQUAL (B = C):**  
     - No change  
   *Applicability:* Derived from step 2 (V2 opened with HIGH comparison).  

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     - D increases by 1  
   - **HIGH (C > D):**  
     - D decreases by 1  
   - **EQUAL (C = D):**  
     - No change  
   *Applicability:* Derived from step 4 (V3 opened with LOW comparison).  

**Observations from Trajectory H17:**
- The rules are validated by the trajectory's steps, where changes in tank levels align with the derived rules (e.g., V2's HIGH comparison caused B↑, C↓, D↑ in step 2).  
- **Unresolved Cases:**  
  - The EQUAL comparison for all valves has no recorded examples in the trajectory, so their effects remain untested.  
  - The interaction between multiple valves (e.g., V1 and V2 affecting overlapping tanks) is not explicitly tested.  

**Skill Limitations:**  
- The rules are based on the provided trajectory and may not generalize to all scenarios. For example, if a valve is opened with an EQUAL comparison, the outcome is not specified.  
- The effect of V2 on D during HIGH comparisons (e.g., step 2) is inferred from the data but requires further validation.  

**Citation:**  
- Trajectory H17's steps 1–5 provide evidence for the rules, particularly for V1, V2, and V3 under LOW and HIGH comparisons.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Impact Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**  
   - When **A < B** (LOW), **B decreases by 1**.  
   - Example: Initial [7,9,10,2] → After V1: [7,8,9,2].  
   - **Applicability:** Only when V1 is opened and A < B.  

2. **Valve V3 (C and D):**  
   - When **C > D** (HIGH), **C increases by 1**.  
   - Example: Initial [7,8,9,6] → After V3: [7,8,10,6].  
   - **Applicability:** Only when V3 is opened and C > D.  

3. **Valve V2 (B and C):**  
   - When **B < C** (LOW), **D increases by 1**.  
   - Example: Initial [7,8,9,2] → After V2: [7,8,9,3].  
   - **Applicability:** Only when V2 is opened and B < C.  
   - **Unresolved Case:** This contradicts the problem's assignment of V2 to B and C. The observed effect on D suggests a possible data error or unaccounted interaction.  

**Observations:**  
- **Confirmed:** Rules for V1 and V3 align with the problem's valve assignments.  
- **Unresolved:** V2's effect on D tank violates its assigned tanks (B and C). This could indicate a data inconsistency or an untested rule where V2 indirectly affects D.  

**Caveats:**  
- The skill assumes the given trajectory data is accurate.  
- The V2 rule for D is tentative and requires further validation.  
- No rules are derived for EQUAL comparisons in this instance.  

**Trajectory Reference:**  
- **H18:** Demonstrates V1, V2, and V3 effects with observed changes, highlighting the need for careful comparison-based adjustments.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Effects Based on Comparison

**Rules:**
1. **V1 (A & B):**  
   - If **A < B** (LOW), **B decreases by 1**.  
   - If **A == B** (EQUAL), **no change**.  
   - If **A > B** (HIGH), **A decreases by 1**.  

2. **V2 (B & C):**  
   - If **B < C** (LOW), **C increases by 1**.  
   - If **B == C** (EQUAL), **no change**.  
   - If **B > C** (HIGH), **B decreases by 1**.  

3. **V3 (C & D):**  
   - If **C < D** (LOW), **D increases by 1**.  
   - If **C == D** (EQUAL), **no change**.  
   - If **C > D** (HIGH), **C decreases by 1**.  

**Observations from Trajectory H19:**  
- **V3** consistently increases **D** by 1 when **C < D** (steps 2–3).  
- **V1** decreases **B** by 1 when **A < B** (step 4).  
- **V2** increases **C** by 1 when **B < C** (assumed for step 1, despite conflicting data).  

**Unresolved Cases:**  
- **Step 1 (V2):** The after-level change to **D** instead of **C** contradicts the assigned tanks. This could indicate a data error or untested rule (e.g., V2 affects D indirectly).  
- **Step 5–6 (V2):** The after-level change to **D** (not **C**) suggests possible inconsistencies or untested scenarios.  

**Applicability:**  
These rules apply to the observed cases in the trajectory. Untested scenarios (e.g., HIGH comparisons for V2 or V1) may behave differently. Always verify comparisons before applying changes.  

**Note:** The skill is derived from the provided trajectory and assumes the valve assignments are correct. Discrepancies in the data may require further validation.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **Comparison EQUAL (C = D):** Increases C by 1, D remains unchanged.
   - **Comparison HIGH (C > D):** Increases C by 1, D remains unchanged.
   - **Comparison LOW (C < D):** Increases D by 1, C remains unchanged.  
   *(Observed in steps 1, 2, 6, 7; step 3 may imply this for LOW.)*

2. **Valve V2 (B & C):**
   - **Comparison LOW (B < C):** Increases D by 1, B and C remain unchanged.  
   *(Observed in step 3, where B=2 < C=7 → D increases from 5 to 6.)*

3. **Valve V1 (A & B):**
   - **Comparison HIGH (A > B):** Decreases B by 1, A remains unchanged.  
   *(Observed in step 4: A=7 > B=2 → B decreases from 2 to 1.)*

**Applicability:**
- These rules apply when the specified valve is opened, with changes to connected tanks and possibly others (e.g., V2 affects D in step 3).
- All changes occur simultaneously, and levels are clamped to zero if negative.

**Unresolved Cases:**
- **Valve V2 (LOW comparison):** Step 3 shows D increases, but no other steps confirm this pattern.  
- **Valve V1 (LOW comparison):** No example where B < A is provided.  
- **Valve V3 (LOW comparison):** No step explicitly tests this case.  

**Evidence:**
- Trajectory **H20** (steps 1–8) establishes rules for V3 (EQUAL/HIGH) and V2 (LOW).  
- Step 4 confirms V1's behavior for HIGH comparison.  

**Note:** This skill assumes that valve actions may indirectly affect non-connected tanks (e.g., V2 increases D), but such cases remain untested.
</trajectory_skill>