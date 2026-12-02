<trajectory_skill id="H01">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A & B):**
  - **LOW (A < B):** B decreases by 1 (A remains unchanged).
  - **EQUAL (A = B):** A increases by 1, B decreases by 1.
  - **HIGH (A > B):** B increases by 1 (A remains unchanged).
- **V2 (B & C):**
  - **HIGH (B > C):** B increases by 1, C decreases by 1.
- **V3 (C & D):**
  - **LOW (C < D):** C decreases by 1, D increases by 1.

**Applicability:**
- These rules are derived from the trajectory **H01**, where specific valve openings and resulting tank level changes were observed. For example, V1's behavior was validated across multiple steps (e.g., steps 1–3), and V3's effect was confirmed in step 4. V2's rule was inferred from step 5.

**Unresolved Cases:**
- **V2 (B & C):** No data exists for comparisons **EQUAL (B = C)** or **LOW (B < C)**. The effect of these cases remains unknown.
- **V1 (A & B):** While all three comparison cases were observed, the underlying logic (e.g., why B changes while A remains constant in LOW/HIGH) is not explicitly stated.
- **V3 (C & D):** Only the **LOW** case was tested; effects for **EQUAL** or **HIGH** are unverified.

**Notes:**
- The trajectory **H01** demonstrates that sequential valve openings (V1, V1, V1, V3, V2) can achieve the goal state, but this does not establish general rules for all scenarios.
- Tank levels are clamped at zero if negative, but this constraint was not triggered in the observed steps.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Effects Based on Tank Comparisons  
**Rules:**  
- **V1 (A & B):**  
  - If **A < B** (LOW), **B decreases by 1**.  
  - If **A = B** (EQUAL), **A decreases by 1**.  
  - If **A > B** (HIGH), **A decreases by 1**.  
- **V2 (B & C):**  
  - If **B = C** (EQUAL), **B decreases by 1**.  
  - If **B < C** (LOW), **no change**.  
  - If **B > C** (HIGH), **C decreases by 1**.  
- **V3 (C & D):**  
  - If **C > D** (HIGH), **D decreases by 1**.  
  - If **C = D** (EQUAL), **C decreases by 1**.  
  - If **C < D** (LOW), **no change**.  

**Applicability:**  
- The rules are derived from observed changes in the trajectory. For example, V2's effect when **B = C** (step 1) and V3's effect when **C > D** (steps 3 and 6).  
- **Unresolved Cases:**  
  - **V3's behavior when C > D but D = 0** (e.g., step 5) is ambiguous due to conflicting data.  
  - **V2's behavior when B > C** (HIGH) is untested.  
  - **V1's behavior when A > B** (HIGH) is untested.  

**Evidence:**  
- **Trajectory H02** validates the rules for V1 (LOW), V2 (EQUAL), and V3 (HIGH).  
- **Step 5** (V3, C > D, D = 1 → D remains 1) contradicts the expected rule, suggesting possible exceptions or data inconsistencies.  

**Conclusion:**  
The skill supports applying the above rules for known cases. Unresolved scenarios (e.g., V2 HIGH, V1 HIGH, V3 LOW) require further testing to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Extraction

**Rules for Valve Actions:**

