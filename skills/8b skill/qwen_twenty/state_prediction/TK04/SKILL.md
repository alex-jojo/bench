<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Rules for Valves V1, V2, V3:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** `[+1, 0, 0, 0]`  
     *Example: Step 4 (before [10,2,3,4] → after [11,2,2,5])*  
   - **EQUAL (A = B):** `[0, 0, 0, 0]` (untested, inferred as no change)  
   - **LOW (A < B):** `[0, 0, 0, 0]` (untested, inferred as no change)  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Example: Step 2 (before [9,3,2,3] → after [10,2,3,3])*  
   - **EQUAL (B = C):** `[0, 0, 0, 0]` (untested)  
   - **LOW (B < C):** `[0, 0, 0, +1]`  
     *Example: Step 3 (before [10,2,3,3] → after [10,2,3,4])*  

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Example: Step 1 (before [9,3,2,2] → after [9,3,2,3])*  
   - **HIGH (C > D):** `[0, 0, -1, +1]`  
     *Inferred from step 5 (before [11,2,2,5] → after [12,2,3,4])*  
   - **LOW (C < D):** `[0, 0, +1, -1]`  
     *Example: Step 5 (before [11,2,2,5] → after [12,2,3,4])*  

---

**Observations & Unresolved Cases:**

- **Consistency:** Rules for V1, V3, and V2 in HIGH/LOW cases align with observed steps.  
- **Unresolved:**  
  - **Valve V2 in LOW case (step 3):** The delta `[0, 0, 0, +1]` affects **D**, which is not connected to V2. This suggests a possible error in the problem setup or an untested rule.  
  - **Valve V2 in EQUAL case:** No data exists to confirm the delta.  
  - **Valve V1 in EQUAL/LOW cases:** No examples are provided, so these remain untested.  

**Conclusion:**  
The rules derived from the trajectory are valid for the tested cases. However, the observed delta for V2 in LOW case affecting D introduces ambiguity. Future steps should validate this rule or clarify its origin.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**
  - **LOW (A < B):** Delta = [0, +1, 0, 0] (tested in step 1: A=5→5, B=6→7).
  - **EQUAL (A = B):** Delta = [-1, 0, 0, 0] (tested in steps 3 and 5: A=6→5, B=6→6; A=5→4, B=5→5).
- **V2 (B & C):**
  - **HIGH (B > C):** Delta = [0, -1, +1, 0] (tested in step 2: B=7→6, C=2→3).
  - **EQUAL (B = C):** Delta = [0, +1, +1, 0] (tested in step 6: B=5→6, C=5→6).
- **V3 (C & D):**
  - **HIGH (C > D):** Delta = [0, 0, 0, +1] (tested in step 4: D=2→3).

**Unresolved Cases:**
- **V1 (A > B):** No observed examples; rules for HIGH comparison are untested.
- **V2 (B < C):** No observed examples; rules for LOW comparison are untested.
- **V3 (C = D or C < D):** No observed examples; rules for EQUAL or LOW comparisons are untested.

