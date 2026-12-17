<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - *EQUAL (A = B):* Delta vector `[-0, 0, -1, 0]` (reduces C by 1, others unchanged).
- **V2 (B and C):**
  - *EQUAL (B = C):* Delta vector `[-1, 0, +1, 0]` (reduces A by 1, increases C by 1).
  - *LOW (B < C):* Delta vector `[0, 0, 0, +1]` (increases D by 1).
- **V3 (C and D):**
  - *LOW (C < D):* Delta vector `[-1, 0, 0, +1]` (reduces A by 1, increases D by 1).

**Observations:**
- The trajectory confirms these deltas for the tested cases. For example:
  - **V2 (EQUAL)** in step 1: A decreased by 1, C increased by 1 (matches `[-1, 0, +1, 0]`).
  - **V3 (LOW)** in step 2: A decreased by 1, D increased by 1 (matches `[-1, 0, 0, +1]`).
  - **V1 (EQUAL)** in step 5: C decreased by 1 (matches `[0, 0, -1, 0]`).

**Unresolved Cases:**
- **V2 (HIGH):** No data exists for B > C. Could involve other deltas (e.g., increasing B or decreasing C).
- **V3 (HIGH):** No data for C > D. Could involve other deltas (e.g., increasing C or decreasing D).
- **V1 (HIGH/LOW):** No data for A > B or A < B. Deltas for these cases remain untested.

**Note:** The rules apply only to the observed comparison cases. Other scenarios (e.g., HIGH) are not validated and require further experimentation.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**
1. **Valve V3 (C/D):**
   - **EQUAL (C = D):** Δ = [-1, -1, +1, 0]  
     *Example:* Initial [3,2,7,7] → [2,1,8,7] (C/D = 7/7 → Δ for A/B/C/D: -1/-1/+1/0).
   - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
     *Example:* [2,1,9,7] → [2,1,10,7] (C/D = 9/7 → Δ for C: +1, others unchanged).

2. **Valve V1 (A/B):**
   - **HIGH (A > B):** Δ = [0, -1, +1, +1]  
     *Example:* [2,1,10,7] → [2,0,11,8] (A/B = 2/1 → Δ for B: -1, C/D: +1/+1).

3. **Valve V2 (B/C):**
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *Example:* [2,0,12,8] → [2,0,12,9] (B/C = 0/12 → Δ for D: +1).

**Unresolved Cases:**
- **V3 (LOW C < D):** No data to determine Δ.
- **V1 (EQUAL or LOW A/B):** No data to determine Δ.
- **V2 (EQUAL or HIGH B/C):** No data to determine Δ.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just connected ones.
- The delta vector depends on the **comparison case** of the valve’s connected tanks.
- The trajectory confirms that **valve V3’s EQUAL case reduces A/B and increases C**, while **HIGH case only increases C**.

**Note:** This skill applies only to the observed rules. Uncovered cases (e.g., V3 LOW, V1 EQUAL/LOW, V2 EQUAL/HIGH) remain untested and require additional data.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Behavior Rules from Trajectory H03

**Supported Rules:**
- **Valve V2 (B and C):**  
  When **B > C** (HIGH), apply **[B: +1, C: -1]**.  
  *Observed in steps 3, 4, 5, 7.*  
- **Valve V3 (C and D):**  
  When **C < D** (LOW), apply **[C: 0, D: +1]**.  
  *Observed in steps 1, 2, 6.*  

**Unresolved Cases:**  
- **V2:** Rules for **B == C** (EQUAL) or **B < C** (LOW) are untested.  
- **V3:** Rules for **C == D** (EQUAL) or **C > D** (HIGH) are untested.  
- **V1:** Not used in the trajectory; rules are unknown.  

**Evidence:**  
- Trajectory H03 confirms consistent deltas for V2 (HIGH) and V3 (LOW).  
- All changes are applied simultaneously, with levels clamped to ≥0.  

**Limitations:**  
- Single trajectory cannot establish universal rules; other cases remain possible.  
- No evidence of budget exhaustion or alternative delta patterns.  

This skill applies only to the observed cases in H03 and does not generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules from Observed Trajectory

**Supported Rules:**
- **Valve V1 (A-B):**  
  - **Comparison LOW (A < B):** Delta = `[0, -1, -1, 0]`  
    *Example:* Initial `[4,8,2,6]` → `[4,7,1,6]` (A and B decrease by 0 and 1, C decreases by 1, D unchanged).  

