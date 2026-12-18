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