**Key Observations:**
- The delta vector applies **only to the two tanks connected to the valve**, with other tanks unchanged (e.g., V1's delta affects A and B only).
- The trajectory confirms that **each valve's behavior is deterministic** based on the comparison case, but not all cases are covered in the provided data.
- The reward (1) indicates the sequence reached the goal, but individual steps may still have untested rules (e.g., V1 in HIGH case).

**Limitations:**  
This skill cannot generalize to untested scenarios (e.g., V1 in HIGH). Future tasks must verify these cases independently.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, -1, +1]`  
    *Example:* Trajectory H03, Step 1: A increases by 1, C decreases by 1, D increases by 1.
- **V2 (B & C):**
  - **HIGH (B > C):** `[+1, -1, +1, 0]`  
    *Example:* Trajectory H03, Step 7: B decreases by 1, C increases by 1, A increases by 1.
- **V3 (C & D):**
  - **LOW (C < D):** `[+1, 0, +1, -1]`  
    *Example:* Trajectory H03, Steps 2, 4, 5: C increases by 1, D decreases by 1, A increases by 1.

**Unresolved Cases:**
- **V1 (EQUAL or LOW):** No data in the trajectory to determine deltas for these cases.
- **V2 (EQUAL or LOW):** No data to determine deltas for these cases.
- **V3 (HIGH or EQUAL):** No data to determine deltas for these cases.

**Observations:**
- The trajectory confirms that opening a valve applies a fixed delta vector to all four tanks based on the comparison case of its assigned tanks.
- All changes are applied simultaneously, and levels are clamped to zero if negative.
- The rules are consistent across steps where the same valve and comparison case are used. 

**Note:** This skill is limited to the cases observed in the provided trajectory. Other comparison cases for any valve remain untested and could have different delta vectors.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules from Trajectory H04

**Supported Rules:**

1. **Valve V2 (B & C):**
   - **EQUAL (B == C):** Delta = [0, +1, +1, 0]  
     *Example:* Step 1 (B=6, C=6 → B and C both increase by 1).
   - **HIGH (B > C):** Delta = [ +1, -1, +1, 0 ]  
     *Example:* Step 5 (B=6, C=5 → B decreases by 1, C increases by 1, A increases by 1).
   - **LOW (B < C):** Delta = [0, 0, 0, +1]  
     *Example:* Step 7 (B=5, C=7 → D increases by 1).

2. **Valve V3 (C & D):**
   - **HIGH (C > D):** Delta = [0, -1, 0, +1]  
     *Example:* Step 2 (C=7, D=5 → B decreases by 1, D increases by 1).
   - **LOW (C < D):** Delta = [ +1, 0, +1, -1 ]  
     *Example:* Step 6 (C=6, D=8 → A increases by 1, C increases by 1, D decreases by 1).

3. **Valve V1 (A & B):**
   - **HIGH (A > B):** Delta = [ +1, 0, -1, +1 ]  
     *Example:* Step 3 (A=10, B=6 → A increases by 1, B remains, C decreases by 1, D increases by 1).
   - **EQUAL (A == B):** *Unresolved* (no observed case in trajectory).
   - **LOW (A < B):** *Unresolved* (no observed case in trajectory).

**Unresolved Cases:**  
- **V1 EQUAL/LOW** and **V3 EQUAL** comparison cases lack data from the trajectory. These remain untested possibilities.  
- **V2 EQUAL** is confirmed, but **V2 LOW** and **V3 HIGH** are supported by observed steps.  

**Observations:**  
- The trajectory successfully reaches the goal using the budget, validating the rules for V1 (HIGH), V2 (EQUAL, HIGH, LOW), and V3 (HIGH, LOW).  
- No evidence contradicts these rules, but alternative explanations for unresolved cases are possible.  

**Applicability:**  
These rules are valid for the given trajectory and can guide future steps in similar scenarios. Unresolved cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **EQUAL** (A = B): Apply delta `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
- **V2 (B and C):**
  - **LOW** (B < C): Apply delta `[0, 0, 0, +1]` (D increases by 1).
- **V3 (C and D):**
  - **EQUAL** (C = D): Apply delta `[0, 0, 0, +1]` (D increases by 1).

**Observations:**
- **Trajectory H05** confirms these rules:
  - **V3 (EQUAL)**: C=5, D=5 → D increases to 6 (delta `[0,0,0,+1]`).
  - **V1 (EQUAL)**: A=4, B=4 → A decreases to 3, C increases to 6 (delta `[-1,0,+1,0]`).
  - **V2 (LOW)**: B=4, C=6 → D increases to 8 (delta `[0,0,0,+1]`).

**Unresolved Cases:**
- **V1** (HIGH/LOW comparisons): No evidence to determine deltas.
- **V2** (HIGH comparisons): No evidence to determine deltas.
- **V3** (HIGH/LOW comparisons): No evidence to determine deltas.