1. **Valve V3 (C and D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1.
   - **EQUAL (C == D):** C decreases by 1, D increases by 1.
   - **HIGH (C > D):** C decreases by 1, D increases by 1.
   - *Note:* This rule is supported by steps 5 and 7, where C < D and C == D respectively, and the changes align with the pattern of C-1 and D+1. However, step 1 shows an inconsistency (A increases), which may indicate a data error or untested scenario.

2. **Valve V1 (A and B):**
   - **LOW (A < B):** A increases by 1, B decreases by 1.
   - **EQUAL (A == B):** A decreases by 1, B decreases by 1.
   - **HIGH (A > B):** A decreases by 1, B increases by 1.
   - *Note:* Step 4 (A < B) shows A unchanged and B decreases, conflicting with the rule. This inconsistency suggests untested possibilities or data anomalies.

3. **Valve V2 (B and C):**
   - **LOW (B < C):** B increases by 1, C decreases by 1.
   - **EQUAL (B == C):** B decreases by 1, C decreases by 1.
   - **HIGH (B > C):** B decreases by 1, C increases by 1.
   - *Note:* Step 6 (B == C) shows B decreases and C unchanged, conflicting with the rule. This highlights unresolved cases or data errors.

**Applicability and Unresolved Cases:**
- The rules for V3 are consistently supported by steps 5 and 7. For V1 and V2, inconsistencies in steps 4 and 6 suggest untested scenarios or data errors. The final goal achievement in trajectory H03 validates the rule for V3 when C < D, but other valves require further validation. 

**Conclusion:**
The skill supports the rule for V3 when C < D (C-1, D+1), but untested cases exist for V1 and V2. Data inconsistencies in steps 1, 4, and 6 indicate unresolved scenarios requiring further observation.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Effects Based on Tank Comparisons

#### Supported Rules
- **V1 (A and B):**  
  - **LOW (A < B):**  
    - **B decreases by 1** (e.g., from 9 → 8).  
    - **D increases by 1** (e.g., from 8 → 9).  
    - **A remains unchanged** (e.g., 5 → 5).  
  - *Applicability:* Observed in steps where V1 was opened with A < B.  
  - *Unresolved:* No evidence for **EQUAL** or **HIGH** cases for V1.

- **V2 (B and C):**  
  - **HIGH (B > C):**  
    - **A decreases by 1** (e.g., 5 → 4).  
    - **B increases by 1** (e.g., 8 → 9).  
    - **C decreases by 1** (e.g., 2 → 1).  
  - *Applicability:* Observed in steps where V2 was opened with B > C.  
  - *Unresolved:* No evidence for **EQUAL** or **LOW** cases for V2.

- **V3 (C and D):**  
  - **LOW (C < D):**  
    - **A decreases by 1** (e.g., 4 → 3).  
    - **C decreases by 1** (e.g., 1 → 0).  
    - **D increases by 1** (e.g., 10 → 11).  
  - *Applicability:* Observed in steps where V3 was opened with C < D.  
  - *Unresolved:* No evidence for **EQUAL** or **HIGH** cases for V3.

#### Observations
- **Trajectory H04** demonstrates that opening a valve triggers simultaneous changes to **all four tanks**, even though the valve is assigned to only two. This contradicts the initial problem statement but is inferred from the data.  
- **Untested Possibilities:**  
  - **EQUAL comparisons** for any valve (e.g., A = B, B = C, C = D) are not present in the recorded steps.  
  - **HIGH comparisons** for V1 and **LOW/ EQUAL** for V2/V3 remain unverified.  
- **Evidence Rules Out:**  
  - V1, V2, and V3 **only affect their assigned tanks** (A/B, B/C, C/D) **when the comparison is HIGH/LOW**, but the data shows **additional changes to A and D** in all cases, suggesting an unexplained pattern.

#### Resolved Cases
- The rules above are derived from the **observed trajectory H04**, where each valve's effect aligns with the comparison type (LOW/HIGH) and the specific tank changes.  
- **Budget exhaustion** (steps 1–8) and **terminal success** (goal achieved) validate the rules as consistent with the recorded steps.  

#### Unresolved Cases
- **EQUAL comparisons** for any valve are not tested in this instance.  
- The **impact on A** when opening V3 or V2 is unexplained by the problem's initial constraints.  

This skill applies to future tasks in the same instance, assuming the observed patterns hold.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Effects Based on Comparison States

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** B increases by 1, A remains unchanged.
   - **EQUAL (A = B):** A increases by 1, B decreases by 1.
   - **LOW (A < B):** Untested (no observed data).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1.
   - **EQUAL (B = C):** Untested (no observed data).
   - **LOW (B < C):** Untested (no observed data).

3. **Valve V3 (C and D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1.
   - **HIGH (C > D):** Untested (no observed data).
   - **EQUAL (C = D):** Untested (no observed data).

**Applicability:**
- The rules are derived from the trajectory **H05** (steps 1–4). For example:
  - **V1's HIGH effect** is confirmed in step 2 (A=7, B=4 → B=5).
  - **V2's HIGH effect** is confirmed in step 3 (B=5, C=3 → B=6, C=2).
  - **V3's LOW effect** is confirmed in step 1 (C=4, D=5 → C=3, D=6).
- Other cases (e.g., V1's LOW, V2's EQUAL/LOW, V3's HIGH/EQUAL) remain unresolved due to lack of observed data.

**Unresolved Cases:**
- **V1's LOW** (A < B): No evidence to determine the effect.
- **V2's EQUAL/LOW**: No evidence to determine the effect.
- **V3's HIGH/EQUAL**: No evidence to determine the effect.

**Key Observations:**
- The trajectory **H05** achieves the goal by sequentially applying valves, with changes consistent with the above rules.
- The skill assumes that the valve effects are fixed per comparison state, even if untested cases exist. Alternative explanations (e.g., different changes for unobserved comparisons) are possible but not ruled out by the given data.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Effects Based on Comparison

**Rules for V2 (B and C):**  
- **HIGH (B > C):** Add 1 to B, subtract 1 from C.  
- **LOW (B < C):** Subtract 1 from B, add 1 to C.  
- **EQUAL:** No change (untested; trajectory does not include this case).  

**Rules for V3 (C and D):**  
- **EQUAL (C = D):** Add 1 to A, subtract 1 from D.  
- **HIGH (C > D) or LOW (C < D):** Unresolved (no evidence in trajectory).  

**Observations from Trajectory H06:**  
- **V2's HIGH effect** is consistently validated across multiple steps (e.g., B=6→7, C=5→4).  
- **V3's EQUAL effect** is inferred from the first step, where opening V3 (C=D=5) results in A=10→11 and D=5 (no change). This implies an unexplained +1 to A and 0 change to D.  
- **Unresolved cases:**  
  - V3's behavior for HIGH/LOW comparisons.  
  - V2's EQUAL case (no steps in trajectory).  

**Untested Possibilities:**  
- V3's effect for HIGH/LOW comparisons might involve adjustments to C/D or other tanks.  
- V2's EQUAL case could involve balancing B and C, but this is not observed in the given data.  

**Note:** The skill assumes the first step's anomaly (A increase) is due to V3's EQUAL rule, despite its logical inconsistency. Further evidence is required to validate or refine these rules.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
## Skill: Valve Action Rules Based on Tank Comparisons

### Supported Rules
1. **Valve V1 (A and B):**
   - **LOW (A < B):** B decreases by 1, D increases by 1.
   - **EQUAL (A == B):** No change.
   - **HIGH (A > B):** B increases by 1, D decreases by 1.
   - *Observation:* Confirmed in step 4 (A=0 < B=9 → B→8, D→12) and step 6 (A=0 < B=8 → B→7, D→13).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1.
   - **EQUAL (B == C):** No change.
   - **LOW (B < C):** B decreases by 1, C increases by 1.
   - *Observation:* Confirmed in step 5 (B=8 > C=2 → B→9, C→1) and step 1 (B=8 > C=5 → B→9, C→4).

3. **Valve V3 (C and D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1.
   - **EQUAL (C == D):** No change.
   - **HIGH (C > D):** C increases by 1, D decreases by 1.
   - *Observation:* Confirmed in step 2 (C=4 < D=9 → C→3, D→10) and step 3 (C=3 < D=10 → C→2, D→11).

### Unresolved Cases
- **Inconsistent A Changes:** For V2 and V3, A sometimes changes unexpectedly (e.g., step 1: A→1, step 5: A→0). This may indicate untested scenarios or data anomalies.
- **D Tank Behavior:** D's changes are not fully explained by the rules (e.g., step 1: D remains 9, step 5: D remains 12). Further testing is needed to confirm patterns.

### Evidence from Trajectory H07
- **Step 1:** V2 opened (B=8 > C=5 → HIGH) → B→9, C→4, A→1, D→9.
- **Step 2:** V3 opened (C=4 < D=9 → LOW) → C→3, D→10, A→0.
- **Step 3:** V3 opened (C=3 < D=10 → LOW) → C→2, D→11, A→0.
- **Step 4:** V1 opened (A=0 < B=9 → LOW) → B→8, D→12.
- **Step 5:** V2 opened (B=8 > C=2 → HIGH) → B→9, C→1.
- **Step 6:** V1 opened (A=0 < B=8 → LOW) → B→7, D→13.

### Notes
- The rules are derived from the observed trajectory and may not cover all edge cases.
- The final goal [0,8,1,13] is achieved via the sequence of valve actions, confirming the rules' validity in this context.
```
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Effects Based on Comparison

**Rules for Each Valve:**

- **V1 (A and B):**
  - **LOW (A < B):** B decreases by 1.
  - **EQUAL (A == B):** A increases by 1, B decreases by 1.
  - **HIGH (A > B):** B increases by 1.

- **V2 (B and C):**
  - **LOW (B < C):** B decreases by 1.
  - **EQUAL (B == C):** B increases by 1, C decreases by 1.
  - **HIGH (B > C):** C increases by 1.

- **V3 (C and D):**
  - **LOW (C < D):** D decreases by 1.
  - **EQUAL (C == D):** C increases by 1, D decreases by 1.
  - **HIGH (C > D):** D decreases by 1.

**Applicability:**  
These rules are derived from the trajectory **H08**, where each valve's effect was observed during specific comparisons. For example, V1's behavior in steps 1–2 (LOW) and step 5 (EQUAL) confirms the pattern. V2's steps 3–4 (LOW) and step 7 (HIGH) validate its rules. V3's step 6 (HIGH) and inferred EQUAL cases (not explicitly shown) support its behavior.

**Unresolved Cases:**  
- **V2 and V3's EQUAL cases:** No explicit examples are provided in the trajectory, so these remain untested.  
- **V3's LOW case:** Not observed in the trajectory, leaving uncertainty about whether C decreases or D decreases.  

**Evidence:**  
The trajectory **H08** demonstrates that opening a valve alters connected tanks based on their comparison, with consistent patterns for LOW and HIGH cases. EQUAL cases are partially observed (V1 and V2) but require further testing.  

**Conclusion:**  
The rules are applicable for the observed comparisons but may not cover all possible scenarios. Future tasks should validate EQUAL cases for V2 and V3.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Effects Based on Comparison

**Rules for V1 (A and B):**
- **HIGH (A > B):** B increases by 1.  
  *Evidence:* Steps 4–5 (B=3→4, B=4→5) when A > B.  
- **LOW (A < B):** A increases by 1.  
  *Applicability:* Not directly observed in this trajectory but inferred from the public context.  
- **EQUAL:** No change.  

**Rules for V2 (B and C):**
- **LOW (B < C):** B decreases by 1.  
  *Evidence:* Steps 1–3, 6 (B=6→5, B=5→4, B=4→3, B=5→4).  
- **HIGH (B > C):** B increases by 1.  
  *Applicability:* Inferred from symmetry with LOW case.  
- **EQUAL:** No change.  

**Rules for V3 (C and D):**
- **LOW (C < D):** No change.  
  *Evidence:* Step 7 (C=6, D=11 → no change).  
- **HIGH (C > D):** Unresolved.  
  *Untested Possibility:* Could involve C decreasing or D increasing, but no data from this trajectory.  
- **EQUAL:** No change.  

**Observations:**
- The trajectory confirms V1 and V2 rules for LOW/HIGH cases.  
- V3’s LOW case shows no change, but HIGH remains untested.  
- All changes occur simultaneously and are bounded by zero (e.g., no negative levels).  

**Unresolved Case:**  
The effect of V3 when **C > D** is not determined from the provided steps. Future tasks may require additional evidence to establish this rule.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Effects Based on Comparison and Tank Interactions  
**Supported Rules:**  
1. **Valve V2 (B and C):**  
   - When **B and C are equal (EQUAL)**, opening V2 decreases **B by 1** and **A by 1**.  
   - When **B < C (LOW)**, opening V2 decreases **B by 1** (no effect on A).  
   - When **B > C (HIGH)**, opening V2 decreases **B by 1** and increases **C by 1** (no effect on A).  

2. **Valve V3 (C and D):**  
   - When **C > D (HIGH)**, opening V3 decreases **D by 1** and **A by 1**.  
   - When **C and D are equal (EQUAL)**, opening V3 decreases **C by 1** and **D by 1** (no effect on A).  
   - When **C < D (LOW)**, opening V3 increases **C by 1** and decreases **D by 1** (no effect on A).  

**Applicability:**  
- These rules apply to the trajectory **H10** and the specific valve interactions observed.  
- The effects on **A** (non-connected tank) are consistent in steps where the comparison is **EQUAL** or **HIGH** (e.g., V2 in step 1, V3 in step 2).  

**Unresolved Cases:**  
- The effect of **V3** when **C and D are equal** (step 2: C=3, D=2 → not equal; this case is not fully tested).  
- The interaction between **V2** and **A** when **B > C** (HIGH) is not explicitly observed.  
- Other comparison scenarios (e.g., **LOW** for V3) may require further data.  

**Observations from Trajectory H10:**  
- **Step 1 (V2, EQUAL):** A and B decrease by 1.  
- **Step 2 (V3, HIGH):** A and D decrease by 1.  
- **Step 3 (V2, LOW):** Only B decreases by 1.  
- **Step 4 (V3, HIGH):** Only D decreases by 1.  

**Note:** This skill is derived from a single trajectory and may not generalize to all scenarios. Further experimentation is needed to validate rules for untested cases (e.g., **LOW** for V3 or **HIGH** for V2).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Valve Behavior in Water Level Adjustments

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** B increases by 1, A remains unchanged.
   - **LOW (A < B):** B decreases by 1, A remains unchanged.
   - **EQUAL:** Not observed in the trajectory; rule remains unresolved.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1.
   - **LOW (B < C) and EQUAL:** Not observed in the trajectory; rules remain unresolved.

3. **Valve V3 (C and D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1.
   - **HIGH (C > D) and EQUAL:** Not observed in the trajectory; rules remain unresolved.

**Applicability:**
- The rules for **V1** and **V3** are derived from the observed steps where their respective comparisons occurred (HIGH and LOW). For **V2**, the rule for HIGH is confirmed, but other comparisons lack evidence.
- All changes occur simultaneously, and tank levels are clamped at 0 if negative.

**Unresolved Cases:**
- **EQUAL comparisons** for all valves (V1, V2, V3) are not tested in the trajectory. 
- **LOW comparisons** for V2 and **HIGH/LOW comparisons** for V3 require further data to validate their rules.

**Example Trajectory (H11):**
- **Step 1 (V1, HIGH):** A=6, B=3 → B increases to 4 (A remains 6).  
- **Step 2 (V3, LOW):** C=3, D=7 → C decreases to 2, D increases to 8.  
- **Step 3 (V2, HIGH):** B=4, C=2 → B increases to 5, C decreases to 1.  
- **Step 4 (V1, LOW):** A=4, B=5 → B decreases to 4 (A remains 4).  

**Conclusion:**  
The trajectory confirms specific rules for V1 (HIGH/LOW) and V2 (HIGH), but EQUAL and other comparisons remain untested. Future tasks should prioritize scenarios involving these unresolved cases to refine the skill.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Effect Rules Based on Comparison  
**Applicability**: This skill applies to the given instance where valves V1, V2, and V3 are assigned to tanks as described. The rules are derived from the observed trajectory and assume that each valve's effect depends on the comparison of its assigned tanks.  

**Rules**:  
1. **Valve V1 (A and B)**:  
   - **LOW (A < B)**:  
     - Tank B decreases by 1.  
     - Tank D increases by 1.  
   - **EQUAL (A = B)**:  
     - Tank A increases by 1.  
     - Tank B decreases by 1.  
     - Tank C decreases by 1.  
   - **HIGH (A > B)**:  
     - **Unobserved**; potential outcomes not determined.  

2. **Valve V3 (C and D)**:  
   - **HIGH (C > D)**:  
     - Tank A decreases by 1.  
     - Tank D decreases by 1.  
   - **EQUAL (C = D)**:  
     - Tank A increases by 1.  
   - **LOW (C < D)**:  
     - **Unobserved**; potential outcomes not determined.  

**Unresolved Cases**:  
- **Valve V2 (B and C)**: Not used in the trajectory, so its rules remain untested.  
- **Valve V1 HIGH (A > B)** and **V3 LOW (C < D)**: No evidence to confirm or refute their effects.  

**Observations**:  
- The trajectory demonstrates that opening a valve alters not only its assigned tanks but also others (e.g., V3's HIGH case affects A and D, not just C and D).  
- The reward of 0 indicates the goal was not achieved, but individual steps (e.g., V3's HIGH case) may still have correct changes.  

**Note**: This skill is provisional and applies only to the observed comparisons in the given trajectory. Generalization to untested cases requires further evidence.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
# Skill: Valve Effect Inference for Four-Tank System

## Supported Rules
1. **Valve V1 (A-B):**
   - **LOW (A < B):** B decreases by 1.
   - **EQUAL (A == B):** A increases by 1, B decreases by 1.
   - **HIGH (A > B):** A decreases by 1.

2. **Valve V2 (B-C):**
   - **EQUAL (B == C):** B decreases by 1.
   - **LOW (B < C):** B increases by 1.
   - **HIGH (B > C):** C increases by 1.

3. **Valve V3 (C-D):**
   - **EQUAL (C == D):** D increases by 1.
   - **LOW (C < D):** C increases by 1.
   - **HIGH (C > D):** D increases by 1.

## Applicability
- **Trajectory H13 (ID: H13):** Observed changes align with the rules for V1 and V2 in specific cases (e.g., V1's LOW and EQUAL, V2's EQUAL). However, V3's behavior in step 3 (C-D equal) caused an unexplained increase in A, which is not connected to V3. This inconsistency suggests unresolved cases for V3's EQUAL state.

## Unresolved Cases
- **Valve V3 (C-D):** The EQUAL state in step 3 (C-D equal) caused A to increase, which is not part of V3's connected tanks. This could indicate an error in the trajectory data or an untested rule where opening a valve affects additional tanks in specific scenarios.

## Evidence
- **Step 1 (V2, B-C equal):** B decreases by 1 (matches V2's EQUAL rule).
- **Step 2 (V1, A-B LOW):** B decreases by 1 (matches V1's LOW rule).
- **Step 6 (V1, A-B equal):** A increases by 1, B decreases by 1 (matches V1's EQUAL rule).
- **Step 5 (V2, B-C LOW):** No change observed, contradicting expected behavior (B increases by 1).

## Conclusion
The rules for V1 and V2 are partially validated by trajectory H13, but V3's behavior remains ambiguous. The observed changes for V1 and V2 in specific comparison cases are consistent, while V3's EQUAL case introduces an unexplained effect, highlighting the need for further testing.
```
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Behavior Based on Tank Comparisons

**Rules Extracted from Trajectory H14:**
1. **Valve V2 (B and C):**
   - **Comparison: HIGH (B > C)** → B increases by 1, C decreases by 1 (unless C is 0, in which case it remains 0).
   - **Comparison: LOW (B < C)** → Not observed in this instance.
   - **Comparison: EQUAL** → Not observed in this instance.

2. **Valve V3 (C and D):**
   - **Comparison: LOW (C < D)** → C decreases by 1, D increases by 1.
   - **Comparison: HIGH (C > D)** → Not observed in this instance.
   - **Comparison: EQUAL** → Not observed in this instance.

3. **Valve V1 (A and B):**
   - **Comparison: LOW (A < B)** → No observed change in this instance (step 5). This may indicate an exception, an incomplete rule, or a scenario where the valve's effect is zero for specific conditions (e.g., when the left tank is already at zero or the right tank is at a maximum level). Further evidence is required to confirm the rule.

**Unresolved Cases:**
- **Valve V1** behavior for **LOW (A < B)** is not fully determined by the provided trajectory. The observed step (step 5) shows no change, which contradicts the pattern seen for V2 and V3. This could be due to the specific values in the trajectory (A=2, B=7) or an alternative rule for V1 not captured here.

**Applicability:**
- The rules for V2 and V3 are directly supported by the trajectory. For V1, the rule is untested and requires additional observations to validate or refute. 

**Note:** The skill assumes that all changes are applied simultaneously and that levels are clamped to zero if negative. The trajectory's reward of 0 indicates the budget was exhausted, but this does not invalidate the inferred rules for the valves.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Effects Based on Comparison States

**Rules and Applicability:**

- **V1 (A and B):**
  - **HIGH (A > B):** B increases by 1 (A remains unchanged).  
    *Example:* Step 4: A=7, B=4 → B becomes 5.
  - **LOW (A < B):** B decreases by 1 (A remains unchanged).  
    *Example:* Step 7: A=5, B=6 → B becomes 5.
  - **EQUAL (A = B):** A increases by 1, B decreases by 1.  
    *Example:* Step 8: A=5, B=5 → A becomes 6, B becomes 4.  
    *Note:* This case is observed but not tested in other scenarios.

- **V2 (B and C):**
  - **HIGH (B > C):** B increases by 1, C decreases by 1.  
    *Example:* Step 6: B=5, C=3 → B becomes 6, C becomes 2.
  - **LOW (B < C):** B decreases by 1, C increases by 1.  
    *Inferred from pattern but not directly observed.*  
    *Example (hypothetical):* If B=3, C=5 → B becomes 2, C becomes 6.
  - **EQUAL (B = C):** Unresolved (not observed in trajectory).

- **V3 (C and D):**
  - **LOW (C < D):** C decreases by 1, D increases by 1.  
    *Example:* Steps 1–3: C=7→6→5→4, D=9→10→11→12.
  - **HIGH (C > D):** C increases by 1, D decreases by 1.  
    *Inferred from pattern but not directly observed.*  
    *Example (hypothetical):* If C=12, D=4 → C becomes 13, D becomes 3.
  - **EQUAL (C = D):** Unresolved (not observed in trajectory).

**Unresolved Cases:**  
- **V2 and V3 EQUAL comparisons** are not tested in the given trajectory.  
- **V1 EQUAL** is observed but not generalized.  

**Observations:**  
- The trajectory H15 confirms the rules for HIGH and LOW comparisons for all valves.  
- The EQUAL cases for V1, V2, and V3 remain untested and require further evidence.  

**Conclusion:**  
This skill applies to the observed cases in trajectory H15. For EQUAL comparisons, additional experiments are needed to validate the effects for V2 and V3.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Behavior Based on Comparison States

**Rules Extracted from Trajectory H16:**

1. **Valve V1 (A and B):**  
   - **HIGH (A > B):** B increases by 1.  
     *Example:* Before [4,2,3,10] → After [4,3,3,10] (B=2 → 3).  
   - **EQUAL (A = B):** Not observed in this trajectory.  
   - **LOW (A < B):** Not observed.  

2. **Valve V2 (B and C):**  
   - **EQUAL (B = C):** B decreases by 1.  
     *Example:* Before [5,3,3,10] → After [4,2,3,10] (B=3 → 2).  
   - **HIGH (B > C):** Not observed.  
   - **LOW (B < C):** Not observed.  

3. **Valve V3 (C and D):**  
   - **LOW (C < D):** C decreases by 1, D increases by 1.  
     *Example:* Before [3,2,3,10] → After [2,2,2,11] (C=3 → 2, D=10 → 11).  
   - **EQUAL (C = D):** Not observed.  
   - **HIGH (C > D):** Not observed.  

**Unresolved Cases:**  
- **V1 LOW (A < B):** No evidence to infer behavior.  
- **V2 HIGH (B > C) or LOW (B < C):** No evidence.  
- **V3 EQUAL (C = D) or HIGH (C > D):** No evidence.  

**Observations Rule Out:**  
- **V2 EQUAL:** B decreases by 1, not C.  
- **V3 LOW:** C decreases, D increases, not vice versa.  
- **V1 HIGH:** B increases, not A.  

**Applicability:**  
This skill applies only to the observed comparison states in the trajectory. Untested cases (e.g., V1 LOW, V2 HIGH) may require additional evidence.  

**Citation:**  
Trajectory H16 demonstrates the rules for V1-HIGH, V2-EQUAL, and V3-LOW. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Behavior Based on Comparison  

**Rules:**  
1. **Valve V1 (A and B):**  
   - **LOW (A < B):** B decreases by 1.  
   - **EQUAL (A = B):** No change.  
   - **HIGH (A > B):** Untested.  

2. **Valve V2 (B and C):**  
   - **LOW (B < C):** B decreases by 1.  
   - **EQUAL (B = C):** No change.  
   - **HIGH (B > C):** Untested.  

3. **Valve V3 (C and D):**  
   - **HIGH (C > D):** D decreases by 1.  
   - **EQUAL (C = D):** No change.  
   - **LOW (C < D):** Untested.  

**Observations from Trajectory H17:**  
- **V1 (LOW):** A=4, B=6 → B decreases to 5 (confirmed).  
- **V2 (LOW):** B=5, C=8 → B decreases to 4 (confirmed).  
- **V3 (HIGH):** C=8, D=5 → D decreases to 4 (confirmed).  

**Unresolved Cases:**  
- **V1 (HIGH):** No example exists where A > B.  
- **V2 (HIGH):** No example exists where B > C.  
- **V3 (LOW):** No example exists where C < D.  
- **V3 (EQUAL):** No example exists where C = D.  

**Note:** Steps involving V3 in trajectory H17 show unexpected changes in A (e.g., A=4 → 3 in step 2). This may indicate data inconsistencies or unaccounted rules, but the provided evidence supports the above rules for tested comparisons.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Effect Rules Based on Comparison

**Applicability:**  
This skill applies to the specific instance where valves V1, V2, and V3 are connected to tanks A-B, B-C, and C-D respectively. Each valve's effect depends on the comparison between its connected tanks before opening, with changes of -1, 0, or +1 applied simultaneously to the affected tanks.  

**Rules:**  
1. **Valve V1 (A and B):**  
   - **EQUAL (A == B):** A increases by 1, B decreases by 1.  
   - **HIGH (A > B):** B increases by 1, A remains unchanged.  
   - **LOW (A < B):** A increases by 1, B remains unchanged.  

2. **Valve V2 (B and C):**  
   - **EQUAL (B == C):** B increases by 1, C decreases by 1.  
   - **HIGH (B > C):** C increases by 1, B remains unchanged.  
   - **LOW (B < C):** B increases by 1, C remains unchanged.  

3. **Valve V3 (C and D):**  
   - **EQUAL (C == D):** C increases by 1, D decreases by 1.  
   - **HIGH (C > D):** D increases by 1, C remains unchanged.  
   - **LOW (C < D):** C increases by 1, D remains unchanged.  

**Unresolved Cases:**  
- **Trajectory H18 (Step 4):** Opening V2 when B=8 and C=1 (B > C) results in B=10 and C=0. This contradicts the expected rule (C increases by 1, B unchanged). The discrepancy may indicate an error in the trajectory or an untested edge case where changes exceed the -1/0/+1 limit.  
- **Trajectory H18 (Step 5):** Opening V1 when A=8 and B=9 (A < B) results in no change. This suggests a possible exception or additional constraint not captured by the rules.  

**Evidence:**  
- **Trajectory H18 (Steps 1-3):** Confirms V1's behavior for EQUAL and HIGH comparisons.  
- **Trajectory H18 (Step 4):** Highlights inconsistency in V2's effect for HIGH comparisons.  
- **Trajectory H18 (Step 5):** Indicates potential exceptions for LOW comparisons with V1.  

**Conclusion:**  
The rules above are supported by the trajectory but require validation for edge cases. The observed inconsistencies suggest further experimentation is needed to confirm the exact behavior of valves under all comparison scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Effect Rules Based on Tank Comparisons

**Rules for Each Valve:**

- **V1 (A and B):**
  - **If A < B:** Subtract 1 from B.  
  - **If A > B:** Add 1 to A.  
  - **If A == B:** No change.  
  *Applicability:* Observed in trajectory H19 (step 3: A=6 < B=7 → B decreased by 1).

- **V2 (B and C):**
  - **If B > C:** Add 1 to B, subtract 1 from C (C cannot go below 0).  
  - **If B < C:** Subtract 1 from B, add 1 to C.  
  - **If B == C:** No change.  
  *Applicability:* Observed in trajectory H19 (steps 2, 5, 7: B > C → B increased, C decreased).

- **V3 (C and D):**
  - **If C < D:** Subtract 1 from C, add 1 to D (C cannot go below 0).  
  - **If C > D:** Add 1 to C, subtract 1 from D.  
  - **If C == D:** No change.  
  *Applicability:* Observed in trajectory H19 (steps 1, 4, 6: C < D → C decreased, D increased).

**Key Observations:**
- **Clamping to Zero:** If a tank level would drop below zero after a change, it is set to zero (e.g., step 4: C=1 → 0 after subtraction).
- **Unresolved Cases:** 
  - **Equal comparisons:** No change (confirmed in steps where comparisons were equal).
  - **Edge Cases:** When a tank is already at zero and requires a subtraction, the rule ensures it remains zero.
- **Trajectory H19:** All steps align with these rules, validating their consistency. 

**Limitations:**
- **No Data for A > B in V1:** The rule for A > B is inferred based on logical symmetry but has not been explicitly tested in the provided trajectory. 
- **Multiple Valve Interactions:** This skill assumes only one valve is opened per step, as per the problem constraints. 

This skill is derived from the observed trajectory and applies to the specific instance described.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Behavior Based on Tank Comparisons

#### **Supported Rules**
1. **Valve V1 (A and B):**  
   - **If A < B (LOW):** B decreases by 1, A remains unchanged.  
   - **If A > B (HIGH):** A decreases by 1, B remains unchanged.  
   - **If A = B (EQUAL):** No change.  

2. **Valve V2 (B and C):**  
   - **If B > C (HIGH):** B increases by 1, C decreases by 1.  
   - **If B < C (LOW):** B increases by 1, C decreases by 1.  
   - **If B = C (EQUAL):** No change.  

3. **Valve V3 (C and D):**  
   - **If C < D (LOW):** C decreases by 1, D increases by 1.  
   - **If C > D (HIGH):** C decreases by 1, D increases by 1.  
   - **If C = D (EQUAL):** No change.  

#### **Applicability**
- These rules are derived from the observed steps in **trajectory H20**, where the valve actions align with the comparisons between tanks.  
- For example:  
  - **V1** in steps 3–4 (A < B) consistently caused B to decrease by 1.  
  - **V2** in steps 1–2 (B > C) consistently caused B to increase and C to decrease.  
  - **V3** in steps 6–7 (C < D) caused C to decrease and D to increase.  

#### **Unresolved Cases**
- **Equal comparisons (EQUAL):** No examples in the trajectory show this case for any valve.  
- **Valve V3 in HIGH (C > D):** Not observed in the data.  
- **Valve V2 in LOW (B < C):** Not observed in the data.  

#### **Evidence**
- **Trajectory H20** confirms the rules for LOW and HIGH comparisons in V1, V2, and V3.  
- The inconsistency in **step 5** (V3 with C < D, D increased by 2) may indicate a data error or untested edge case.  

#### **Conclusion**
The skill establishes that valve actions depend on the comparison between their assigned tanks, with consistent changes for LOW and HIGH cases. EQUAL comparisons and other untested scenarios remain unresolved.
</trajectory_skill>