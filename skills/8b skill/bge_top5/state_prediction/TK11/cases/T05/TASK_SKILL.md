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