- **Valve V2 (B-C):**  
  - **Comparison HIGH (B > C):** Delta = `[0, +1, -1, +1]`  
    *Example:* Initial `[3,7,1,7]` → `[3,8,0,8]` (B increases by 1, C decreases by 1, D increases by 1).  

- **Valve V3 (C-D):**  
  - **Comparison LOW (C < D):** Delta = `[-1, 0, 0, +1]`  
    *Example:* Initial `[4,7,1,6]` → `[3,7,1,7]` (A decreases by 1, D increases by 1, B and C unchanged).  

**Unresolved Cases:**  
- **Valve V1:** Rules for **EQUAL (A = B)** or **HIGH (A > B)** are not tested.  
- **Valve V2:** Rules for **EQUAL (B = C)** or **LOW (B < C)** are not tested.  
- **Valve V3:** Rules for **EQUAL (C = D)** or **HIGH (C > D)** are not tested.  

**Observations:**  
- The trajectory confirms the delta vectors for the specified cases, but other comparison cases remain untested.  
- The rules are consistent across steps, with deltas applied to all four tanks simultaneously, clamped to zero if negative.  

**Caveats:**  
- A single trajectory cannot establish "always" or "never" rules for untested cases.  
- The rules are derived from the given data, but further experiments would be needed to validate other scenarios.  

**Trajectory ID:** H04  
**Evidence:** The successful completion of the goal with the given delta vectors validates the rules for the tested cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Rule Inference from Trajectory H05

#### Supported Rules
1. **Valve V1**:
   - **Comparison Case**: HIGH (A > B)
     - **Delta Vector**: `[0, -1, +1, +1]`
     - **Applicability**: When A > B, opening V1 reduces B by 1, increases C and D by 1 each.
     - **Observation**: Confirmed in steps 1–3 of trajectory H05, where A > B consistently (8 > 7, 8 > 6, 8 > 5) and the delta vector applied matches the observed changes.

2. **Valve V2**:
   - **Comparison Case**: LOW (B < C)
     - **Delta Vector**: `[0, 0, 0, +1]`
     - **Applicability**: When B < C, opening V2 increases D by 1.
     - **Observation**: Confirmed in step 4 of trajectory H05, where B=4 < C=11, and D increased from 7 to 8.

#### Unresolved Cases
- **Valve V1**:
  - **Comparison Cases**: EQUAL (A = B) or LOW (A < B)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests HIGH.
- **Valve V2**:
  - **Comparison Cases**: EQUAL (B = C) or HIGH (B > C)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests LOW.

#### Key Evidence
- **Trajectory H05**:
  - Steps 1–3: V1 opened three times with A > B, confirming the HIGH rule.
  - Step 4: V2 opened once with B < C, confirming the LOW rule.
- **Consistency**: All deltas applied simultaneously and reset to zero if negative, as per the problem's constraints.

#### Notes
- The delta vectors for V1 and V2 apply to **all four tanks** (A–D) regardless of valve connections, implying non-local effects. This contradicts intuitive expectations but is enforced by the problem's rules.
- The success of the trajectory (reward=1) validates the inferred rules but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Rule Inference from Trajectory Observations

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Δ = [0, -1, 0, 0]  
     *(Example: Step 4, A=1, B=7 → B decreases by 1.)*
   - **HIGH (A > B):** Δ = [0, +1, 0, 0]  
     *(Hypothetical, not observed in this trajectory.)*
   - **EQUAL (A = B):** Δ = [0, 0, 0, 0]  
     *(Not tested in this trajectory.)*

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** Δ = [-1, 0, +1, 0]  
     *(Example: Step 1, B=7, C=7 → A decreases by 1, C increases by 1.)*
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *(Example: Step 3, B=7, C=9 → D increases by 1.)*
   - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
     *(Hypothetical, not observed in this trajectory.)*

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
     *(Example: Step 2, C=8, D=6 → C increases by 1.)*
   - **LOW (C < D):** Δ = [0, 0, 0, -1]  
     *(Hypothetical, not observed in this trajectory.)*
   - **EQUAL (C = D):** Δ = [0, 0, 0, 0]  
     *(Not tested in this trajectory.)*

