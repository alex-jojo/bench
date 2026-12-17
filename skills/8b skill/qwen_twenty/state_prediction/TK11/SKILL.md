<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Tank Level Adjustments

**Supported Rules:**
- **Valve V1 (A-B):**
  - **HIGH (A > B):** Delta = `[0, +1, 0, 0]` (increases B, leaves A unchanged).
  - **LOW (B > A):** Delta = `[+1, -1, 0, 0]` (increases A, decreases B).
  - **EQUAL (A = B):** Delta = `[-1, +1, 0, 0]` (decreases A, increases B).

- **Valve V2 (B-C):**
  - **HIGH (B > C):** Delta = `[0, 0, 0, -1]` (decreases D).
  - **LOW (C > B):** Delta = `[0, 0, +1, 0]` (increases C).
  - **EQUAL (B = C):** Delta = `[0, 0, 0, 0]` (no change).

- **Valve V3 (C-D):**
  - **HIGH (C > D):** Delta = `[0, -1, -1, 0]` (decreases B and C).
  - **LOW (D > C):** Delta = `[0, 0, +1, 0]` (increases C).
  - **EQUAL (C = D):** Delta = `[0, 0, 0, 0]` (no change).

**Applicability:**
- These rules are derived from the trajectory **H01** and apply to the specific comparison cases observed. 
- **Unresolved Cases:** For V2 and V3, the delta for HIGH/LOW cases may involve unexpected tank adjustments (e.g., V2's HIGH case affects D, not C). Further evidence is required to confirm these patterns.

**Observations:**
- The trajectory **H01** successfully reaches the goal by applying these deltas in sequence, confirming their validity for the given conditions.
- **Untested Possibilities:** The rules may not generalize to all scenarios (e.g., if a valve's delta affects non-connected tanks in other contexts). 

**Note:** This skill is specific to the provided trajectory and assumes the rules apply consistently within the same instance.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory

#### **Rules for Valves**  
1. **Valve V3 (C and D):**  
   - **EQUAL (C = D):** Δ = [0, -1, +1, -1]  
     *Example:* Initial [4,6,4,4] → [4,5,5,3] (C↑1, D↓1, B↓1).  
   - **HIGH (C > D):** Δ = [0, -1, -1, 0]  
     *Example:* [4,5,5,3] → [4,4,4,3] (C↓1, D↓0, B↓1).  
   - **LOW (C < D):** Δ = [0, +1, 0, 0]  
     *Example:* [5,1,3,5] → [5,2,3,5] (B↑1, others unchanged).  

2. **Valve V2 (B and C):**  
   - **EQUAL (B = C):** Δ = [+1, -1, 0, +1]  
     *Example:* [4,3,3,3] → [5,2,3,4] (A↑1, B↓1, D↑1).  
   - **LOW (B < C):** Δ = [0, -1, 0, +1]  
     *Example:* [5,2,3,4] → [5,1,3,5] (B↓1, D↑1).  
   - **HIGH (B > C):** *Unobserved in trajectory.*  

#### **Key Observations**  
- **Delta vectors apply to all four tanks** simultaneously, even if the valve only connects two tanks.  
- **Negative levels are clamped to zero** (e.g., if a tank’s level drops below zero after applying Δ).  
- **Valve V2’s HIGH case** (B > C) is untested in the given data.  

#### **Unresolved Cases**  
- **Valve V1 (A and B):** No steps in the trajectory involve V1.  
- **Valve V2’s HIGH case:** No evidence to confirm or refute its rule.  

#### **Applicability**  
These rules are derived from the observed trajectory (ID: H02) and apply to the specified valves and comparison cases. They cannot be generalized to other scenarios without further data.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Δ = [1, -1, 0, 1]  
    *Example:* Step 3: [3,5,4,0] → [4,4,4,1] (A+1, B-1, D+1).
  - **EQUAL (A == B):** Δ = [-1, +1, 0, 0]  
    *Example:* Step 4: [4,4,4,1] → [3,5,4,1] (A-1, B+1).
- **V2 (B and C):**
  - **HIGH (B > C):** Δ = [0, 0, 0, -1]  
    *Example:* Steps 1-2: [3,5,4,2] → [3,5,4,1] (D-1).

**Unresolved Cases:**
- **V2 (EQUAL/LOW):** No observed examples to determine deltas.
- **V3 (C and D):** No examples provided to infer rules.

**Key Observations:**
- Delta vectors apply to **all four tanks** (A, B, C, D) simultaneously, regardless of the valve's assigned tanks.
- The comparison is always between the two tanks the valve connects (e.g., V1 compares A and B).
- Deltas for unobserved cases (e.g., V2 EQUAL, V3 all cases) cannot be inferred from this trajectory.

**Evidence Cited:**
- Trajectory "H03" steps 1-7 demonstrate V1 and V2 rules for specific comparison cases.  
- V1's LOW and EQUAL deltas are validated across multiple steps.  
- V2's HIGH delta is consistent in steps 1 and 2.  

**Untested Possibilities:**
- Could V3's rules involve interactions with other tanks?  
- Might other comparison cases (e.g., V2 LOW) produce different deltas?  
- Are there scenarios where deltas for non-assigned tanks are non-zero?  

This skill is limited to the observed cases and cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **V1 (A-B):**
  - *HIGH (A > B):* `[0, +1, 0, 0]` (B increases by 1, others unchanged)
  - *LOW (A < B):* `[1, -1, 0, +1]` (A increases by 1, B decreases by 1, D increases by 1)
- **V2 (B-C):**
  - *LOW (B < C):* `[0, -1, 0, +1]` (B decreases by 1, D increases by 1)
- **V3 (C-D):**
  - *EQUAL (C = D):* `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1)
  - *LOW (C < D):* `[0, +1, 0, 0]` (B increases by 1, others unchanged)

**Unresolved Cases:**
- **V1 (EQUAL):** No evidence from trajectory.
- **V2 (HIGH, EQUAL):** No evidence from trajectory.
- **V3 (HIGH):** No evidence from trajectory.

**Key Observations:**
- Delta vectors apply to **all four tanks** simultaneously, even if the valve connects only two.
- The trajectory confirms that **comparison cases** (HIGH, EQUAL, LOW) for the connected tanks determine the delta vector.
- **Untested scenarios** (e.g., V2 with HIGH or EQUAL) may behave differently, but the provided data does not validate them. 

**Example Evidence:**
- **Trajectory H04, Step 1 (V3, EQUAL):** `[0, -1, +1, -1]` (B↓1, C↑1, D↓1).
- **Trajectory H04, Step 8 (V3, LOW):** `[0, +1, 0, 0]` (B↑1, others unchanged).

This skill is valid for the observed cases but cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Behavior Rules from Trajectory H05

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **EQUAL (A = B):** Δ = [-1, +1, 0, 0]  
     *Example:* [8,8,3,7] → [7,9,3,7] (A↓1, B↑1).
   - **HIGH (A < B):** Δ = [+1, -1, 0, +1]  
     *Example:* [7,9,3,6] → [8,8,3,7] (A↑1, B↓1, D↑1).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Δ = [0, 0, 0, -1]  
     *Example:* [7,9,3,7] → [7,9,3,6] (D↓1).

3. **Valve V3 (C-D):**
   - **LOW (C < D):** Δ = [0, +1, 0, 0]  
     *Example:* [8,8,3,7] → [8,9,3,7] (B↑1).

**Applicability:**  
These rules are derived from the observed steps in trajectory H05. They apply only to the specific comparison cases and valves tested in this instance. Other scenarios (e.g., V2 with LOW, V3 with EQUAL) are **untested** and may behave differently. 

**Unresolved Cases:**  
- **V1 with LOW (A > B):** No data provided.  
- **V2 with EQUAL (B = C):** No data provided.  
- **V3 with HIGH (C > D):** No data provided.  

**Key Observations:**  
- Valve actions affect **all four tanks** simultaneously, not just the connected ones.  
- The delta vector depends on the **comparison case** and the valve, not just the connected tanks.  
- The trajectory achieves the goal (reward=1) by applying these rules without exhausting the budget.  

This skill is valid for the given context but cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules and Observations

#### Supported Rules
1. **Valve V1 (A-B connection)**:
   - **Comparison Case: LOW (A < B)**  
     **Delta Vector**: `[+1, -1, 0, +1]`  
     *Example*: Step 4 (before `[3,11,7,4]`, after `[4,10,7,5]`). A increased by 1, B decreased by 1, D increased by 1.  
     *Note*: D's change (+1) is unexplained but consistent with this rule.

2. **Valve V2 (B-C connection)**:
   - **Comparison Case: HIGH (B > C)**  
     **Delta Vector**: `[0, 0, 0, -1]`  
     *Example*: Steps 1 and 2 (D decreased by 1 each time).  
     *Note*: B and C remain unchanged, suggesting the rule applies only to D.

3. **Valve V3 (C-D connection)**:
   - **Comparison Case: HIGH (C > D)**  
     **Delta Vector**: `[0, 0, -1, 0]`  
     *Example*: Step 5 (C decreased by 1, D unchanged).  
     *Note*: Step 3 (before `[3,11,7,4]`, after `[3,11,7,4]`) contradicts this rule, indicating an unresolved case.

#### Unresolved Cases
- **Valve V3 in HIGH Case (Step 3)**:  
  The delta vector `[0, 0, -1, 0]` would reduce C by 1, but the after state shows no change. This suggests either an error in the trajectory or an additional rule (e.g., zeroing out changes if tanks are already at minimum level).

#### Applicability
- **V1 in LOW** and **V2 in HIGH** are consistently applied.  
- **V3 in HIGH** is partially supported but requires further evidence.

#### Key Observations
- D's level is often affected by valve actions, even when not directly connected.  
- The delta vectors are fixed per valve and comparison case, but some cases (like V3 in HIGH) have conflicting data.  
- The trajectory achieves the goal within the budget, validating the rules for V1 and V2.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules from Trajectory H07

**Rules Identified:**
- **V1 (A & B):**  
  - **LOW (A < B):** `[+1, -1, 0, +1]`  
    *Example:* Step 1: `[8,9,4,9] → [9,8,4,10]` (A↑1, B↓1, D↑1).  
- **V2 (B & C):**  
  - **HIGH (B > C):** `[0, 0, 0, -1]`  
    *Example:* Steps 2–6: `[9,8,4,10] → [9,8,4,9]` (D↓1 repeatedly).  
- **V3 (C & D):**  
  - **LOW (C < D):** `[0, +1, 0, 0]`  
    *Example:* Step 4: `[9,8,4,8] → [9,9,4,8]` (B↑1).  

**Applicability:**  
- These rules apply to the specific comparison cases observed in the trajectory.  
- **Unresolved Cases:**  
  - **V1 in HIGH/EQUAL:** No data provided.  
  - **V2 in LOW/EQUAL:** No data provided.  
  - **V3 in HIGH/EQUAL:** No data provided.  

**Evidence:**  
- All steps in the trajectory align with the derived rules.  
- The reward of `1` confirms the rules are consistent with the goal state.  

**Note:** This skill is limited to the observed cases in the trajectory. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules and Observations

#### **Supported Rules**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** [0, +1, 0, 0]  
     *Example:* Step 2: A=9, B=8 → A remains, B increases by 1.
   - **EQUAL (A = B):** [-1, +1, 0, 0]  
     *Example:* Step 3: A=9, B=9 → A decreases, B increases.

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** [0, 0, 0, -1]  
     *Example:* Step 4: B=10, C=7 → D decreases by 1 (conflict with valve assignment).
   - **Unresolved:** No steps for **LOW (B < C)** or **EQUAL (B = C)**.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** [0, 0, -1, 0]  
     *Example:* Step 1: C=8, D=4 → C decreases by 1.

#### **Unresolved Cases**
- **Valve V2's HIGH case** affects **D** (not its assigned tanks B/C), contradicting the valve assignment. This may indicate a data inconsistency or unaccounted rule.
- **Valve V2's LOW/EQUAL cases** lack observed examples.

#### **Observations**
- The trajectory successfully reaches the goal with reward 1, confirming the rules for V1 and V3.
- The anomaly in V2's HIGH case (affecting D) remains unexplained but is consistent with the provided steps. Future tasks must verify if this is a systemic rule or an error.

#### **Applicability**
- **V1 and V3 rules** are fully validated by the trajectory.
- **V2 rules** are partially validated (HIGH case) but require further testing for other comparison cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**

1. **Valve V3**  
   - **EQUAL (C == D):**  
     Δ = [0, -1, +1, -1]  
     *Example:* From [4,3,5,5] → [4,2,6,4] (C↑1, D↓1, B↓1).  
   - **HIGH (C > D):**  
     Δ = [0, -1, -1, 0]  
     *Example:* From [4,1,6,5] → [4,0,5,5] (C↓1, D↑0, B↓1).  
   - **LOW (C < D):**  
     Δ = [0, +1, 0, 0]  
     *Example:* From [4,0,5,6] → [4,1,5,6] (B↑1, C/D unchanged).  

2. **Valve V2**  
   - **LOW (B < C):**  
     Δ = [0, -1, 0, +1]  
     *Example:* From [4,2,6,4] → [4,1,6,5] (B↓1, D↑1).  
     *Note:* If B reaches 0, clamped to 0 (e.g., [4,0,5,5] → [4,0,5,6]).  
   - **Untested Cases (EQUAL/HIGH):**  
     *No observed examples. Rules cannot be confirmed.*  

**Unresolved Cases:**  
- **Valve V2's EQUAL/HIGH cases:** No trajectory steps involve these comparisons.  
- **Valve V1:** Not used in the provided trajectory.  

**Observations:**  
- The delta vectors apply to all four tanks, even if not controlled by the valve.  
- Tank levels are clamped to 0 if negative.  
- The trajectory achieves the goal by alternating V2 and V3, leveraging their delta patterns to increment D (goal) while reducing B (initial).  

**Example:**  
In step 8, V2 opens with B=0 < C=5 (LOW), applying Δ [0, -1, 0, +1]. B remains 0 (clamped), D increases to 8, matching the goal.  

**Conclusion:**  
Rules for V2 (LOW) and V3 (EQUAL/HIGH/LOW) are validated. Other cases remain untested.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Change Rules Based on Comparison Cases  

**Supported Rules:**  
1. **Valve V1:**  
   - **EQUAL (A = B):** Change vector `[-1, +1, 0, 0]` (tested in step 3).  
   - **LOW (A < B):** Change vector `[+1, -1, 0, +1]` (tested in step 4).  
   - **HIGH (A > B):** Untested.  

2. **Valve V2:**  
   - **LOW (B < C):** Change vector `[0, -1, 0, +1]` (tested in step 2).  
   - **HIGH (B > C):** Untested.  
   - **EQUAL (B = C):** Untested.  

3. **Valve V3:**  
   - **HIGH (C > D):** Change vector `[0, -1, -1, 0]` (tested in step 1).  
   - **LOW (C < D):** Untested.  
   - **EQUAL (C = D):** Untested.  

**Observations:**  
- The trajectory confirms specific change vectors for certain comparison cases but does not test all combinations.  
- For example, V1's **HIGH (A > B)** and V2's **HIGH/LOW/EQUAL** cases remain untested.  
- The change vectors apply simultaneously to all four tanks, even if the valve is only connected to two.  

**Unresolved Cases:**  
- No evidence exists for valves being opened in **EQUAL** or **LOW** states for V2 or V3, or **HIGH** states for V1.  
- The rules are consistent with the given steps but cannot generalize to untested scenarios.  

**Citation:**  
Trajectory ID: `H10` (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Rule Inference from Trajectory H11

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL** (A = B): A decreases by 1, B increases by 1 (delta: [-1, +1, 0, 0]).
  - **LOW** (A < B): A increases by 1, B decreases by 1 (delta: [+1, -1, 0, 0]).
- **V2 (B-C):**
  - **LOW** (B < C): B decreases by 1 (delta: [0, -1, 0, 0]).
- **V3 (C-D):**
  - **HIGH** (C > D): C decreases by 1 (delta: [0, 0, -1, 0]).

**Unresolved Cases:**
- **V1 HIGH** (A > B): No observed example; potential delta could be [A+1, B-1, 0, 0] (reverse of LOW).
- **V2 HIGH** (B > C) and **EQUAL** (B = C): Untested.
- **V3 LOW** (C < D) and **EQUAL** (C = D): Untested.

**Observations from H11:**
- The trajectory uses V1, V3, V1, V2 in sequence, achieving partial progress but failing to reach the goal [4,5,9,4] within budget 4. The final state [5,3,8,4] indicates possible overuse of steps or incorrect valve choices.

**Note:** The rules are derived from observed cases, but untested scenarios may require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):** Delta = `[0, +1, 0, 0]`  
     *Example:* Step 5 (before `[8,4,3,3]` → after `[8,5,3,3]` confirms B increases by 1.  

2. **Valve V2 (B and C):**  
   - **EQUAL (B = C):** Delta = `[+1, -1, 0, +1]`  
     *Example:* Step 1 (before `[7,3,3,3]` → after `[8,2,3,4]` matches A+1, B-1, D+1.  
   - **HIGH (B > C):** Delta = `[0, 0, 0, -1]`  
     *Example:* Step 4 (before `[8,4,3,4]` → after `[8,4,3,3]` confirms D decreases by 1.  

3. **Valve V3 (C and D):**  
   - **LOW (C < D):** Delta = `[0, +1, 0, 0]`  
     *Example:* Steps 2 and 3 (before `[8,2,3,4]` → after `[8,3,3,4]` confirms B increases by 1.  

**Unresolved Cases**  
- **Valve V2 (LOW B < C):** No observed data.  
- **Valve V3 (HIGH C > D):** No observed data.  
- **Valve V1 (EQUAL or LOW):** No observed data.  

**Observations**  
- The trajectory failed (`reward=0`) due to insufficient budget or incorrect final state.  
- All steps applied deltas consistently with the above rules, but the final goal `[8,6,3,4]` was not achieved.  
- The rules are specific to the tested cases and cannot be generalized without further evidence.  

**Notes**  
- Deltas apply to all four tanks simultaneously, even if only two are directly affected by the valve.  
- Negative results (e.g., `D=0`) are clamped to zero.  
- Untested cases (e.g., V2 in LOW) remain possible but are not confirmed.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve V3 Rule Application (Trajectory H13)

**Supported Rules for V3:**
- **Comparison Case HIGH (C > D):**  
  Delta vector = `[0, -1, -1, 0]`  
  *Applicability:* Observed in steps where C > D (e.g., initial state [5,7,9,7] → [5,6,8,7]).  
  *Effect:* Reduces B and C by 1, leaves A and D unchanged.  

- **Comparison Case EQUAL (C = D):**  
  Delta vector = `[0, -1, +1, -1]`  
  *Applicability:* Observed in steps where C = D (e.g., [5,5,7,7] → [5,4,8,6]).  
  *Effect:* Reduces B by 1, increases C by 1, reduces D by 1.  

**Unresolved Case:**  
- **Comparison Case LOW (C < D):**  
  *Status:* No evidence in trajectory H13. The rules for this case remain untested and require further observation.  

**Key Observations:**  
- The delta vector is applied to all four tanks simultaneously, even if the valve only directly affects C and D.  
- The trajectory demonstrates consistent application of rules for HIGH and EQUAL cases, but does not cover LOW.  

**Caveats:**  
- This skill applies only to V3 and the specific comparison cases observed in H13.  
- Untested scenarios (e.g., C < D) may yield different outcomes, requiring additional data.  

**Example:**  
For a state `[A, B, C, D] = [5, 3, 6, 6]` (C = D), opening V3 would apply `[0, -1, +1, -1]`, resulting in `[5, 2, 7, 5]`.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**  
  - **HIGH (A > B):** Δ = [0, +1, 0, 0]  
    *Example:* Trajectory step 3: Before [7,2,4,10] → After [7,3,4,10] (B increased by 1).  
  - **EQUAL (A = B):** No observed case.  
  - **LOW (A < B):** No observed case.  

- **V2 (B & C):**  
  - **EQUAL (B = C):** Δ = [1, -1, 0, +1]  
    *Example:* Trajectory step 1: Before [6,4,4,8] → After [7,3,4,9] (A +1, B -1, D +1).  
  - **LOW (B < C):** Δ = [0, -1, 0, +1]  
    *Example:* Trajectory step 2: Before [7,3,4,9] → After [7,2,4,10] (B -1, D +1).  
  - **HIGH (B > C):** Δ = [0, 0, 0, -1]  
    *Example:* Trajectory step 6: Before [7,5,4,10] → After [7,5,4,9] (D -1).  

**Unresolved Cases:**  
- **V1:** No data for EQUAL or LOW comparisons.  
- **V2:** No data for EQUAL comparisons beyond the first step.  
- **V3:** No observations in this trajectory.  

**Key Observations:**  
- Valve actions affect **all four tanks** simultaneously, not just connected ones.  
- Delta vectors depend on the **comparison case** (HIGH/EQUAL/LOW) between connected tanks.  
- The **budget** (7 steps) was exhausted, but individual steps (e.g., V2's EQUAL case) were valid.  

**Evidence Rules Out:**  
- V2’s EQUAL case cannot have Δ = [0, -1, 0, +1] (as seen in step 1).  
- V1’s HIGH case is confirmed, but other cases remain untested.  

This skill applies to trajectories where valve actions and comparisons align with the observed rules. Unseen cases (e.g., V1’s EQUAL) may behave differently.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Delta Rules for HIGH Comparisons  
**Applicability:**  
- **Valve V1 (A-B):** When **B > A** (HIGH), apply delta `[+1, -1, 0, 0]`.  
- **Valve V2 (B-C):** When **B > C** (HIGH), apply delta `[0, 0, 0, -1]`.  

**Evidence from Trajectory H15:**  
- **V1 HIGH:** Observed in step 2 (before `[7,10,6,8]` → after `[8,9,6,8]`), confirming `A+1, B-1, C/D 0`.  
- **V2 HIGH:** Observed in steps 1, 3–8 (e.g., before `[7,10,6,8]` → after `[7,10,6,7]`), confirming `D-1` for B > C.  

**Unresolved Cases:**  
- **V1 EQUAL/LOW:** No data from trajectory.  
- **V2 EQUAL/LOW:** No data from trajectory.  
- **V3 (C-D):** Not used in this instance.  

**Note:** The observed rules are consistent with the trajectory's steps. Other cases remain untested and could vary based on hidden rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **Valve V3 (C-D connection):**  
  - **HIGH** (C > D): Delta = [0, -1, -1, 0].  
    *Example:* Trajectory H16, step 1: [7,7,9,5] → [7,6,8,5].  
- **Valve V2 (B-C connection):**  
  - **LOW** (B < C): Delta = [0, -1, 0, +1].  
    *Example:* Trajectory H16, step 2: [7,6,8,5] → [7,5,8,6].  

**Unresolved Cases:**  
- **V3** for **EQUAL** (C = D) or **LOW** (C < D) comparisons.  
- **V2** for **HIGH** (B > C) or **EQUAL** (B = C) comparisons.  

**Applicability:**  
These rules apply only to the specified comparison cases observed in the trajectory. Other cases remain untested and cannot be inferred from the given evidence.  

**Note:** The trajectory's reward (0) indicates the goal was not achieved, but this does not affect the validity of the derived rules for the observed cases.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
1. **V1 (A and B):**
   - **LOW (A < B):** `[+1, -1, 0, 0]` (A increases by 1, B decreases by 1).
   - **EQUAL (A == B):** `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).
   - **HIGH (A > B):** Untested (no observed case).

2. **V2 (B and C):**
   - **HIGH (B > C):** `[0, 0, -1, 0]` (C decreases by 1).
   - **EQUAL (B == C):** Untested.
   - **LOW (B < C):** Untested.

3. **V3 (C and D):**
   - **LOW (C < D):** `[0, +1, 0, 0]` (B increases by 1).
   - **EQUAL (C == D):** Untested.
   - **HIGH (C > D):** Untested.

**Observations from Trajectory H17:**
- **V3 (C < D):** In steps 1 and 3, opening V3 when C < D caused B to increase by 1, while other tanks remained unchanged. This suggests the delta vector `[0, +1, 0, 0]` is applied, even though V3 is assigned to C and D. This discrepancy implies either an error in valve assignments or an unexplained rule affecting B.
- **V2 (B > C):** In step 2, opening V2 when B > C caused C to decrease by 1, matching the rule `[0, 0, -1, 0]`.
- **V1 (A < B):** In step 4, opening V1 when A < B caused A to increase and B to decrease, aligning with `[+1, -1, 0, 0]`.
- **V1 (A == B):** In step 5, opening V1 when A == B caused A to decrease and B to increase, matching `[-1, +1, 0, 0]`.

**Unresolved Cases:**
- **V3 (C == D or C > D):** No evidence to determine deltas for these cases.
- **V2 (B == C or B < C):** No evidence to determine deltas for these cases.
- **V1 (A > B):** No evidence to determine delta for this case.

**Conclusion:**  
The observed rules apply to the tested cases, but untested scenarios (e.g., V3's HIGH or EQUAL comparisons) remain unresolved. The anomaly in V3's effect on B suggests potential inconsistencies in the problem setup or unaccounted rules. Future tasks should validate these rules with additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Rule Inference from Trajectory

#### **Supported Rules**
1. **Valve V1 (A & B):**
   - **HIGH (A > B):** Increases B by 1.  
     *Example:* Trajectory step 6: [8,4,3,0] → [8,5,3,0] (B increases by 1).  
   - **EQUAL/LOW:** Not tested in this trajectory.

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** Decreases D by 1.  
     *Examples:* Steps 1, 3, 5: D decreases from 2 → 1, 1 → 0, 0 → 0.  
   - **EQUAL/LOW:** Not tested in this trajectory.

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** Decreases B and C by 1.  
     *Examples:* Steps 2, 4: B and C decrease from 6→5, 5→4.  
   - **EQUAL/LOW:** Not tested in this trajectory.

#### **Unresolved Cases**
- **Other comparison cases (EQUAL/LOW)** for all valves remain untested.  
  - For example, V2's EQUAL or LOW cases (B = C or B < C) are not observed in this trajectory.  
  - Similarly, V1 and V3's EQUAL/LOW rules are not established.  

#### **Observations**
- The trajectory confirms that **HIGH cases** for V1, V2, and V3 follow specific delta patterns.  
- **Deltas are applied to all four tanks** (even non-connected ones) based on the valve and comparison case.  
- **Negative values are clamped to zero** (e.g., D = 0 after decrement).  

#### **Limitations**
- This skill applies only to the observed HIGH cases. Other cases require additional data.  
- The delta vectors for non-HIGH cases are **not ruled out**, but their rules cannot be confirmed here.  

**Citation:** Trajectory `H18` provides evidence for HIGH-case rules but leaves EQUAL/LOW cases untested.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Delta Inference from Trajectory H19

**Supported Rules:**
1. **V2 (B and C):**
   - **LOW (B < C):** Delta vector `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).
   - **HIGH (B > C):** Unresolved (no examples in trajectory).
   - **EQUAL (B = C):** Unresolved (no examples in trajectory).

2. **V3 (C and D):**
   - **HIGH (C > D):** Delta vector `[0, 0, -1, 0]` (C decreases by 1, D unchanged).
   - **EQUAL (C = D):** Delta vector `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).
   - **LOW (C < D):** Unresolved (no examples in trajectory).

3. **V1 (A and B):**
   - **HIGH (A > B):** Delta vector `[0, +1, 0, 0]` (B increases by 1, A unchanged).
   - **LOW (A < B):** Unresolved (no examples in trajectory).
   - **EQUAL (A = B):** Unresolved (no examples in trajectory).

**Observations:**
- The trajectory confirms rules for **V2 (LOW)**, **V3 (HIGH, EQUAL)**, and **V1 (HIGH)**.
- **Untested cases** include V2 (HIGH/EQUAL), V3 (LOW), and all V1 cases except HIGH.
- The reward of 0 indicates the goal was not achieved, but the rules derived are consistent with the observed steps.

**Unresolved Cases:**
- **V2 (HIGH/EQUAL):** No data to infer deltas.
- **V3 (LOW):** No data to infer deltas.
- **V1 (LOW/EQUAL):** No data to infer deltas.

This skill applies to the specific trajectory and rules derived from it. Generalization to other scenarios requires additional data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
1. **Valve V1** (connects A and B):
   - **HIGH** (A > B): Apply delta `[0, +1, 0, 0]` (B increases by 1).
   - **EQUAL** (A == B): Apply delta `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).
   - **LOW** (A < B): Apply delta `[1, -1, 0, 1]` (A increases by 1, B decreases by 1, D increases by 1).

2. **Valve V2** (connects B and C):
   - **EQUAL** (B == C): Apply delta `[1, -1, 0, 1]` (A increases by 1, B decreases by 1, D increases by 1).
   - **LOW** (B < C): Apply delta `[0, -1, 0, 1]` (B decreases by 1, D increases by 1).

3. **Valve V3** (connects C and D):
   - **LOW** (C < D): Apply delta `[0, +1, 0, 0]` (B increases by 1).

**Applicability:**
- Rules are derived from observed steps in trajectory **H20**. For example, V1's HIGH case was validated in steps 3–4 and 6–7, while V2's EQUAL case was confirmed in step 1.
- Unresolved cases (e.g., V2's HIGH, V3's HIGH/EQUAL) lack evidence in this trajectory and cannot be generalized.

**Unresolved Cases:**
- **V2's HIGH** (B > C): No data exists in the provided steps to infer a delta.
- **V3's HIGH** (C > D) and **EQUAL** (C == D): No observations to determine deltas.

**Key Observations:**
- The delta for a valve depends on the comparison of its connected tanks and is applied to all four tanks simultaneously.
- The trajectory's reward of 0 indicates the budget was exhausted, but individual steps (e.g., step 3) show valid rule applications.
</trajectory_skill>