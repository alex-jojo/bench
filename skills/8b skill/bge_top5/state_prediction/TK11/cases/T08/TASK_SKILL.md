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