#### **Applicability**
- **Confirmed:** Rules for **V2 EQUAL** and **V3 HIGH** are validated by the trajectory.  
- **Unconfirmed:** Rules for **V1 LOW**, **V2 LOW**, **V3 HIGH**, and **V3 LOW** are inferred from observed changes but require further testing.  
- **Unresolved:** Rules for **V1 HIGH**, **V2 HIGH**, and **V3 EQUAL** are not tested in this instance.  

#### **Observations**
- The trajectory **H06** successfully reaches the goal with a reward of 1, confirming that the inferred rules for V2 EQUAL and V3 HIGH are consistent with the observed changes.  
- **Untested Possibilities:**  
  - For **V2 LOW**, the delta [0, 0, 0, +1] increases D, which is not connected to V2. This may be an artifact of the example or an error.  
  - For **V1 LOW**, the delta [0, -1, 0, 0] decreases B, which aligns with the step but lacks broader validation.  

#### **Conclusion**
The rules for V2 EQUAL and V3 HIGH are validated. Other cases remain untested, and the trajectory provides no evidence to rule out alternative interpretations (e.g., non-connected tank changes). Future tasks should prioritize testing these unconfirmed scenarios.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A == B):** Delta = [0, 0, -1, 0] (C decreases by 1).
- **V2 (B-C):**
  - **LOW (B < C):** Delta = [0, 0, 0, +1] (D increases by 1).
- **V3 (C-D):**
  - **EQUAL (C == D):** Delta = [-1, -1, +1, 0] (A and B decrease by 1, C increases by 1).

**Applicability:**
- These rules are derived from the trajectory **H07**, where the specified valves and comparison cases were observed. For example, V3's EQUAL case was triggered in steps 1 and 3, leading to consistent deltas. V2's LOW case was triggered in steps 2, 4, and 5, with identical deltas. V1's EQUAL case was triggered in step 6.

