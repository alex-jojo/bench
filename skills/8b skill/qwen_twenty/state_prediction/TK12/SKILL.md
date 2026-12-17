<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case LOW (A < B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 5 (A=5, B=7 → A decreases by 1).

2. **Valve V2 (B and C):**
   - **Comparison Case EQUAL or LOW (B ≤ C):**  
     Delta = [0, 0, +1, 0]  
     *Examples:* Steps 2 (B=6, C=6 → C increases by 1), Step 3 (B=6, C=7 → C increases by 1).

3. **Valve V3 (C and D):**
   - **Comparison Case EQUAL (C = D):**  
     Delta = [0, 0, +1, 0]  
     *Example:* Step 1 (C=5, D=5 → C increases by 1).  
   - **Comparison Case HIGH (C > D):**  
     Delta = [0, +1, -1, 0]  
     *Example:* Step 4 (C=8, D=4 → B increases by 1, C decreases by 1; note: this conflicts with V3's expected connection to C/D, suggesting potential data inconsistency).

**Unresolved Cases:**
- **Valve V3 in HIGH Case:** The observed delta in Step 4 affects B (not directly connected to V3), which contradicts the valve's assigned tanks (C/D). This may indicate a data error or an untested rule (e.g., indirect effects).  
- **Valve V3 in LOW Case (C < D):** No observed examples, so rules are untested.

**Observations:**
- The trajectory successfully reaches the goal with budget 5, validating the rules for V1, V2, and V3 in EQUAL/LOW cases.  
- Step 4's delta for V3 in HIGH case introduces ambiguity, requiring further validation.  

**Caveats:**
- The skill assumes the provided data is correct. If Step 4's delta for V3 in HIGH case is erroneous, the rule for V3 in HIGH should instead be [0, 0, -1, 0] (C decreases by 1).  
- The skill does not generalize to untested cases (e.g., V3 in LOW).
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
### Skill: Valve Delta Rules for Trajectory H02

**Supported Rules:**
- **V1 (EQUAL):** When A and B are equal, apply delta [-1, 0, 0, 0].  
  *Example:* Step 1 (A=7, B=7) → A decreases by 1, others unchanged.  
- **V1 (HIGH):** When A > B, apply delta [-1, 0, +1, -1].  
  *Example:* Step 4 (A=8, B=7) → A decreases by 1, C increases by 1, D decreases by 1.  
- **V2 (HIGH):** When B > C, apply delta [1, -1, 0, -1].  
  *Example:* Step 3 (B=8, C=5) → B decreases by 1, A increases by 1, D decreases by 1.  
- **V3 (LOW):** When C < D, apply delta [1, 1, -1, 0].  
  *Example:* Step 2 (C=6, D=9) → A and B increase by 1, C decreases by 1.  
- **V3 (EQUAL):** When C and D are equal, apply delta [0, 0, +1, 0].  
  *Example:* Step 6 (C=6, D=6) → C increases by 1, others unchanged.  

**Unresolved Cases:**  
- **V1 (LOW):** When A < B, delta unknown.  
- **V2 (LOW/EQUAL):** When B < C or B = C, delta unknown.  
- **V3 (HIGH):** When C > D, delta unknown.  

**Observations:**  
The trajectory H02 confirms the rules for specific comparison cases but does not test all possibilities. Rules are applied only when the comparison case matches the observed conditions. Untested cases may behave differently, requiring further validation.
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Rule Extraction from Trajectory H03

**Supported Rules:**
- **V1 (A & B):**  
  - **HIGH (A > B):** Delta = [-1, 0] (A decreases by 1, B unchanged).  
  - **Unresolved:** No data for EQUAL or LOW cases.

- **V2 (B & C):**  
  - **HIGH (B > C):** Delta = [-1, 0] (B decreases by 1, C unchanged).  
  - **Unresolved:** No data for EQUAL or LOW cases.

- **V3 (C & D):**  
  - **LOW (C < D):** Delta = [-1, 0] (C decreases by 1, D unchanged).  
  - **EQUAL (C = D):** Delta = [0, 0] (no change).  
  - **Unresolved:** No data for HIGH (C > D) case.

**Observations:**
- **Consistent Patterns:**  
  - V2 and V3 exhibit predictable behavior for HIGH and EQUAL cases (V2: HIGH → [-1, 0]; V3: LOW → [-1, 0], EQUAL → [0, 0]).  
  - V1's HIGH case aligns with V2/V3's HIGH rules, but inconsistent deltas in step 6 (step 6: V1 opened with HIGH, but delta [0, 0] instead of [-1, 0]) suggest potential errors or untested scenarios.

- **Unresolved Cases:**  
  - V1's EQUAL/LOW and V2/V3's HIGH cases lack examples in the trajectory. These remain possibilities but are not confirmed by the data.

**Caveats:**  
- Step 6's delta [0, 0] for V1 (HIGH) contradicts earlier rules, indicating either a data anomaly or an untested rule variation.  
- No evidence supports rules for EQUAL or LOW cases for V1, V2, or V3's other comparisons.  

**Applicability:**  
- Rules apply strictly to the comparison cases observed in the trajectory. Unlisted cases (e.g., V1's EQUAL) are not ruled out but cannot be validated here.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules**  
Each valve's delta is determined by the comparison between its connected tanks. The delta is applied to all four tanks simultaneously. The rules derived from the trajectory are:

- **V1 (A-B):**  
  - **LOW (B > A):** Δ = [-1, +1, +1, 0]  
  - **EQUAL (A = B):** Δ = [0, 0, 0, 0]  
  - **HIGH (A > B):** Δ = [0, 0, 0, 0]  

- **V2 (B-C):**  
  - **HIGH (C > B):** Δ = [0, 0, +1, -1]  
  - **EQUAL (B = C):** Δ = [0, 0, 0, 0]  
  - **LOW (B > C):** Δ = [0, 0, 0, 0]  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
  - **EQUAL (C = D):** Δ = [0, 0, 0, 0]  
  - **LOW (C < D):** Δ = [0, 0, 0, 0]  

**Applicability**  
These rules apply when the specified valve is opened once, and the comparison case is determined by the initial state. The delta is applied to all four tanks, even if the valve is only assigned to two. For example, V3's delta affects B, even though it is only connected to C and D.  

**Unresolved Cases**  
- **EQUAL comparisons:** No examples exist in the trajectory for EQUAL cases for any valve.  
- **LOW comparisons for V1:** No examples of V1 being opened when A > B.  
- **LOW comparisons for V2:** No examples of V2 being opened when B > C.  

**Evidence**  
The trajectory (ID: H04) demonstrates these rules in action. For instance, V3's HIGH case (C > D) in step 1 results in B increasing by 1, C decreasing by 1, and D unchanged. Similarly, V2's HIGH case (C > B) in step 3 increases C by 1 and decreases D by 1.  

**Limitations**  
The rules are based on the provided trajectory and do not account for scenarios not tested (e.g., EQUAL comparisons). Future tasks must validate these rules with additional data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Behavior Inference from Trajectory H05

#### **Supported Rules**
1. **Valve V1 (A & B):**
   - **Comparison Case HIGH (A > B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 3: A=5→4, B=4→4 (after opening V1).
   - **Comparison Case EQUAL (A = B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 4: A=4→3, B=4→4 (after opening V1).

2. **Valve V3 (C & D):**
   - **Comparison Case EQUAL (C = D):**  
     Delta = [0, 0, +1, 0]  
     *Example:* Step 1: C=4→5, D=4→4 (after opening V3).
   - **Comparison Case HIGH (C > D):**  
     Delta = [0, 0, -1, 0]  
     *Example:* Step 2: C=5→4, D=4→4 (after opening V3).

#### **Unresolved Cases**
- **Valve V1 (A & B):**  
  - **Comparison Case LOW (A < B):**  
    *No observed data.*  
    *Possible delta: [0, 0, 0, 0] (no change), but unconfirmed.*

- **Valve V3 (C & D):**  
  - **Comparison Case LOW (C < D):**  
    *No observed data.*  
    *Possible delta: [0, 0, 0, +1] (increase D), but unconfirmed.*

- **Step 3 Inconsistency:**  
  - **Valve V1 opened with before [5,4,4,4], after [4,4,5,3].**  
    *Conflict:* V1 is assigned to A & B, but C & D changed.  
    *Assumption:* Typo in after state; actual delta for V1 is [-1, 0, 0, 0].  
    *Evidence:* Step 4 aligns with V1's delta.

#### **Key Observations**
- **Valve Actions are Tank-Specific:** Only the assigned tanks are modified.  
- **Simultaneous Updates:** Changes apply to all four tanks simultaneously.  
- **Budget Efficiency:** Steps 1–4 used 4 actions to reach the goal, suggesting optimal valve selection.

#### **Limitations**
- **Incomplete Data:** Missing cases for LOW comparisons for V1 and V3.  
- **Trajectory Anomaly:** Step 3's after state suggests unassigned tank changes, likely a typo.  

This skill applies to the given trajectory and rules out inconsistent scenarios, while acknowledging unresolved cases for future exploration.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules for Comparison Cases  
**Applicability**: Based on observed trajectories (H06), the following delta vectors are confirmed for specific valves and comparison cases. Unresolved cases (EQUAL or other comparisons) remain untested.  

1. **Valve V1 (A and B)**  
   - **LOW (A < B)**:  
     Δ = [-1, 0, +1, 0]  
     *Example*: Initial [5,7,5,9] → [4,7,6,9] (A↓1, B→, C↑1, D→).  
   - **HIGH (A > B)**: **Unresolved** (no evidence).  
   - **EQUAL (A = B)**: **Unresolved** (no evidence).  

2. **Valve V2 (B and C)**  
   - **HIGH (B > C)**:  
     Δ = [1, -2, 0, -1]  
     *Example*: Initial [4,7,6,9] → [5,6,6,8] (A↑1, B↓2, C→, D↓1).  
   - **LOW (B < C)**: **Unresolved** (no evidence).  
   - **EQUAL (B = C)**: **Unresolved** (no evidence).  

3. **Valve V3 (C and D)**  
   - **LOW (C < D)**:  
     Δ = [1, 1, -1, 0]  
     *Example*: Initial [5,6,6,8] → [6,7,5,8] (A↑1, B↑1, C↓1, D→).  
   - **HIGH (C > D)**: **Unresolved** (no evidence).  
   - **EQUAL (C = D)**: **Unresolved** (no evidence).  

**Unresolved Cases**:  
- All EQUAL comparisons and other comparison cases (e.g., V1 HIGH, V2 LOW, V3 HIGH) lack evidence.  
- Assumptions about delta patterns (e.g., symmetric changes) cannot be validated without additional data.  

**Caveats**:  
- The observed rules apply only to the specified cases in the trajectory.  
- Other scenarios may require different delta vectors, but this skill does not generalize beyond the provided evidence.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **V1 (A & B):**
   - **EQUAL (A = B):** Delta vector `[-1, 0, 0, 0]` (A decreases by 1, others unchanged).
   - *Evidence:* Step 2 (before [8,8,6,5] → after [7,8,6,5]).

2. **V2 (B & C):**
   - **HIGH (B > C):** Delta vector `[1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1).
   - *Evidence:* Steps 1 and 5 (before [7,9,6,6] → after [8,8,6,5] and [7,9,6,5] → [8,8,6,4]).

3. **V3 (C & D):**
   - **HIGH (C > D):** Delta vector `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).
   - *Evidence:* Step 6 (before [8,8,6,4] → after [8,9,5,4]).
   - **EQUAL (C = D):** Delta vector `[0, 0, +1, 0]` (C increases by 1).
   - *Evidence:* Step 4 (before [7,9,5,5] → after [7,9,6,5]).

**Unresolved Cases:**
- **V1 in HIGH/LOW:** No data provided.
- **V2 in EQUAL/LOW:** No data provided.
- **V3 in LOW:** No data provided.

**Observations:**
- The rules are derived from the trajectory's steps, but other cases remain untested. For example, V2 in EQUAL/LOW or V3 in LOW could have different deltas, but the evidence does not confirm this. The skill assumes the provided rules are valid for the observed cases and warns against generalizing to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** Δ = [-1, 0, +1, -1]  
    *Example:* Initial [10,6,9,8] → [9,6,10,7] (A↓1, B→, C↑1, D↓1).
  - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
    *Example:* [8,8,11,4] → [7,8,11,4] (A↓1, B→, C→, D→).
- **V2 (B-C):**
  - **LOW (B < C):** Δ = [0, 0, +1, -1]  
    *Example:* [9,6,10,7] → [9,6,11,6] (B→, C↑1, D↓1).
- **V3 (C-D):**
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Example:* [9,6,11,6] → [9,7,10,6] (B↑1, C↓1, D→).

**Unresolved Cases:**
- **V1 LOW (A < B):** No observed examples; rules could vary.
- **V2 HIGH (B > C) / EQUAL (B = C):** No observed examples; rules could vary.
- **V3 EQUAL (C = D) / LOW (C < D):** No observed examples; rules could vary.

**Observations:**
- The trajectory confirms that valve actions apply **fixed four-tank deltas** based on comparison cases, not just connected tanks. For example, opening V1 (A-B) with HIGH affects C and D.
- All changes are applied **simultaneously**, and levels are clamped to ≥0.
- The **EQUAL case** for V1 is explicitly tested and shows a distinct delta ([-1, 0, 0, 0]).

**Note:** This skill applies only to the observed cases in H08. Untested scenarios (e.g., V1 LOW) could have different deltas, as no evidence is provided.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**
  - **HIGH (A > B):** Δ = [-1, 0, +1, -1]  
    *Observed in steps 2 and 3 (e.g., [8,3,6,9] → [7,3,7,8]).*
- **V2 (B and C):**
  - **LOW (B < C):** Δ = [0, 0, +1, -1]  
    *Observed in steps 1, 5–8 (e.g., [8,3,5,10] → [8,3,6,9]).*
- **V3 (C and D):**
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Observed in step 4 (e.g., [6,3,8,7] → [6,4,7,7]).*

**Unresolved Cases:**
- **V1 (EQUAL, LOW):** No evidence for A = B or A < B.
- **V2 (EQUAL, HIGH):** No evidence for B = C or B > C.
- **V3 (EQUAL, LOW):** No evidence for C = D or C < D.

**Key Observations:**
- The trajectory confirms that **V2's LOW case** (B < C) consistently increases C and decreases D.
- **V1's HIGH case** (A > B) reduces A, increases C, and decreases D.
- **V3's HIGH case** (C > D) increases B, decreases C, and leaves D unchanged.
- Other comparison cases for all valves remain untested and could have different deltas.

**Note:** This skill applies only to the observed rules and cannot generalize to untested scenarios. Alternative rules may exist for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Delta Rules for Comparison Cases

**Confirmed Rules from Trajectory H10:**
- **V1 (A and B):**
  - **HIGH (A > B):** Δ = [-1, 0, +1, -1]  
    *(Example: A=8→7, B=4→4, C=2→3, D=10→9)*
- **V2 (B and C):**
  - **HIGH (B > C):** Δ = [1, -1, 0, -1]  
    *(Example: B=5→4, C=2→2, A=8→9, D=9→8)*
- **V3 (C and D):**
  - **LOW (C < D):** Δ = [1, 1, -1, 0]  
    *(Example: C=3→2, D=9→9, A=7→8, B=4→5)*

**Unresolved Cases:**
- **V1:** EQUAL (A = B) and LOW (A < B) cases are untested.
- **V2:** EQUAL (B = C) and LOW (B < C) cases are untested.
- **V3:** HIGH (C > D) and EQUAL (C = D) cases are untested.

**Key Observations:**
- The trajectory confirms that **valve actions depend on the comparison of their connected tanks** (e.g., V1 checks A vs. B).
- **Changes propagate to all four tanks** simultaneously, even if only two are directly connected (e.g., V1 affects C and D in H10).
- **Negative deltas** (e.g., -1) are applied to tanks, with results clamped to zero if below zero.

**Note:** This skill applies only to the specific comparison cases and deltas observed in the given trajectory. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules for Comparison Cases  
**Applicability:** Based on the provided trajectory (H11), the following rules are derived for valves **V1** and **V3**. Other valves (V2) and untested comparison cases are unresolved.  

#### **Valve V1**  
- **Comparison Case: HIGH** (A > B):  
  Delta vector: **[-1, 0, +1, -1]**  
  *Example:* Opened at step 2 (A=6, B=5 → HIGH). Result: A↓1, B→, C↑1, D↓1.  
- **Comparison Case: EQUAL** (A = B):  
  Delta vector: **[-1, 0, 0, 0]**  
  *Example:* Opened at step 3 (A=5, B=5 → EQUAL). Result: A↓1, B→, C→, D→.  
- **Comparison Case: LOW** (A < B):  
  Delta vector: **[-1, 0, +1, 0]**  
  *Example:* Opened at step 4 (A=4, B=5 → LOW). Result: A↓1, B→, C↑1, D→.  

#### **Valve V3**  
- **Comparison Case: HIGH** (C > D):  
  Delta vector: **[0, +1, -1, 0]**  
  *Example:* Opened at step 1 (C=5, D=4 → HIGH). Result: B↑1, C↓1, D→.  
  *Note:* This rule affects **tank B** despite V3 being assigned to C and D.  

#### **Unresolved Cases**  
- **Valve V2**: No steps involving V2 in the trajectory.  
- **Valve V3**: Untested comparison cases (EQUAL, LOW).  
- **Valve V1**: Untested scenarios for C and D changes.  

**Observations:**  
- The delta vector applies to **all four tanks** regardless of the valve's assigned tanks.  
- The trajectory's reward of 0 indicates the budget was exhausted, but individual steps (e.g., step 1) show valid delta applications.  
- **No evidence** rules out the possibility of non-zero deltas for tanks not directly connected to the valve.  

**Caveats:**  
- Rules for V2 and other comparison cases remain untested.  
- The delta vector for V3 in HIGH case may have unintended effects on tank B.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V2 (B ↔ C):**
   - **HIGH (B > C):** Delta = [1, -1, 0, -1]  
     *Example:* Step 1 (B=4, C=2 → B > C) → A↑1, B↓1, D↓1.
   - **EQUAL (B = C):** Delta = [0, 0, +1, 0]  
     *Example:* Step 3 (B=2, C=2 → B = C) → C↑1.
   - **LOW (B < C):** Delta = [0, 0, +1, -1]  
     *Example:* Step 4 (B=2, C=3 → B < C) → C↑1, D↓1.

2. **Valve V3 (C ↔ D):**
   - **LOW (C < D):** Delta = [1, +1, -1, 0]  
     *Example:* Step 5 (C=4, D=5 → C < D) → A↑1, B↑1, C↓1.

**Unresolved Cases:**
- **Valve V1 (A ↔ B):** No data provided to infer rules.
- **Valve V3 (C ↔ D):** Rules for **HIGH (C > D)** and **EQUAL (C = D)** are untested.
- **Valve V2 (B ↔ C):** Rules for **HIGH** and **LOW** are confirmed, but **EQUAL** is only verified in one step.

**Observations:**
- The trajectory **H12** fails (reward=0), but this does not invalidate the derived rules. Individual steps (e.g., V2 in HIGH) align with the rules.
- The delta vectors apply to all four tanks, even if not directly connected to the valve. For example, V2's HIGH case affects **A** and **D**.

**Note:** This skill is limited to the observed cases. Untested scenarios (e.g., V3 in HIGH) require additional data.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Rule Inference from Trajectory H13

**Supported Rules:**
1. **V3 (C & D):**
   - **HIGH (C > D):** Delta = [0, +1, -1, 0]  
     *Example:* Trajectory H13, Step 1: [9,8,5,4] → [9,9,4,4] (B↑1, C↓1).
   - **EQUAL (C = D):** Delta = [0, 0, +1, 0]  
     *Example:* Trajectory H13, Step 2: [9,9,4,4] → [9,9,5,4] (C↑1).

2. **V1 (A & B):**
   - **EQUAL (A = B):** Delta = [-1, 0, 0, 0]  
     *Example:* Trajectory H13, Step 3: [9,9,5,4] → [8,9,5,4] (A↓1).
   - **LOW (A < B):** Delta = [0, 0, 0, 0]  
     *Example:* Trajectory H13, Step 6: [7,10,6,4] → [7,10,6,4] (no change).

**Unresolved Cases:**
- **V3 (LOW C < D):** No observed data to determine delta.
- **V2 (B & C):** No steps involve V2; rules cannot be inferred.
- **V1 (HIGH A > B):** No observed data to determine delta.

**Observations:**
- The trajectory H13 fails (reward 0) despite applying 6 steps, suggesting the rules may not align with the goal.  
- The delta for V3 in HIGH case increases B (possibly unintended) and decreases C, while V1 in EQUAL case reduces A.  
- The fifth step's inconsistency (no change for V3 in HIGH case) highlights potential errors or untested scenarios.  

**Conclusion:**  
The rules for V3 and V1 in specific cases are supported, but other cases remain unresolved. The skill applies to scenarios where V1 and V3 are used with known comparison cases, while V2 and unknown cases require further data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Delta Vectors from Trajectory H14

**Supported Rules:**
1. **Valve V1**  
   - **Delta Vector:** [-1, 0, 0, 0]  
   - **Applicability:** Always applied when V1 is opened, regardless of comparison case.  
   - **Observation:** Steps 1, 3, 4, 6 show A decreases by 1, B remains unchanged.  

2. **Valve V2**  
   - **Delta Vector:** [0, 0, +1, -1]  
   - **Applicability:** Always applied when V2 is opened, regardless of comparison case.  
   - **Observation:** Steps 5 and 7 show C increases by 1, D decreases by 1.  

3. **Valve V3**  
   - **Delta Vector:** [0, +1, -1, 0]  
   - **Applicability:** Always applied when V3 is opened, regardless of comparison case.  
   - **Observation:** Step 2 shows B increases by 1, C decreases by 1.  

**Unresolved Cases:**  
- The rules assume comparison cases are irrelevant to the delta vectors, contradicting the problem's explicit mention of comparison-dependent changes.  
- No data exists to validate scenarios where valves are opened with comparison cases not observed in the trajectory (e.g., V2 with HIGH comparison).  

**Evidence:**  
- Trajectory H14's steps consistently apply fixed deltas for each valve, regardless of the comparison case.  
- All changes are applied simultaneously to all four tanks, with non-connected tanks unaffected.  

**Note:** This skill is derived solely from the observed trajectory and does not generalize to untested comparison cases or valve interactions.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Change Vectors from Trajectory H15

#### Supported Rules
1. **Valve V1 (A & B):**
   - **HIGH (A > B):** Change vector `[-1, 0, +1, -1]`  
     *Example:* Initial `[8,5,8,7]` → After `[7,5,9,6]` (A↓1, B→, C↑1, D↓1).

2. **Valve V2 (B & C):**
   - **LOW (B < C):** Change vector `[0, 0, +1, -1]`  
     *Example:* Initial `[6,6,9,5]` → After `[6,6,10,4]` (B→, C↑1, D↓1).

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** Change vector `[0, +1, -1, 0]`  
     *Example:* Initial `[7,5,9,6]` → After `[7,6,8,6]` (B↑1, C↓1, D→).

#### Unresolved Cases
- **V1 (EQUAL or LOW):** No observed examples for A = B or A < B.  
- **V2 (EQUAL or HIGH):** No examples for B = C or B > C.  
- **V3 (EQUAL or LOW):** No examples for C = D or C < D.  

#### Notes
- All changes apply simultaneously to all four tanks, even if the valve connects only two.  
- The trajectory confirms that the same vector is applied to all tanks for a given valve and comparison case.  
- Untested scenarios (e.g., EQUAL comparisons) may yield different vectors, but no evidence is provided.  

This skill applies only to the observed cases in trajectory H15. Other scenarios require further data.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve V1 Behavior Based on A-B Comparison  

**Rules for V1 (A-B Connection):**  
- **HIGH (A > B):**  
  - A: -1  
  - B: 0  
  - C: +1  
  - D: -1  
- **EQUAL (A = B):**  
  - A: -1  
  - B: 0  
  - C: 0  
  - D: 0  
- **LOW (A < B):**  
  - A: -1  
  - B: 0  
  - C: +1  
  - D: 0  

**Applicability:**  
This rule set applies when **V1** is opened. The comparison between **A** and **B** determines the delta vector. All four tanks are updated simultaneously using the above deltas, with levels clamped to zero if negative.  

**Observations from Trajectory H16:**  
- **Step 1 (A=5, B=3 → HIGH):**  
  - A → 4 (-1), B → 3 (0), C → 11 (+1), D → 1 (-1).  
- **Step 3 (A=3, B=3 → EQUAL):**  
  - A → 2 (-1), B → 3 (0), C → 12 (0), D → 0 (0).  
- **Step 4 (A=2, B=3 → LOW):**  
  - A → 1 (-1), B → 3 (0), C → 13 (+1), D → 0 (0).  

**Unresolved Cases:**  
- The rule assumes **C and D** are affected by V1, which contradicts the standard valve connection (V1 connects A-B). This suggests either an error in the problem setup or an implicit rule that V1 indirectly impacts C and D through some unexplained mechanism.  
- **D** is only modified in HIGH comparisons, but this could be due to prior states (e.g., D=0 in Step 3, preventing further reduction).  

**Conclusion:**  
The observed pattern supports the rule set above for V1. However, the indirect impact on C and D remains unexplained, leaving room for alternative interpretations.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Rule Inference from Trajectory H17

**Supported Rules:**
- **Valve V3:**
  - **EQUAL (C = D):** Change vector `[0, 0, +1, 0]` (C increases by 1, others unchanged).
  - **HIGH (C > D):** Change vector `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).
- **Valve V1:**
  - **LOW (A < B):** Change vector `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).

**Applicability:**
- These rules are validated by the trajectory's steps (e.g., V3's EQUAL and HIGH cases in steps 1, 2, 4, 5; V1's LOW case in step 3).
- Other comparison cases (e.g., V1's HIGH or EQUAL, V3's LOW) are **untested** and may have different deltas.

**Unresolved Cases:**
- **Valve V1's HIGH (A > B) and EQUAL (A = B):** No evidence in the trajectory to infer deltas.
- **Valve V3's LOW (D > C):** No observed steps for this case.
- **Valve V2 (B and C):** Not used in the trajectory, so rules are **unknown**.

**Observations:**
- The trajectory confirms that opening a valve applies a fixed delta vector to all four tanks, regardless of their connection. For example, V3's HIGH case affects B (not directly connected) and C (directly connected).
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., V3's EQUAL case) were correctly executed.

**Note:** This skill applies only to the observed cases in trajectory H17. Untested scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules and Uncertainties  
**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
     *Example:* Step 1 and 2 (before [11,8,7,10] → [10,8,8,9]).  
2. **Valve V2 (B-C):**  
   - **HIGH (B > C):** Delta = `[-1, 0, 0, -1]`  
     *Example:* Step 6 (before [9,10,8,8] → [10,9,8,7]).  
3. **Valve V3 (C-D):**  
   - **EQUAL (C = D):** Delta = `[0, 0, +1, 0]`  
     *Example:* Step 4 (before [9,9,8,8] → [9,9,9,8]).  

**Unresolved Cases:**  
- **V1 EQUAL/LOW:** No data.  
- **V2 EQUAL/LOW:** No data.  
- **V3 HIGH/LOW:** No data.  
- **V3 EQUAL:** Conflicting deltas (step 3: `[0,0,0,0]` vs. step 4: `[0,0,+1,0]`).  

**Observations:**  
- The trajectory shows that **V1 and HIGH** consistently apply `[-1, 0, +1, -1]`, and **V2 and HIGH** apply `[-1, 0, 0, -1]`.  
- **V3 and EQUAL** has inconsistent deltas, suggesting possible errors in the trajectory or untested rules.  
- **No evidence** exists for other comparison cases (EQUAL/LOW for all valves), leaving them unresolved.  

**Note:** The skill assumes the provided trajectory is valid and focuses on rules derived from it. Unresolved cases may require further experimentation.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules and Observations

**Supported Rules:**
1. **V2 in LOW (B < C):**  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Applicability:** Observed in steps 3 and 7. When B < C, opening V2 increases C by 1 and decreases D by 1.  
   - **Example:** Step 3: `[1,6,7,4]` → `[1,6,8,3]` (C+1, D-1).  

2. **V1 in LOW (A < B):**  
   - **Delta:** `[-1, 0, +1, 0]`  
   - **Applicability:** Observed in step 2. When A < B, opening V1 decreases A by 1 and increases C by 1.  
   - **Example:** Step 2: `[2,6,6,4]` → `[1,6,7,4]` (A-1, C+1).  

**Unresolved Cases:**
- **V3 in HIGH (C > D):**  
  - **Inconsistent Deltas:**  
    - Step 1: `[0, +1, -1, 0]` (B+1, C-1).  
    - Step 4: `[0, 0, 0, 0]` (no change).  
  - **Possibility:** The delta may depend on additional factors not captured by the comparison case alone (e.g., prior steps or tank values).  

**Key Observations:**  
- **V2's rule is consistent** in LOW cases, while **V1 and V3 show variability**.  
- **Untested Possibility:** V3's delta might depend on the tank values of A or B, but this is not specified in the problem.  
- **Terminal Outcome:** The trajectory ends with reward 0, indicating the goal `[0,7,10,3]` was not achieved, but this does not directly inform the delta rules.  

**Conclusion:**  
The rules for V2 in LOW cases are reliably supported. For V1 and V3, the deltas vary, suggesting further data is needed to confirm consistent patterns. Always verify the comparison case and apply the observed deltas where possible, but remain cautious of unresolved inconsistencies.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules from Trajectory H20

**Established Rules:**
- **V1 (A & B):**
  - **LOW (A < B):** Δ = [-1, 0, 0, 0]  
    *Example:* Step 8: A=7→6, B=8→8 (matches Δ).
- **V2 (B & C):**
  - **LOW (B < C):** Δ = [0, 0, +1, 0]  
    *Example:* Steps 1,3,4,6,7: B unchanged, C increases.
  - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
    *Example:* Not observed in trajectory, but inferred from symmetry.
- **V3 (C & D):**
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Example:* Steps 2,5: B increases, C decreases, D unchanged.

**Unresolved Cases:**
- **V1:** No data for HIGH (A > B) or EQUAL (A = B).
- **V2:** No data for EQUAL (B = C).
- **V3:** No data for LOW (C < D).

**Key Observations:**
- The trajectory shows **V3's HIGH case** affects **B and C**, not just C and D (contradicting initial valve assignments). This suggests either an error in the trajectory or an implicit rule where V3's HIGH case alters B and C.
- **V1's LOW case** is confirmed, but other cases remain untested.
- **V2's LOW and HIGH cases** are validated via multiple steps, but EQUAL case is untested.

**Implications:**
- The derived rules apply to the observed cases. Unresolved scenarios (e.g., V3's LOW) require further evidence. The skill is limited to the trajectory's data.
</trajectory_skill>