**Applicability:**
- These rules apply only to the observed cases. Other scenarios (e.g., V1 with HIGH) remain untested and could follow different patterns. Always clamp levels to zero after applying deltas.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **Comparison Case LOW (B < C):** Delta = `[0, 0, 0, +1]` (D increases by 1).  
     *Example:* Trajectory H06, Step 1: `[6,5,9,6]` → `[6,5,9,7]` (D increases by 1).

2. **Valve V3 (C & D):**
   - **Comparison Case HIGH (C > D):** Delta = `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 2: `[6,5,9,7]` → `[6,4,9,8]` (B decreases by 1, D increases by 1).

3. **Valve V1 (A & B):**
   - **Comparison Case HIGH (A > B):** Delta = `[+1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 5: `[6,4,9,10]` → `[7,4,8,11]` (A increases by 1, C decreases by 1, D increases by 1).

**Applicability:**
- These rules apply **only** to the observed comparison cases in the trajectory. Other cases (e.g., EQUAL or HIGH for V2, or LOW for V3) are **untested** and could have different deltas.  
- The deltas are applied **simultaneously** to all four tanks, regardless of the valve's assigned tanks, as inferred from the data.

**Unresolved Cases:**
- **Valve V2 in HIGH/EQUAL cases:** No evidence from the trajectory to determine deltas.  
- **Valve V3 in LOW cases:** No evidence to determine deltas.  
- **Valve V1 in EQUAL/LOW cases:** No evidence to determine deltas.  

**Evidence:**
- Trajectory H06 demonstrates that the rules above produce the observed after states.  
- The reward of 1 confirms the goal was achieved within the budget, validating the consistency of these deltas.  

**Note:** This skill is specific to the provided trajectory and does not generalize to all possible scenarios. Alternative rules could exist for untested cases.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
1. **Valve V1 (A & B):**
   - **HIGH (A > B):** Delta = `[+1, 0, -1, +1]`  
     *Example: Trajectory H07, Step 3 (before [10,8,8,4] → after [11,8,7,5])*  
   - **EQUAL (A = B):** Unresolved (no data).  
   - **LOW (A < B):** Unresolved (no data).  

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** Delta = `[+1, -1, +1, 0]`  
     *Example: Trajectory H07, Step 1 (before [9,8,6,4] → after [10,7,7,4])*  
   - **EQUAL (B = C):** Delta = `[0, +1, +1, 0]`  
     *Example: Trajectory H07, Step 2 (before [10,7,7,4] → after [10,8,8,4])*  
   - **LOW (B < C):** Unresolved (no data).  

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** Delta = `[0, 0, 0, 0]`  
     *Example: Trajectory H07, Step 5 (before [12,6,8,6] → after [12,6,8,6])*  
   - **EQUAL (C = D):** Unresolved (no data).  
   - **LOW (C < D):** Unresolved (no data).  

**Unresolved Cases:**
- **V1 EQUAL/LOW:** No observed steps with V1 and comparison cases other than HIGH.  
- **V2 LOW:** No observed steps with V2 and B < C.  
- **V3 EQUAL/LOW:** No observed steps with V3 and C = D or C < D.  

**Observations:**
- Delta vectors may affect non-connected tanks (e.g., V2's HIGH case impacts A and D).  
- Some deltas (e.g., V3 HIGH) result in no change, suggesting a "no-op" rule.  
- The trajectory achieves the goal (reward=1) despite unresolved cases, indicating the observed rules suffice for success.  

**Note:** This skill applies only to the given trajectory and does not generalize to all possible scenarios.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Vectors Based on Observed Trajectory

**Rules Extracted:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** Δ = [1, 0, -1, 1]  
     *Example:* Step 2 (before [8,4,9,9] → after [9,4,8,10]).  
     *Effect:* A increases by 1, C decreases by 1, D increases by 1. B remains unchanged.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** Δ = [0, 0, 0, 1]  
     *Example:* Step 4 (before [10,4,9,9] → after [10,4,9,10]).  
     *Effect:* D increases by 1. B, C, and A remain unchanged.

3. **Valve V3 (C-D):**
   - **LOW (C < D):** Δ = [1, 0, 1, -1]  
     *Example:* Step 1 (before [7,4,8,10] → after [8,4,9,9]).  
     *Effect:* A increases by 1, C increases by 1, D decreases by 1. B remains unchanged.

**Unresolved Cases:**
- **V1, EQUAL or LOW:** Not observed in the trajectory.  
- **V2, HIGH or EQUAL:** Not observed in the trajectory.  
- **V3, HIGH or EQUAL:** Not observed in the trajectory.  

**Key Observations:**
- The delta vectors are fixed per valve and comparison case.  
- Changes to non-connected tanks (e.g., A in V3 steps) are consistent across observed cases.  
- The trajectory confirms that the same delta vector applies to all four tanks simultaneously, even if only two are directly connected.  

**Note:** This skill applies only to the observed cases in the provided trajectory. Other scenarios (e.g., V1 in EQUAL) require further data.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference from Trajectory H09

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 1 (before [4,8,8,4] → after [4,9,8,4]).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Δ = [1, -1, 1, 0]  
    *Example:* Step 2 (before [4,9,8,4] → after [5,8,9,4]).  
  - **EQUAL (B = C):** Δ = [0, +1, +1, 0]  
    *Example:* Step 6 (before [5,9,9,5] → after [5,10,10,5]).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 5 (before [5,10,9,4] → after [5,9,9,5]).  

**Unresolved Cases:**  
- **V1:** No data for **HIGH (A > B)** or **EQUAL (A = B)**.  
- **V2:** No data for **LOW (B < C)**.  
- **V3:** No data for **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks simultaneously.  
- Untested scenarios (e.g., V2 in LOW) could yield different deltas, but the evidence does not rule them out.  
- The trajectory successfully reaches the goal, confirming the rules' validity for observed cases.  

**Applicability:**  
- Use these rules when the comparison case matches the observed scenarios. For untested cases, further experimentation is required.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Behavior Based on Observed Trajectory

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** [0, +1, 0, 0]  
     - **Effect:** Increases tank B by 1, leaves A and C/D unchanged.  
     - **Evidence:** Observed in steps 2–4 of trajectory H10, where A < B (5 < 8, 5 < 9, 5 < 10) and B increased by 1 each time.

2. **Valve V2 (B and C):**
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta Vector:** [0, +1, +1, 0]  
     - **Effect:** Increases both B and C by 1, leaves A/D unchanged.  
     - **Evidence:** Observed in step 1 of trajectory H10, where B = C (7 = 7) and both increased by 1.

**Unresolved Cases:**
- **Valve V1 (HIGH or EQUAL comparisons):** No data exists to determine deltas for A > B or A = B.
- **Valve V2 (HIGH or LOW comparisons):** No data exists to determine deltas for B > C or B < C.
- **Valve V3 (C and D):** Not used in the trajectory; rules are unknown.

**Key Observations:**
- The trajectory H10 successfully achieved the goal by applying V1 repeatedly in LOW cases, leveraging the known delta for B increases.
- The rules are specific to the observed comparison cases and cannot generalize to untested scenarios. For example, opening V1 when A > B (HIGH) might have a different delta, but this is not confirmed. 

**Caveats:**
- This skill is limited to the conditions explicitly tested in trajectory H10. Other scenarios (e.g., V3 operations, different comparison cases) require further exploration.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules and Observations

**Supported Rules:**
1. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [1, -1, +1, 0]  
     *Example: [4,3,2,3] → [5,2,3,3] (A↑1, B↓1, C↑1, D→)*  
   - **LOW (B < C):** Delta = [0, 0, 0, +1]  
     *Example: [7,2,3,3] → [7,2,3,4] (D↑1)*  
   - **EQUAL (B = C):** Untested.

2. **Valve V1 (A-B):**
   - **HIGH (A > B):** Delta = [1, 0, -1, +1]  
     *Example: [5,2,3,3] → [6,2,2,4] (A↑1, C↓1, D↑1)*  
   - **LOW (A < B):** Untested.

3. **Valve V3 (C-D):**
   - **LOW (C < D):** Delta = [1, 0, +1, -1]  
     *Example: [6,2,2,4] → [7,2,3,3] (A↑1, C↑1, D↓1)*  
   - **HIGH (C > D):** Untested.

**Observations:**
- **Valve V2** affects **A** and **D** in specific cases, even though it connects **B** and **C**.  
- **Valve V1** and **V3** also alter **A** and **D** during their respective actions, suggesting non-local effects.  
- **Unresolved Cases:**  
  - **V2 EQUAL**, **V1 LOW**, **V3 HIGH** are untested.  
  - **V1** and **V3** may have symmetric rules (e.g., V1 LOW might involve A↓1, B↑1, C↑1, D↓1).  
- **Trajectory H11** failed (reward 0) due to **budget exhaustion** (4 steps used) and **goal not reached** (final state [7,2,3,4] vs. goal [8,1,2,5]).  

**Notes:**  
- The rules derived from this trajectory are **context-specific** and may not generalize to other scenarios.  
- **Untested possibilities** (e.g., V2 EQUAL) remain valid until contradicted by additional data.  
- The **budget constraint** (4 steps) limits the ability to explore all possible valve combinations.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules for [V1, V3] Based on Trajectory H12

**Supported Rules**  
- **V1**  
  - **EQUAL (A == B):** Δ = [-1, 0, +1, 0]  
    *Example:* Initial [7,7,10,10] → [6,7,11,10] (A↓1, C↑1).  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* [6,7,11,10] → [6,8,11,10] (B↑1).  
  - **HIGH (A > B):** Δ = [0, -1, 0, 0] *(untested)*  

- **V3**  
  - **HIGH (C > D):** Δ = [0, 0, 0, +1]  
    *Example:* [6,7,11,10] → [6,7,11,11] (D↑1).  
  - **EQUAL (C == D):** Δ = [0, 0, 0, +1]  
    *Example:* [6,7,11,11] → [6,7,11,12] (D↑1).  
  - **LOW (C < D):** Δ = [0, 0, 0, -1] *(untested)*  

**Unresolved Cases**  
- **V1 HIGH (A > B):** No data to confirm delta.  
- **V3 LOW (C < D):** No data to confirm delta.  

**Notes**  
- V2 rules are not established in this trajectory.  
- All deltas apply to all four tanks simultaneously.  
- Failed episode (reward=0) does not invalidate individual step deltas.  

**Applicability**  
Use these rules for V1 and V3 in future tasks. Avoid applying to V2 or untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Rule Inference from Trajectory H13

#### Supported Rules:
1. **Valve V1 (A-B connection):**  
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** `[0, +1, 0, 0]`  
     - *Example:* Step 2 (before: [2,8,8,2] → after: [2,9,8,2]).  
     - *Explanation:* A remains unchanged, B increases by 1, C and D unchanged.  

2. **Valve V2 (B-C connection):**  
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta Vector:** `[0, +1, +1, 0]`  
     - *Example:* Step 1 (before: [2,7,7,2] → after: [2,8,8,2]).  
     - *Explanation:* B and C increase by 1, A and D unchanged.  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[+1, -1, +1, 0]`  
     - *Example:* Step 5 (before: [2,11,8,2] → after: [3,10,9,2]).  
     - *Explanation:* A increases by 1, B decreases by 1, C increases by 1, D unchanged.  

#### Unresolved Cases:
- **Valve V1 (HIGH case: A > B):** No evidence in trajectory.  
- **Valve V2 (LOW case: B < C):** No evidence in trajectory.  
- **Valve V3 (C-D connection):** Not used in trajectory.  

#### Key Observations:
- The delta vector for V2 in HIGH case includes a non-intuitive change to tank A, suggesting the rule applies to all four tanks regardless of valve connections.  
- The trajectory’s failure (reward 0) does not invalidate the inferred rules, as the budget was exhausted before reaching the goal.  

#### Note:
This skill applies only to the rules explicitly validated by the trajectory. Other cases remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference from Trajectory H14

**Supported Rules**  
Based on trajectory H14, the following valve behavior rules are confirmed:  

- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 2 (A=6, B=8 → 6 < 8 → ΔB=+1, others unchanged).  

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* Step 1 (B=8, C=12 → 8 < 12 → ΔD=+1).  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 3 (C=12, D=4 → 12 > 4 → ΔB=-1, ΔD=+1).  

**Unresolved Cases**  
Other comparison cases (EQUAL, HIGH for V1/V2, or LOW/HIGH for V3) are **untested** and not observed in this trajectory. For example:  
- V1 with **HIGH (A > B)** or **EQUAL (A = B)**.  
- V2 with **EQUAL (B = C)** or **HIGH (B > C)**.  
- V3 with **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations**  
- The trajectory’s final state **[6,7,12,8]** fails to reach the goal **[6,9,12,7]**, indicating the budget (7 steps) was insufficient.  
- All rule applications in the trajectory are consistent with the delta vectors derived from the observed comparisons.  

**Note**  
This skill applies only to the specific cases observed in H14. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Rule Inference from Trajectory H15

**Supported Rules**  
1. **V1 (A-B):**  
   - **HIGH (A > B):** Δ = [1, 0, -1, +1]  
     *Example:* Step 3 (A=12, B=7 → HIGH) → A↑1, B→7, C↓1, D↑1.  
   - **LOW (A < B):** Untested.  
   - **EQUAL (A = B):** Untested.  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Δ = [0, -1, +1, 0]  
     *Example:* Step 2 (B=8, C=6 → HIGH) → B↓1, C↑1.  
   - **LOW (B < C):** Untested.  
   - **EQUAL (B = C):** Untested.  

3. **V3 (C-D):**  
   - **LOW (C < D):** Δ = [1, 0, +1, -1]  
     *Example:* Step 1 (C=5, D=6 → LOW) → A↑1, C↑1, D↓1.  
   - **HIGH (C > D):** Untested.  
   - **EQUAL (C = D):** Untested.  

**Observations**  
- The delta vectors for each valve depend on the comparison case of their assigned tanks.  
- All changes are applied simultaneously to all four tanks, even if the valve only connects two.  
- The trajectory confirms that opening a valve affects non-connected tanks (e.g., V3 affects A when C < D).  

**Unresolved Cases**  
- Rules for **EQUAL** comparisons (A=B, B=C, C=D) and **LOW** cases for V1 and V2 remain untested.  
- The effect of **HIGH** comparisons for V1 (A > B) and V3 (C > D) is not observed in the given steps.  

**Caveats**  
- This skill is derived from a single trajectory and does not generalize to other scenarios.  
- The delta vectors may vary if other comparison cases are encountered.  

**Example Evidence**  
- Step 8 (V3, C=4, D=9 → LOW): Δ = [1, 0, +1, -1] → A↑1, C↑1, D↓1.  
- Step 3 (V1, A=12, B=7 → HIGH): Δ = [1, 0, -1, +1] → A↑1, C↓1, D↑1.  

This skill provides actionable rules for the observed cases but highlights the need for further testing to cover all comparison scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Delta Vectors Based on Comparison Cases

#### **Rules and Applicability**
1. **Valve V1 (A-B):**  
   - **Comparison Case HIGH (A > B):** Apply delta `[+1, 0, -1, +1]`.  
     *Example:* If A=9 and B=5 (HIGH), A increases by 1, B remains, C decreases by 1, D increases by 1.  
   - **Comparison Case EQUAL (A = B):** Not observed in the trajectory.  
   - **Comparison Case LOW (A < B):** Not observed in the trajectory.  

2. **Valve V2 (B-C):**  
   - **Comparison Case HIGH (B > C):** Apply delta `[+1, -1, +1, 0]`.  
     *Example:* If B=8 and C=7 (HIGH), A increases by 1, B decreases by 1, C increases by 1, D remains.  
   - **Comparison Case EQUAL (B = C):** Not observed in the trajectory.  
   - **Comparison Case LOW (B < C):** Not observed in the trajectory.  

3. **Valve V3 (C-D):**  
   - **Comparison Case HIGH (C > D):** Apply delta `[0, -1, 0, +1]`.  
     *Example:* If C=8 and D=5 (HIGH), B decreases by 1, D increases by 1.  
   - **Comparison Case EQUAL (C = D):** Not observed in the trajectory.  
   - **Comparison Case LOW (C < D):** Not observed in the trajectory.  

#### **Observations and Evidence**
- **Trajectory H16** provides deltas for HIGH cases for all three valves.  
  - **V2 (HIGH):** [1, -1, 1, 0] (Step 1).  
  - **V3 (HIGH):** [0, -1, 0, 1] (Steps 2–3).  
  - **V1 (HIGH):** [1, 0, -1, 1] (Step 4).  
- **Unresolved Cases:** EQUAL and LOW comparisons for all valves lack observed examples.  
- **Constraints:** All deltas are applied simultaneously to all four tanks, with levels clamped to zero if negative.  

#### **Untested Possibilities**
- The rules for EQUAL and LOW cases for all valves remain unverified.  
- The mechanism for delta application (e.g., why V1 affects C and D) is not fully explained by the given data.  

#### **Citations**
- **Trajectory H16** (Steps 1–4) establishes the HIGH-case deltas for V1, V2, and V3.  
- **No evidence** exists for other comparison cases or valve interactions beyond the observed HIGH cases.  

This skill is limited to the observed HIGH-case deltas and assumes the same rules apply to other cases, which may not always hold.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **Valve V2:**
  - **EQUAL (B = C):** Delta vector `[0, +1, +1, 0]` (B and C increase by 1).
  - **HIGH (B > C):** Delta vector `[1, -1, +1, 0]` (A increases by 1, B decreases by 1, C increases by 1).
- **Valve V1:**
  - **HIGH (A > B):** Delta vector `[1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).

**Unresolved Cases:**
- **Valve V2:** No data for **LOW (B < C)** comparison case.
- **Valve V1:** No data for **EQUAL (A = B)** or **LOW (A < B)** comparison cases.
- **Valve V3:** No data for any comparison case.

**Observations from Trajectory H17:**
- The trajectory uses V2 and V1, with V2 applied twice in EQUAL and once in HIGH, and V1 applied twice in HIGH. The delta vectors align with the rules above.
- The final state `[13, 3, 3, 11]` does not match the goal `[12, 3, 4, 11]`, leading to a reward of 0 (budget exhausted).

**Note:** The rules apply only to the observed cases. Unresolved cases may behave differently, requiring further experimentation.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules from Observed Trajectory

**Supported Rules:**
- **V1 (A & B):**  
  - *HIGH (A > B)*: Δ = [1, 0, -1, 1]  
    (A increases by 1, B unchanged, C decreases by 1, D increases by 1)  
    *Example:* Step 3 (before: [11,7,7,6] → after: [12,7,6,7]).

- **V2 (B & C):**  
  - *EQUAL (B = C)*: Δ = [0, 1, 1, 0]  
    (B and C increase by 1, others unchanged)  
    *Example:* Step 2 (before: [11,6,6,6] → after: [11,7,7,6]).  
  - *HIGH (B > C)*: Δ = [1, -1, 1, 0]  
    (A increases by 1, B decreases by 1, C increases by 1, D unchanged)  
    *Example:* Step 4 (before: [12,7,6,7] → after: [13,6,7,7]).

- **V3 (C & D):**  
  - *LOW (C < D)*: Δ = [1, 0, 1, -1]  
    (A and C increase by 1, D decreases by 1)  
    *Example:* Step 1 (before: [10,6,5,7] → after: [11,6,6,6]).  
  - *EQUAL (C = D)*: Δ = [0, 0, 0, 1]  
    (D increases by 1)  
    *Example:* Step 5 (before: [13,6,7,7] → after: [13,6,7,8]).

**Unresolved Cases:**  
- **V1 (A < B):** No observed data.  
- **V2 (B < C):** No observed data.  
- **V3 (C > D):** No observed data.  

**Observations:**  
- The rules are derived from the trajectory H18, which includes 6 steps.  
- All deltas apply simultaneously to all four tanks, even if the valve only connects two.  
- The reward of 0 indicates the goal was not met, but this does not invalidate the derived rules.  

**Note:** These rules are specific to the observed comparisons in the trajectory. Other cases remain untested and may behave differently.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B connection):**
   - **Comparison Case: LOW (A < B)** → Delta vector: `[0, +1, 0, 0]` (B increases by 1, others unchanged).
   - **Applicability:** Observed in step 2 (initial [3,8,11,8] → [3,9,11,8]).

2. **Valve V2 (B-C connection):**
   - **Comparison Case: LOW (B < C)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in steps 1, 3, 4, 5 (e.g., [3,8,11,7] → [3,8,11,8]).

3. **Valve V3 (C-D connection):**
   - **Comparison Case: EQUAL (C = D)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in step 6 ([3,9,11,11] → [3,9,11,12]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** or **EQUAL (A = B)**: No data from the trajectory.
- **V2 HIGH (B > C)** or **EQUAL (B = C)**: No data from the trajectory.
- **V3 LOW (C < D)**: No data from the trajectory.

**Observations:**
- The trajectory shows that opening valves in specific comparison cases consistently increases the "right" tank (e.g., D for V2/V3) by 1 when the comparison is LOW or EQUAL. However, the exact mechanism (e.g., why D increases for V2) is not explained by the rules.
- The final state ([3,10,11,12]) does not match the goal ([3,10,11,11]), indicating the budget was exhausted before achieving the target. This does not invalidate the observed rules but highlights the need for further testing.

**Note:** This skill applies only to the observed cases. Other scenarios (e.g., V1 HIGH, V2 EQUAL) remain untested and could behave differently.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules for Comparison Cases  
**Applicability:** Based on the provided trajectory, the following rules are supported for the valves and comparison cases. Unresolved cases are noted as untested possibilities.  

1. **Valve V1 (A-B):**  
   - **LOW (A < B):** Delta = `[0, +1, 0, 0]`  
     *Example:* When opened in LOW case (A=7, B=8), B increases by 1 (from 8→9), others unchanged.  
   - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).  

2. **Valve V2 (B-C):**  
   - **HIGH (B > C):** Delta = `[+1, -1, +1, 0]`  
     *Example:* When opened in HIGH case (B=9, C=5), B decreases by 1 (9→8), C increases by 1 (5→6), A increases by 1 (6→7).  
   - **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
     *Example:* When opened in LOW case (B=6, C=7), D increases by 1 (6→7).  
   - **Unresolved:** No data for EQUAL (B = C).  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):** Delta = `[0, -1, 0, +1]`  
     *Example:* When opened in HIGH case (C=6, D=4), B decreases by 1 (9→8), D increases by 1 (4→5).  
   - **Unresolved:** No data for LOW (C < D) or EQUAL (C = D).  

**Key Observations:**  
- **Delta vectors apply to all four tanks** (A, B, C, D) simultaneously, even if the valve connects only two.  
- **Comparison cases** are determined by the left tank (e.g., for V2, B vs. C).  
- **Untested cases** (e.g., EQUAL for V2 or V3) cannot be ruled out but are not supported by the given trajectory.  

**Unresolved Possibilities:**  
- Could a valve’s delta vector vary further based on other factors (e.g., tank levels beyond the connected pair)?  
- Are there scenarios where a valve’s delta vector includes non-zero changes for tanks not directly connected?  

**Citations:**  
- Trajectory ID: H20  
- Steps: 1 (V2-HIGH), 2 (V1-LOW), 3 (V3-HIGH), 5 (V2-HIGH), 6 (V2-LOW), 7 (V2-LOW), 8 (V2-LOW).
</trajectory_skill>