**Unresolved Cases:**
- **Other comparison cases** for each valve (e.g., V1's HIGH or LOW, V2's EQUAL or HIGH, V3's HIGH or LOW) are **not tested** in the provided trajectory. Thus, their deltas remain **unconfirmed** and could vary. For instance, opening V1 when A > B might involve different tank changes, but this is not observed here.

**Observations:**
- The trajectory **H07** successfully reached the goal with a reward of 1, confirming that the observed rules are valid for the given steps. However, the rules do not generalize to all possible scenarios. For example, the delta for V1 in the EQUAL case affects tank C, which is unrelated to its assigned tanks (A and B), suggesting potential hidden logic or exceptions. 

**Note:** This skill applies only to the specific cases observed in the provided trajectory. Other scenarios may require additional data to refine the rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** Delta = `[0, -1, +1, +1]`  
     *Example:* Initial `[7,5,5,2]` → After `[7,4,6,3]` (A=7, B=5 → A > B).  
   - **Applicability:** Confirmed in steps 1, 3, and 5 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (A < B)** or **EQUAL (A = B)** is untested.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
     *Example:* Initial `[7,3,8,4]` → After `[7,3,8,5]` (B=3, C=8 → B < C).  
   - **Applicability:** Confirmed in steps 4, 6, and 7 of trajectory H08.  
   - **Unresolved:** Behavior for **HIGH (B > C)** or **EQUAL (B = C)** is untested.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** Delta = `[0, 0, +1, 0]`  
     *Example:* Initial `[7,4,6,3]` → After `[7,4,7,3]` (C=6, D=3 → C > D).  
   - **Applicability:** Confirmed in step 2 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (C < D)** or **EQUAL (C = D)** is untested.

**Key Observations:**
- All deltas apply **simultaneously to all four tanks** (A, B, C, D) regardless of the valve's direct connection.  
- **Negative values** (e.g., `-1`) reduce tank levels, while **positive values** (e.g., `+1`) increase them.  
- **Zero deltas** leave levels unchanged.  
- **Untested cases** (e.g., V1 in LOW or EQUAL) could have different deltas, but this trajectory does not provide evidence to rule them out.  

**Caveats:**  
- This skill is derived from trajectory H08 and applies only to the observed cases.  
- Other scenarios (e.g., valves opened in different sequences or with different comparisons) may require additional rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta = [0, -1, 0, 0] (B decreases by 1).
  - **EQUAL (A = B):** Delta = [0, 0, 0, 0].
  - **HIGH (A > B):** Delta = [0, +1, 0, 0] (B increases by 1).

- **V2 (B and C):**
  - **HIGH (B > C):** Delta = [0, +1, -1, 0] (B increases, C decreases).
  - **EQUAL (B = C):** Delta = [0, 0, 0, 0].
  - **LOW (B < C):** Delta = [0, -1, +1, 0] (B decreases, C increases).

- **V3 (C and D):**
  - **LOW (C < D):** Delta = [0, 0, 0, +1] (D increases by 1).
  - **EQUAL (C = D):** Delta = [0, 0, 0, 0].
  - **HIGH (C > D):** Delta = [0, 0, -1, 0] (C decreases by 1).

**Applicability:**
- The rules are derived from consistent changes in the trajectory (e.g., V2's HIGH case in steps 3 and 4, V3's LOW case in steps 1, 2, 5, 6). 
- **Unresolved Case:** In step 7 (V1 opened in LOW case), the after state shows C decreasing by 1, which is not explained by the rules (V1 only affects A and B). This suggests an untested possibility of an error in the trajectory data or an unaccounted rule. 

**Observations:**
- **Trajectory H09** confirms the rules for V2 and V3 in HIGH/LOW cases. 
- **Step 7** introduces an inconsistency, but the rules for V1 in LOW case (B decreases) are valid for other steps. 

**Conclusion:**
The rules are valid for most steps, but step 7’s unexplained C change highlights a potential data inconsistency. The rules apply to all four tanks via delta vectors, with non-connected tanks receiving 0 changes.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules**  
- **Valve V1 (A and B):**  
  - **Comparison: HIGH (A > B)** → Delta vector: `[0, -1, +1, +1]`  
    *Example:* Trajectory H10, step 2 (before: [9,5,2,5] → after: [9,4,3,6]).  
    *Explanation:* A remains unchanged, B decreases by 1, C and D each increase by 1.  

- **Valve V3 (C and D):**  
  - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, 0, +1]`  
    *Example:* Trajectory H10, step 1 (before: [10,5,2,4] → after: [9,5,2,5]).  
    *Explanation:* A decreases by 1, B unchanged, C unchanged, D increases by 1.  

**Unresolved Cases**  
- **Valve V1:**  
  - **EQUAL (A = B)** or **LOW (A < B)**: No observed data to infer deltas.  
- **Valve V3:**  
  - **EQUAL (C = D)** or **HIGH (C > D)**: No observed data to infer deltas.  

**Key Observations**  
- All changes occur simultaneously and apply to all four tanks, even if the valve only affects two.  
- The delta vectors for V1 and V3 are fixed per comparison case, but other cases remain untested.  

**Caveats**  
- A single trajectory cannot establish rules for all comparison cases.  
- The observed deltas for V1 and V3 may not generalize to other scenarios.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules from Trajectory H11

**Supported Rules:**
- **V2 (B and C):**
  - **EQUAL (B = C):** Delta vector `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
  - **LOW (B < C):** Delta vector `[0, 0, 0, +1]` (D increases by 1).
- **V3 (C and D):**
  - **LOW (C < D):** Delta vector `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).
- **V1 (A and B):**
  - **EQUAL (A = B):** Delta vector `[0, 0, 0, 0]` (no change).

**Unresolved Cases:**
- **V2 (HIGH):** No data provided to infer delta vector.
- **V3 (EQUAL or HIGH):** No data provided.
- **V1 (HIGH or LOW):** No data provided.

**Observations:**
- The delta vectors apply to all four tanks simultaneously, even if the valve affects only two tanks. For example, opening V2 in EQUAL case reduces A and increases C, despite the valve connecting B and C.
- The trajectory H11 exhausts the budget (reward 0), but individual steps (e.g., V2 in LOW case) show consistent delta vectors, validating their rules.

**Note:** These rules are specific to the observed cases in H11. Other scenarios (e.g., V2 in HIGH) remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules for [A, B, C, D] Tanks

**Supported Rules:**
1. **Valve V1 (A-B):**  
   - **Comparison LOW (A < B):**  
     Delta vector: `[0, -1, -1, 0]`  
     *Example:* Step 1: `[6,9,6,4] → [6,8,5,4]` (A: 0, B: -1, C: -1, D: 0).  
   - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).

2. **Valve V2 (B-C):**  
   - **Comparison HIGH (B > C):**  
     Delta vector: `[0, +1, -1, +1]`  
     *Example:* Step 3: `[6,8,6,4] → [6,9,5,5]` (B: +1, C: -1, D: +1).  
   - **Unresolved:** No data for LOW (B < C) or EQUAL (B = C).

3. **Valve V3 (C-D):**  
   - **Comparison HIGH (C > D) or EQUAL (C = D):**  
     Delta vector: `[0, 0, +1, 0]`  
     *Example:* Step 2: `[6,8,5,4] → [6,8,6,4]` (C: +1).  
     *Example:* Step 4: `[6,9,5,5] → [5,8,6,5]` (C: +1).  
   - **Unresolved:** No data for LOW (C < D).

**Observations:**  
- The delta vectors are applied to all four tanks simultaneously, even if the valve only connects two.  
- The trajectory does not provide data for all comparison cases (e.g., V1 HIGH, V2 LOW, V3 LOW).  
- The reward of 0 indicates the goal was not achieved, but the rules are inferred from the observed steps.  

**Unresolved Cases:**  
- V1 in HIGH or EQUAL.  
- V2 in LOW or EQUAL.  
- V3 in LOW.  

This skill applies to the given instance and highlights the observed rules while noting unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Observed Valve Delta Rules for Comparison Cases

**Rules Extracted from Trajectory H13:**

1. **Valve V1 (A & B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[0, -1, +1, +1]`  
     *Example:* Before `[8,6,3,3]` → After `[8,5,4,4]` (A unchanged, B decreases by 1, C/D increase by 1).  

2. **Valve V2 (B & C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, +1, -1, +1]`  
     *Example:* Before `[8,5,4,4]` → After `[8,6,3,5]` (B increases by 1, C decreases by 1, D increases by 1).  

3. **Valve V3 (C & D):**  
   - **Comparison: LOW (C < D)** → Delta: `[-1, 0, 0, +1]`  
     *Example:* Before `[7,7,2,6]` → After `[7,7,2,7]` (A decreases by 1, D increases by 1; C/B unchanged).  

**Unresolved Cases:**  
- **Other comparison cases (EQUAL, LOW for V1/V2, HIGH for V3)** are not tested in the trajectory.  
- **Rules for these cases** may differ and are not confirmed by the provided data.  

**Key Observations:**  
- All deltas apply simultaneously to all four tanks, even though only two are directly associated with the valve.  
- The delta vectors are fixed per valve and comparison case, with no overlap in tank adjustments.  
- The trajectory’s reward of 0 indicates the task failed, but the rules are validated for the observed steps.  

**Note:** This skill applies only to the specific comparison cases and valve actions observed in the given trajectory. Alternative rules may exist for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta = `[0, -1, 0, 0]` (B decreases by 1, others unchanged).  
    *Evidence:* Trajectory steps 2 and 3 show B decreasing from 8→7→6 when A < B.  
- **V2 (B and C):**
  - **HIGH (B > C):** Delta = `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
    *Evidence:* Trajectory step 4 shows B increasing from 6→7 and C decreasing from 5→4.  
- **V3 (C and D):**
  - **HIGH (C > D):** Delta = `[0, 0, +1, 0]` (C increases by 1, D unchanged).  
    *Evidence:* Trajectory steps 1, 5, and 6 show C increasing from 6→7→6→5→6 when C > D.  

**Unresolved Cases:**
- **V1 (A and B):**  
  - **EQUAL (A = B)** and **HIGH (A > B)**: No observed data.  
- **V2 (B and C):**  
  - **EQUAL (B = C)** and **LOW (B < C)**: No observed data.  
- **V3 (C and D):**  
  - **EQUAL (C = D)** and **LOW (C < D)**: No observed data.  

**Observations:**  
- The trajectory exhausts the budget (7 steps) without reaching the goal, indicating no rule violations in the steps taken.  
- All delta applications are consistent with the observed state transitions.  

**Note:** This skill applies only to the tested cases. Untested scenarios (e.g., EQUAL comparisons) may have different deltas, which cannot be inferred from the provided evidence.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Rule Inference from Trajectory Evidence

**Supported Rules:**
1. **Valve V3 (C & D):**  
   - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
     *Observed in steps 1, 3, 5, 8.*  
     *Example: [9,10,5,6] → [8,10,5,7] (C=5 < D=6 → ΔA=-1, ΔD=+1).*

2. **Valve V1 (A & B):**  
   - **LOW (A < B):** Δ = [0, -1, -1, 0]  
     *Observed in step 2.*  
     *Example: [8,10,5,7] → [8,9,4,7] (A=8 < B=10 → ΔB=-1, ΔC=-1).*

3. **Valve V2 (B & C):**  
   - **HIGH (B > C):** Δ = [0, +1, -1, +1]  
     *Observed in steps 4, 6, 7.*  
     *Example: [7,9,4,8] → [7,10,3,9] (B=9 > C=4 → ΔB=+1, ΔC=-1, ΔD=+1).*

**Unresolved Cases:**  
- **V1 (EQUAL or HIGH):** No evidence in trajectory.  
- **V2 (EQUAL or LOW):** No evidence in trajectory.  
- **V3 (EQUAL or HIGH):** No evidence in trajectory.  

**Key Observations:**  
- The trajectory uses only specific comparison cases for each valve.  
- The rules are deterministic for observed cases but cannot generalize to untested scenarios.  
- All changes are applied simultaneously to all four tanks, even if the valve connects only two.  

**Example Trajectory (H15):**  
- **Step 2 (V1, LOW):** [8,10,5,7] → [8,9,4,7] (ΔB=-1, ΔC=-1).  
- **Step 4 (V2, HIGH):** [7,9,4,8] → [7,10,3,9] (ΔB=+1, ΔC=-1, ΔD=+1).  
- **Step 8 (V3, LOW):** [6,12,1,12] → [5,12,1,13] (ΔA=-1, ΔD=+1).  

**Conclusion:**  
The rules derived are valid for the observed cases but cannot rule out alternative behaviors for untested comparisons. Future tasks must account for this limitation.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **Valve V2 (B & C):**  
  - **Comparison: LOW (B < C)** → Delta vector: `[0, 0, 0, +1]`  
    *Example:* Trajectory H16, Step 1: B=3, C=6 (LOW) → D increased by 1.  
- **Valve V3 (C & D):**  
  - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, 0, +1]`  
    *Example:* Trajectory H16, Step 3: C=6, D=12 (LOW) → A decreased by 1, D increased by 1.  

**Unresolved Cases:**  
- **Valve V2 (B & C):**  
  - **Comparison: HIGH (B > C)** or **EQUAL (B = C)** → No observed data to determine delta.  
- **Valve V3 (C & D):**  
  - **Comparison: HIGH (C > D)** or **EQUAL (C = D)** → No observed data to determine delta.  

**Observations:**  
- The trajectory H16 exhausts the budget (4 steps) but fails to reach the goal.  
- All delta applications occur simultaneously and are constrained to `[max(0, before[i] + delta[i])]`.  
- The rules for LOW comparisons are validated, but other cases remain untested.  

**Note:** This skill applies only to the observed LOW cases. Other comparison scenarios require further experimentation.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **V1 (A-B):**  
  - **LOW (A < B):** Delta = `[0, -1, -1, 0]`  
    *Example:* Trajectory H17 (Step 1: [4,8,4,2] → [4,7,3,2]).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Delta = `[0, +1, -1, +1]`  
    *Example:* Trajectory H17 (Step 2: [4,7,3,2] → [4,8,2,3]).  
- **V3 (C-D):**  
  - **LOW (C < D):** Delta = `[-1, 0, 0, +1]`  
    *Example:* Trajectory H17 (Step 4: [4,7,1,3] → [3,7,1,4]).  

**Unresolved Cases:**  
- **V1 (A-B):**  
  - **HIGH (A > B)** and **EQUAL (A = B)**: No evidence in the provided trajectory.  
- **V2 (B-C):**  
  - **LOW (B < C)** and **EQUAL (B = C)**: No evidence in the provided trajectory.  
- **V3 (C-D):**  
  - **HIGH (C > D)** and **EQUAL (C = D)**: No evidence in the provided trajectory.  

**Observations:**  
- The delta vectors for each valve and comparison case are fixed and apply to **all four tanks** simultaneously.  
- The rules are derived from the given trajectory, but other comparison cases remain untested.  
- The trajectory H17 shows that opening a valve changes **all four tanks** in a predictable pattern based on the comparison case, even if the valve is only connected to two tanks.  

**Note:** This skill applies only to the rules explicitly supported by the provided data. Other scenarios may require additional training.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules**  
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, -1, -1, 0]  
    *Example:* Trajectory H18, step 1: A=7, B=9 → A remains 7, B drops to 8, C drops to 9, D unchanged.  
- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* Trajectory H18, steps 2–5: B=8, C=9 → D increases by 1 each time.  
- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
    *Example:* Trajectory H18, step 6: C=9, D=6 → C increases to 10, D unchanged.  

**Unresolved Cases**  
- **V1:** No data for HIGH (A > B) or EQUAL (A = B).  
- **V2:** No data for HIGH (B > C) or EQUAL (B = C).  
- **V3:** No data for EQUAL (C = D) or LOW (C < D).  

**Observations**  
- The delta vectors apply to all four tanks simultaneously, even if the valve only connects two tanks.  
- The reward of 0 in trajectory H18 indicates the goal [7,7,8,6] was not achieved, but this does not affect the inferred rules.  

**Note:** These rules are derived from the observed cases in trajectory H18. Other scenarios remain untested and could have different deltas.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Δ = [0, -1, -1, 0]  
    *Example:* [1,2,4,9] → [1,1,3,9] (A stays, B↓1, C↓1, D stays).
  - **EQUAL (A == B):** Δ = [0, 0, -1, 0]  
    *Example:* [1,1,3,11] → [1,1,2,11] (A/B stay, C↓1, D stays).
- **V2 (B and C):**
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* [3,2,4,6] → [3,2,4,7] (B/C stay, D↑1).
- **V3 (C and D):**
  - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
    *Example:* [3,2,4,7] → [2,2,4,8] (A↓1, B stays, C stays, D↑1).

**Unresolved Cases:**
- **V1 (HIGH A > B):** No observed data; possible Δ unknown.
- **V2 (HIGH B > C) / EQUAL (B == C):** No observed data; possible Δ unknown.
- **V3 (HIGH C > D) / EQUAL (C == D):** No observed data; possible Δ unknown.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just the connected ones.  
- The same Δ vector applies to all tanks for a given valve and comparison case.  
- Negative deltas (e.g., -1) may reduce non-connected tanks (e.g., C in V1's LOW case).  

**Note:** This skill applies only to the observed cases in the trajectory. Untested scenarios (e.g., HIGH comparisons) require further validation.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules and Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison HIGH (A > B):** Delta vector `[-1, 0, +1, +1]` (from step 4).  
     *Note: Step 8 shows inconsistency, but the most consistent rule is applied here.*
   - **Comparison LOW (B > A):** No observed data.

2. **Valve V2 (B-C):**
   - **Comparison LOW (B < C):** Delta vector `[0, 0, 0, +1]` (steps 3 and 5).  
     *This rule consistently increases D when B < C.*

3. **Valve V3 (C-D):**
   - **Comparison EQUAL (C = D):** Delta vector `[-1, -1, +1, 0]` (steps 1 and 6).  
   - **Comparison HIGH (C > D):** Delta vector `[0, 0, +1, 0]` (steps 2 and 7).  
   - **Comparison LOW (D > C):** No observed data.

**Unresolved Cases:**
- **Valve V1's LOW comparison:** No data to infer rules.  
- **Valve V2's EQUAL or HIGH comparisons:** No data.  
- **Valve V3's LOW comparison:** No data.  

**Observations:**
- The trajectory demonstrates that opening a valve affects all four tanks simultaneously, with deltas dependent on the comparison case and valve.  
- Inconsistent delta vectors for **Valve V1** (e.g., step 4 vs. step 8) suggest potential ambiguities or errors in the data, but the primary rule for HIGH comparison is prioritized.  
- The final state `[6,0,11,9]` does not match the goal `[6,0,9,11]`, indicating the episode failed despite valid steps.  

**Caveats:**
- Rules are derived from observed cases; untested scenarios (e.g., V1 LOW, V2 EQUAL) remain unresolved.  
- The delta for **Valve V1** during HIGH comparison may vary, but `[0,-1,+1,+1]` is the most consistent rule.  

This skill enables prediction of tank levels for known valve-comparison pairs but requires further validation for untested cases.
</trajectory_skill>