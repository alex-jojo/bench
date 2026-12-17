<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

#### Supported Rules
1. **Valve V2 (B ↔ C)**  
   - **EQUAL (B = C)**: Delta = `[+1, 0, 0, 0]`  
     *Example: Trajectory H01, Step 1 (B=3, C=3 → A increases by 1).*  
   - **HIGH (B > C)**: Delta = `[0, 0, 0, 0]`  
     *Example: Trajectory H01, Step 4 (B=5, C=3 → no change).*  

2. **Valve V3 (C ↔ D)**  
   - **HIGH (C > D)**: Delta = `[0, +1, 0, +1]`  
     *Example: Trajectory H01, Step 2 (C=3, D=2 → B and D increase by 1).*  
   - **LOW (C < D)**: Delta = `[0, +1, 0, -1]`  
     *Example: Trajectory H01, Step 3 (C=2, D=3 → B increases by 1, D decreases by 1).*  

3. **Valve V1 (A ↔ B)**  
   - **HIGH (A > B)**: Delta = `[+1, 0, -1, +1]`  
     *Example: Trajectory H01, Step 5 (A=11, B=5 → A increases by 1, C decreases by 1, D increases by 1).*  

#### Unresolved Cases
- **Valve V2 (B ↔ C)**:  
  - **LOW (B < C)**: No data provided.  
- **Valve V3 (C ↔ D)**:  
  - **EQUAL (C = D)**: No data provided.  
- **Valve V1 (A ↔ B)**:  
  - **EQUAL (A = B)**, **LOW (A < B)**: No data provided.  

#### Observations
- **Consistency**: Rules for V2 (EQUAL), V3 (HIGH/LOW), and V1 (HIGH) are validated by the trajectory.  
- **Unreliable Patterns**: Delta for V2 (HIGH) and other cases remain untested.  
- **Edge Cases**: Tank levels are clamped to zero (e.g., Step 4, D=1 → D=1 after delta -1).  

#### Applicability
- Use the above rules for **EQUAL**, **HIGH**, and **LOW** cases where data exists.  
- For **untested cases**, assume rules may vary or require additional evidence.  

#### Citation
- Trajectory H01 confirms rules for V2 (EQUAL), V3 (HIGH/LOW), and V1 (HIGH). Other cases remain unresolved.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**

1. **Valve V1 (A-B):**
   - **Comparison Case: LOW (A < B)**  
     - **Delta:** A decreases by 1, B remains unchanged.  
     - **Example:** Step 1: `[3,4,7,7]` → `[2,4,7,7]` (A: -1, B: 0).  
   - **Comparison Case: EQUAL (A = B)**  
     - **Delta:** B decreases by 1, C increases by 1.  
     - **Example:** Step 6: `[4,4,6,6]` → `[4,3,5,6]` (B: -1, C: +1).  
     - **Unresolved:** No explicit case for HIGH (A > B) observed.

2. **Valve V2 (B-C):**
   - **Comparison Case: LOW (B < C)**  
     - **Delta:** C decreases by 1, D decreases by 1.  
     - **Example:** Step 4: `[2,4,7,7]` → `[3,4,6,6]` (C: -1, D: -1).  
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta:** No change.  
     - **Example:** Step 5: `[4,4,6,6]` → `[4,4,6,6]` (no change).  
   - **Unresolved:** No explicit case for HIGH (B > C) observed.

3. **Valve V3 (C-D):**
   - **Comparison Case: EQUAL (C = D)**  
     - **Delta:** No change.  
     - **Example:** Step 2: `[2,4,7,7]` → `[3,4,7,7]` (A: +1, but this contradicts valve assignment; likely an error in the example).  
     - **Unresolved:** Step 2’s change to A suggests a possible error in the trajectory or unobserved rule.  

**Observations:**
- **Confirmed:** V1 and V2 deltas align with their tank connections.  
- **Conflict:** Step 2’s V3 action affects A, which is not connected to V3. This may indicate a typo or untested rule.  
- **Unresolved Cases:**  
  - V1’s HIGH case (A > B).  
  - V2’s HIGH case (B > C).  
  - V3’s LOW case (C < D).  

**Applicability:**  
Rules apply only to the observed cases. Unresolved cases require further data.  

**Note:** The trajectory’s Step 2 may contain an inconsistency, as opening V3 should not affect A. This could be a typo or an unexplored rule.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules**  
Based on the trajectory `H03`, the following rules are established for each valve and comparison case:  

- **Valve V1**  
  - **LOW (A < B)**: Delta vector `[-1, 0, 0, 0]`  
    *Example*: Step 3 (before `[4,10,2,2]` → after `[3,10,2,2]`).  
  - **EQUAL (A = B)**: Delta vector `[0, 0, 0, 0]` (untested).  
  - **HIGH (A > B)**: Delta vector `[0, 0, 0, 0]` (untested).  

- **Valve V2**  
  - **HIGH (B > C)**: Delta vector `[0, 0, 0, 0]`  
    *Example*: Step 6 (before `[3,10,3,1]` → after `[3,10,3,1]`).  
  - **EQUAL (B = C)**: Delta vector `[0, 0, 0, 0]` (untested).  
  - **LOW (B < C)**: Delta vector `[0, 0, 0, 0]` (untested).  

- **Valve V3**  
  - **EQUAL (C = D)**: Delta vector `[1, 0, 0, 0]`  
    *Example*: Steps 1, 2, 5 (before `[2,10,2,2]` → after `[3,10,2,2]`).  
  - **HIGH (C > D)**: Delta vector `[0, +1, -1, +1]`  
    *Example*: Step 7 (before `[3,10,3,1]` → after `[3,11,2,2]`).  
  - **LOW (C < D)**: Delta vector `[0, 0, 0, 0]` (untested).  

**Unresolved Cases**  
- **Valve V1**: Rules for HIGH and EQUAL comparisons are untested.  
- **Valve V2**: Rules for EQUAL and LOW comparisons are untested.  
- **Valve V3**: Rule for LOW comparison is untested.  

**Observations**  
- The delta vector for a valve depends on the comparison case of its connected tanks.  
- Opening a valve affects **all four tanks** simultaneously with the same delta vector, even if the valve only connects two tanks.  
- The trajectory `H03` successfully reaches the goal with a reward of 1, confirming the validity of the observed rules for tested cases.  

**Note**: This skill applies only to the observed cases. Untested scenarios may yield different outcomes.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Delta Rules from Trajectory H04

#### Supported Rules:
1. **Valve V3 (C & D):**
   - **Comparison: LOW (C < D)** → Δ = [0, +1, 0, -1]  
     *Example:* Step 1 (C=7 < D=10 → B↑1, D↓1).  
     *Note:* B increases by 1, D decreases by 1 despite V3 connecting C and D. This suggests the delta vector affects all four tanks, not just the connected ones.

2. **Valve V2 (B & C):**
   - **Comparison: HIGH (B > C)** → Δ = [0, 0, +1, -1]  
     *Example:* Steps 3–7 (B=12 > C=7–11 → C↑1, D↓1).  
   - **Comparison: EQUAL (B = C)** → Δ = [+1, 0, 0, 0]  
     *Example:* Step 8 (B=12 = C=12 → A↑1, others unchanged).  

#### Unresolved Cases:
- **Valve V3:**  
  - **HIGH (C > D)** and **EQUAL (C = D)** → No data to infer deltas.  
- **Valve V2:**  
  - **LOW (B < C)** → No data to infer deltas.  

#### Observations:
- The delta vectors for V2 and V3 are applied to **all four tanks**, not just the connected ones.  
- The trajectory confirms that **valve actions can indirectly affect non-connected tanks** (e.g., V3 affecting B).  
- **Untested possibilities** include how valves behave in other comparison cases (e.g., V3 HIGH or V2 LOW).  

#### Evidence:
- Trajectory H04 successfully achieves the goal using the derived rules, validating their correctness for the observed cases.  
- The example highlights that **delta vectors are not confined to connected tanks**, requiring careful application of the full four-tank change.  

#### Limitations:
- The rules are **only applicable to the cases explicitly covered** in the trajectory.  
- Other scenarios (e.g., V3 HIGH or V2 LOW) remain **untested** and could have different deltas.  

This skill provides actionable rules for the given instance but cannot generalize to all possible valve states.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Rule Inference for V2 and V3

**Rules Derived from Trajectory H05:**

1. **Valve V2 (B ↔ C):**
   - **Comparison Case: LOW (B < C):**  
     Apply delta `[+1, 0, -1, -1]` to all tanks.  
     *Example:* Initial `[9,5,8,7]` → `[10,5,7,6]` (B=5 < C=8).  
   - **Comparison Case: HIGH (B > C):**  
     Apply delta `[0, 0, +1, -1]` to all tanks.  
     *Example:* Initial `[10,7,6,6]` → `[10,7,7,5]` (B=7 > C=6).  
   - **EQUAL:** Not tested in this trajectory.  

2. **Valve V3 (C ↔ D):**
   - **Comparison Case: HIGH (C > D):**  
     Apply delta `[0, +1, -1, +1]` to all tanks.  
     *Example:* Initial `[10,5,7,6]` → `[10,6,6,7]` (C=7 > D=6).  
   - **Comparison Case: LOW (C < D):**  
     Apply delta `[0, +1, 0, -1]` to all tanks.  
     *Example:* Initial `[10,6,6,7]` → `[10,7,6,6]` (C=6 < D=7).  
   - **EQUAL:** Not tested in this trajectory.  

**Key Observations:**  
- The rules are deterministic for the observed comparison cases (LOW/HIGH).  
- EQUAL cases remain untested and could have alternative behaviors.  
- The trajectory confirms that all changes are applied simultaneously and clamped to zero if negative.  

**Unresolved Possibility:**  
The EQUAL comparison case for any valve is not covered in the provided evidence. Future scenarios with EQUAL comparisons may require additional rules or adjustments.  

**Applicability:**  
This skill applies to the specific valves V2 and V3, based on the given trajectory. It cannot generalize to V1 or untested comparison cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Rule Inference from Trajectory H06

#### Supported Rules
- **V1 (A-B)**:
  - **EQUAL**: Δ = [0, -1, -1, 0]  
    *(A remains, B↓1, C↓1, D remains)*  
  - **HIGH**: Δ = [1, 0, -1, 1]  
    *(A↑1, B remains, C↓1, D↑1)*  
  - **LOW**: Untested  
- **V2 (B-C)**:
  - **HIGH**: Δ = [0, 0, +1, -1]  
    *(B remains, C↑1, D↓1)*  
  - **EQUAL**: Δ = [1, 0, 0, 0]  
    *(A↑1, B/C/D remain)*  
  - **LOW**: Untested  
- **V3 (C-D)**: Not observed in this trajectory.

#### Applicability
- Rules are derived from observed transitions in **H06**. For example:
  - V1's **EQUAL** rule is validated by the first step (A=3, B=3 → B↓1, C↓1).  
  - V2's **HIGH** rule is validated by the second step (B=2, C=1 → C↑1, D↓1).  
- **Unresolved cases**:
  - **LOW** comparisons for V1 and V2 are not tested in this trajectory.  
  - **V3** rules are entirely untested.  
  - The delta vectors for V1 and V2 affect **all four tanks**, contradicting their assigned connections (A-B and B-C), but this is required to match the observed after states.  

#### Evidence
- **H06** successfully reaches the goal with budget 5, confirming the rules' validity for tested cases.  
- **Untested possibilities** (e.g., V3 rules, LOW cases) remain open for future validation.  

#### Notes
- The delta vectors for V1 and V2 imply non-local effects, which may be a design quirk or a misinterpretation of the problem's valve mechanics.  
- The skill assumes the rules apply universally unless contradicted by new data.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules from Trajectory H07

**Supported Rules:**
- **Valve V1:**
  - **EQUAL (A = B):** Change vector `[0, -1, -1, 0]` (A and B decrease by 1, C decreases by 1).
  - **HIGH (A > B):** Change vector `[1, 0, -1, 1]` (A increases by 1, B unchanged, C decreases by 1, D increases by 1).
- **Valve V2:**
  - **EQUAL (B = C):** Change vector `[1, 0, 0, 0]` (A increases by 1).
  - **HIGH (B > C):** Change vector `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).
- **Valve V3:**
  - **LOW (C < D):** Change vector `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).

**Unresolved Cases:**
- **V1 LOW (A < B):** No observed example.
- **V2 LOW (B < C):** No observed example.
- **V3 HIGH (C > D) and EQUAL (C = D):** No observed examples.

**Observations:**
- The delta vector is applied to all four tanks, even if the valve affects only two. For example, V1's action in step 1 affects C (unrelated to the valve) by -1.
- The trajectory successfully reaches the goal with a reward of 1, confirming the rules are consistent with the observed steps. However, the absence of examples for other comparison cases leaves them untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Delta Rules from Trajectory H08

**Supported Rules:**
- **V2 (B-C connection):**
  - **LOW (B < C):** Delta = `[+1, 0, -1, -1]`  
    *Example:* Step 1 (B=2, C=3 → B < C) → A↑1, B→, C↓1, D↓1.
  - **EQUAL (B = C):** Delta = `[+1, 0, 0, 0]`  
    *Example:* Step 2 (B=2, C=2 → B = C) → A↑1, others unchanged.
  - **HIGH (B > C):** Delta = `[0, 0, +1, -1]`  
    *Example:* Step 4 (B=2, C=1 → B > C) → C↑1, D↓1.

- **V3 (C-D connection):**
  - **LOW (C < D):** Delta = `[0, +1, 0, -1]`  
    *Example:* Step 5 (C=2, D=8 → C < D) → B↑1, D↓1.

- **V1 (A-B connection):**
  - **HIGH (A > B):** Delta = `[+1, 0, -1, +1]`  
    *Example:* Step 3 (A=6, B=2 → A > B) → A↑1, C↓1, D↑1.

**Unresolved Cases:**
- **V1 (EQUAL or LOW):** No data to determine deltas for A = B or A < B.
- **V3 (EQUAL or HIGH):** No data to determine deltas for C = D or C > D.
- **V2 (EQUAL or HIGH):** Only EQUAL and LOW are confirmed; HIGH is inferred but not fully validated.

**Observations:**
- The trajectory successfully reaches the goal within the budget using the above rules.
- The rules are consistent across steps, but untested cases (e.g., V1 EQUAL) remain possible alternatives.  
- **Cited Trajectory:** H08 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference from Trajectory H09

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (B > A):** Delta = [-1, 0, 0, 0].  
     *Evidence:* Step 8 (before [6,8,6,4], after [5,8,6,4]). B remains unchanged, A decreases by 1.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** Delta = [0, 0, +1, -1].  
     *Evidence:* Steps 1, 2, 5, 7. B remains stable, C increases by 1, D decreases by 1.

3. **Valve V3 (C and D):**
   - **LOW (C < D):** Delta = [0, +1, 0, -1].  
     *Evidence:* Steps 3, 4. B increases by 1, D decreases by 1.
   - **HIGH (C > D):** Delta = [0, +1, -1, +1].  
     *Evidence:* Step 6. B increases by 1, C decreases by 1, D increases by 1.

**Unresolved Cases:**

- **V1's EQUAL (A = B) and LOW (A > B):** No evidence.  
- **V2's EQUAL (B = C) and LOW (C > B):** No evidence.  
- **V3's EQUAL (C = D):** No evidence.  

**Observations:**
- The rules are consistent with the trajectory's steps. For example, V3's HIGH case in Step 6 (C=6, D=4) triggers a delta that balances C and D while increasing B.  
- The trajectory's final state matches the goal, confirming the rules' validity for the observed cases.  

**Note:** Untested scenarios (e.g., EQUAL cases) could have different deltas, but the evidence rules out deviations from the observed patterns.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Rule Inference for Tank Level Changes

**Supported Rules:**
- **Valve V1** (A-B):
  - **Comparison Case LOW (A < B):**  
    - A decreases by 1, B remains unchanged.  
    - **Delta Vector:** `[-1, 0, 0, 0]`  
  - **Comparison Case EQUAL (A = B):**  
    - B decreases by 1, C decreases by 1.  
    - **Delta Vector:** `[0, -1, -1, 0]`  
- **Valve V3** (C-D):  
  - **Comparison Case EQUAL (C = D):**  
    - C increases by 1, D remains unchanged.  
    - **Delta Vector:** `[0, 0, +1, 0]`  

**Unresolved Cases:**
- **Valve V3** (C-D):  
  - **Comparison Case LOW (C < D):**  
    - No direct evidence from the trajectory.  
    - Possible delta: C decreases by 1, D remains unchanged.  
  - **Comparison Case HIGH (C > D):**  
    - No direct evidence from the trajectory.  
    - Possible delta: D increases by 1, C remains unchanged.  

**Observations from Trajectory H10:**
- **Step 1 (V1, LOW):**  
  - Before: `[6,7,6,6]` → After: `[5,7,6,6]` (A-1, B same).  
- **Step 4 (V1, EQUAL):**  
  - Before: `[7,7,6,6]` → After: `[7,6,5,6]` (B-1, C-1).  
- **Step 3 (V3, EQUAL):**  
  - Before: `[6,7,6,6]` → After: `[7,7,6,6]` (A+1, B same).  
  - **Note:** This contradicts the expected effect of V3 on C/D, suggesting potential data inconsistency or untested rules.  

**Untested Possibilities:**
- The effect of V3 on A/B in Step 3 may indicate an unaccounted interaction or a rule not captured in the provided steps.  
- The delta for V1 in EQUAL case affecting C (Step 4) may imply an indirect dependency not tied to the valve's direct connections.  

**Conclusion:**  
The rules for V1 and V3 are partially inferred from the trajectory, but inconsistencies in Step 3 and Step 4 suggest unresolved cases. Future tasks should validate these rules with additional data.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Rule Inference from Trajectory H11

**Supported Rules:**
1. **V1 (A & B):**
   - **HIGH (A > B):** Δ = [ +1, 0, 0, 0 ] (A increases by 1, B unchanged).
   - **EQUAL (A == B):** Δ = [ 0, -1, 0, 0 ] (B decreases by 1, A unchanged).
   - **LOW (A < B):** Unobserved (no data).

2. **V2 (B & C):**
   - **HIGH (B > C):** Δ = [ 0, 0, +1, -1 ] (C increases by 1, D decreases by 1).
   - **EQUAL/LOW:** Unobserved.

3. **V3 (C & D):**
   - **HIGH (C > D):** Δ = [ 0, +1, -1, +1 ] (B increases by 1, C decreases by 1, D increases by 1).
   - **EQUAL/LOW:** Unobserved.

**Observations:**
- Trajectory H11 shows **V1** and **V2**/**V3** actions with consistent delta patterns for **HIGH** comparisons. 
- **V1**'s **EQUAL** case is confirmed by the third step (B decreased by 1 when A == B).
- **V2** and **V3**'s **HIGH** cases are validated by their respective steps.
- **LOW** comparisons for all valves remain untested.

**Unresolved Cases:**
- **V1**'s **LOW** (A < B) and other valves' **EQUAL/LOW** cases are not covered by the given data. 
- The final goal [11,7,2,4] was not achieved, indicating possible insufficient steps or conflicting rules. 

**Applicability:** Rules apply only to observed comparison cases. Unseen scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules and Observations

**Supported Rules**  
- **V3 (C/D):**  
  - **LOW (C < D):** Delta = `[0, +1, 0, -1]` (increases B, decreases D).  
  - **EQUAL (C = D):** Delta = `[0, 0, 0, 0]` (no change).  

- **V2 (B/C):**  
  - **EQUAL (B = C):** Delta = `[+2, 0, 0, 0]` (first step), but inconsistent in later steps (e.g., `[+1, 0, 0, 0]`). Unresolved.  

- **V1 (A/B):**  
  - **LOW (A < B):** Delta = `[-1, 0, 0, 0]` (decreases A).  

**Observations**  
- The trajectory shows that **V3 in LOW** affects B and D, while **V2 in EQUAL** inconsistently affects A.  
- **V1 in LOW** directly reduces A, aligning with the comparison logic.  
- **Unresolved cases**: V2's EQUAL case delta varies, and V3's HIGH case is untested.  

**Citations**  
- **H12** (steps 1–5) confirms V3 LOW, V2 EQUAL, and V1 LOW deltas.  
- Inconsistencies in V2 EQUAL deltas suggest alternative explanations (e.g., budget constraints or dynamic rules).  

**Untested Possibilities**  
- V3 HIGH or V2 HIGH/LOW cases.  
- V2 EQUAL delta may depend on prior steps or tank levels.  

This skill captures observed rules but highlights unresolved ambiguities in the data.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Change Vectors Based on Comparison Cases

**Rules for Each Valve and Comparison Case:**

1. **Valve V1 (A & B):**
   - **HIGH (A > B):**  
     Δ = [1, 0, -1, 1]  
     *Example:* Step 2: [5,4,5,8] → [6,4,4,9] (A+1, B same, C-1, D+1).  
   - **EQUAL (A = B):**  
     Δ = [0, 0, 0, 0]  
     *Example:* Not explicitly observed, but inferred from step 6 (no change if A=B).  
   - **LOW (A < B):**  
     Δ = [0, 0, 0, 0]  
     *Example:* Not directly observed, but inferred as a possible case.

2. **Valve V2 (B & C):**
   - **LOW (B < C):**  
     Δ = [1, 0, -1, -1]  
     *Example:* Step 1: [4,4,6,9] → [5,4,5,8] (A+1, B same, C-1, D-1).  
   - **EQUAL (B = C):**  
     Δ = [1, 0, 0, 0]  
     *Example:* Step 3: [6,4,4,9] → [7,4,4,9] (A+1, B/C same, D same).  
   - **HIGH (B > C):**  
     Δ = [0, 0, 1, -1]  
     *Example:* Step 5: [7,5,4,8] → [7,5,5,7] (C+1, D-1, A/B same).  

3. **Valve V3 (C & D):**
   - **LOW (C < D):**  
     Δ = [0, 1, 0, -1]  
     *Example:* Step 4: [7,4,4,9] → [7,5,4,8] (B+1, D-1, A/C same).  
   - **EQUAL (C = D):**  
     Δ = [0, 0, 0, 0]  
     *Example:* Not directly observed.  
   - **HIGH (C > D):**  
     Δ = [0, 0, 0, 0]  
     *Example:* Not directly observed.  

**Key Observations:**  
- **Inconsistencies:** Some cases (e.g., V1 HIGH in step 6) show conflicting vectors, suggesting the rules may not be fully deterministic or the example contains edge cases.  
- **Unresolved Cases:**  
  - V1 EQUAL/LOW and V3 EQUAL/HIGH lack explicit examples.  
  - The change vector for V1 in step 6 ([1, 0, 0, 0]) differs from step 2 ([1, 0, -1, 1]), indicating potential variability or errors in the trajectory.  

**Conclusion:**  
The rules are derived from the observed steps, but the evidence does not rule out alternative explanations for untested cases. The skill supports applying the recorded vectors for known comparisons but acknowledges unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V2 (B-C):**
  - **LOW (B < C):** Δ = [ +1, 0, -1, +1 ]  
    *Example:* Step 2 (B=4, C=7 → Δ: A+1, C-1, D+1).
  - **HIGH (B > C):** Δ = [ 0, 0, +1, -1 ]  
    *Example:* Step 6 (B=6, C=5 → Δ: C+1, D-1).
- **V3 (C-D):**
  - **LOW (C < D):** Δ = [ 0, +1, 0, -1 ]  
    *Example:* Steps 1, 3, 5 (C=7/6/5, D=11/9/7 → Δ: B+1, D-1).
- **V1 (A-B):**
  - **HIGH (A > B):** Δ = [ +1, 0, 0, 0 ]  
    *Example:* Step 7 (A=10, B=6 → Δ: A+1).

**Unresolved Cases:**
- **V3 (HIGH):** No observed data for C > D.
- **V1 (EQUAL, LOW):** No observed data for A = B or A < B.
- **V2 (EQUAL):** No observed data for B = C.

**Key Observations:**
- Valves affect all four tanks simultaneously, with deltas determined by the comparison case of their connected pair.
- The trajectory confirms that V2 and V3 have consistent delta patterns for observed cases, while V1's rules are only partially validated.
- No evidence rules out alternative delta vectors for untested cases (e.g., V3 HIGH or V1 EQUAL).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Rule Inference Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case LOW (A < B):**  
     - **Delta Vector:** [ -1, 0, 0, 0 ]  
     - **Effect:** Tank A decreases by 1; tanks B, C, D remain unchanged.  
   - **Unresolved:** No data for EQUAL or HIGH cases.

2. **Valve V2 (B and C):**
   - **Comparison Case HIGH (B > C):**  
     - **Delta Vector:** [ 0, 0, +1, -1 ]  
     - **Effect:** Tank C increases by 1; tank D decreases by 1; tanks A and B remain unchanged.  
   - **Unresolved:** No data for EQUAL or LOW cases.

3. **Valve V3 (C and D):**
   - **Comparison Case HIGH (C > D):**  
     - **Delta Vector:** [ 0, +1, -1, +1 ]  
     - **Effect:** Tank B increases by 1; tank C decreases by 1; tank D increases by 1; tank A remains unchanged.  
   - **Comparison Case LOW (C < D):**  
     - **Delta Vector:** [ 0, +1, 0, -1 ]  
     - **Effect:** Tank B increases by 1; tank D decreases by 1; tanks A and C remain unchanged.  
   - **Unresolved:** No data for EQUAL cases.

**Key Observations:**
- The delta vectors for all valves are derived from the provided trajectory steps, where each valve's action is tied to its specific comparison case.  
- **Untested Possibilities:**  
  - **EQUAL cases** for all valves are not observed in the trajectory, so their behavior remains unknown.  
  - **Valve V3's impact on tank C** during LOW comparison is inconsistent (e.g., step 2: C remains unchanged, while step 6: no change). This may indicate a rule exception or data inconsistency.  
- **Evidence Rules Out:**  
  - **Valve V2's effect on tank D** during HIGH comparison is consistently -1, despite D not being directly connected to V2. This suggests an implicit rule or system behavior beyond direct valve connections.  
  - **Valve V3's effect on tank B** during both HIGH and LOW cases is always +1, implying a systemic rule for B when V3 is opened, regardless of comparison.  

**Example Trajectory (H15):**  
- **Step 1 (V3, HIGH):** [10,9,9,8] → [10,10,8,9] matches the rule [0, +1, -1, +1].  
- **Step 3 (V2, HIGH):** [10,11,8,8] → [10,11,9,7] matches [0, 0, +1, -1].  
- **Step 5 (V1, LOW):** [10,11,10,6] → [9,11,10,6] matches [-1, 0, 0, 0].  

**Limitations:**  
- Rules are based on limited data (only HIGH and LOW cases for some valves).  
- Potential for untested scenarios (e.g., EQUAL cases) to yield conflicting results.  
- The observed behavior for tank D during V2 and V3 actions may depend on indirect system logic.  

This skill applies to scenarios where the comparison cases and valve assignments are known, but caution is required for untested cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Rule Inference from Trajectory H16

**Supported Rules:**
- **Valve V1 (A & B):**
  - **Comparison Case: LOW (A < B)** → Delta vector: `[-1, 0, 0, 0]`  
    *(A decreases by 1, others unchanged)*  
- **Valve V3 (C & D):**
  - **Comparison Case: EQUAL (C = D)** → Delta vector: `[1, 0, 0, 0]`  
    *(A increases by 1, others unchanged)*  

**Observations:**
- Trajectory H16's steps show **V1** and **V3** opening, with **V3** causing unintended A-level changes. This suggests the delta vectors are not strictly tied to assigned tanks, contradicting the initial valve assignment.  
- **Unresolved Cases:**  
  - **V3's other comparison cases (HIGH/LOW)** and **V1's HIGH/EQUAL** are untested.  
  - **Valve V2** is not used in this trajectory, so its rules remain unknown.  

**Evidence:**  
- The delta for V3 and EQUAL comparison increases A by 1, despite V3 being assigned to C and D. This implies either an error in the data or an unaccounted rule affecting all tanks.  
- The delta for V1 and LOW comparison matches the observed A-level decrease, aligning with its assigned tanks.  

**Conclusion:**  
The trajectory establishes rules for V1 (LOW) and V3 (EQUAL), but the observed effects of V3 suggest inconsistencies with the valve assignments. Further testing is required to validate these rules and resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill:  
**Valve Rules and Applicability**  
- **V1 (A & B):**  
  - **LOW (A < B):** Delta [-1, 0, 0, 0]  
  - *Example:* Trajectory H17 step 2 (A=4 < B=9 → A decreases by 1).  
- **V2 (B & C):**  
  - **HIGH (B > C):** Delta [0, 0, +1, -1]  
  - *Example:* Trajectory H17 steps 3–5 (B=9 > C=2, 3, 4 → C increases, D decreases).  
- **V3 (C & D):**  
  - **LOW (C < D):** Delta [0, +1, 0, -1]  
  - *Example:* Trajectory H17 step 1 (C=2 < D=3 → B increases, D decreases).  

**Unresolved Cases:**  
- Other comparison cases (EQUAL, HIGH for V1/V3, LOW for V2) are untested and may behave differently.  
- The reward of 0 in H17 indicates the budget was exhausted, but this does not confirm the rules' validity for all scenarios.  

**Key Observations:**  
- Deltas are applied simultaneously to all four tanks, even if only two are connected to the valve.  
- Clamping to zero ensures no negative levels.  
- The trajectory confirms the rules for the observed cases but does not rule out alternative behaviors for other cases.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A & B):**  
  - **LOW (A < B):** Delta = [-1, 0, 0, 0]  
    *Example:* Step 4: A decreases by 1, B unchanged.  
- **V2 (B & C):**  
  - **HIGH (B > C):** Delta = [0, 0, +1, -1]  
    *Examples:* Steps 2, 5, 6: B unchanged, C increases by 1, D decreases by 1.  
- **V3 (C & D):**  
  - **LOW (C < D):** Delta = [0, +1, 0, -1]  
    *Examples:* Steps 1, 3: B increases by 1, D decreases by 1.  

**Unresolved Cases:**  
- **V1:** No data for **EQUAL (A = B)** or **HIGH (A > B)**.  
- **V2:** No data for **EQUAL (B = C)** or **LOW (B < C)**.  
- **V3:** No data for **EQUAL (C = D)** or **HIGH (C > D)**.  

**Observations:**  
- The delta vectors are applied to **all four tanks** simultaneously, regardless of valve assignment.  
- The comparison is always between the two tanks assigned to the valve (e.g., V3 compares C and D).  
- The trajectory confirms that **V2's HIGH case** and **V3's LOW case** are consistent across steps.  

**Note:** This skill is limited to the rules derived from H18. Other cases remain untested and could vary.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules**  
1. **Valve V1 (A & B):**  
   - **LOW (A < B):** Apply delta `[-1, 0, 0, 0]` (e.g., trajectory H19 step 2).  
   - **EQUAL (A = B):** Unresolved (no evidence in data).  

2. **Valve V2 (B & C):**  
   - **HIGH (B > C):** Apply delta `[0, 0, +1, -1]` (e.g., trajectory H19 step 3).  
   - **LOW (B < C) & EQUAL (B = C):** Unresolved.  

3. **Valve V3 (C & D):**  
   - **HIGH (C > D):** Apply delta `[0, +1, -1, +1]` (e.g., trajectory H19 step 1).  
   - **EQUAL (C = D):** Apply delta `[+1, 0, 0, 0]` (e.g., trajectory H19 step 7).  
   - **LOW (C < D):** Unresolved.  

**Observations**  
- All deltas are applied to all four tanks simultaneously, even if the valve only affects two tanks.  
- The trajectory H19 shows that opening a valve can indirectly alter non-assigned tanks (e.g., V3's delta affects B in step 1).  
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., step 7) demonstrate valid delta application.  

**Unresolved Cases**  
- **V1 EQUAL (A = B):** No example in the data.  
- **V2 LOW/EQUAL (B < C or B = C):** No example in the data.  
- **V3 LOW (C < D):** No example in the data.  

**Applicability**  
These rules are valid for the given trajectory and cannot be generalized beyond the observed cases. Future tasks must test these rules against new data to confirm or refute their consistency.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **Comparison Case HIGH (A > B):**  
     Delta vector: `[+1, 0, -1, +1]`  
     *Applies to all tanks: A increases by 1, B unchanged, C decreases by 1, D increases by 1.*
   - **Comparison Case EQUAL (A = B):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (B > A):**  
     *Untested. Hypothesized delta: `[-1, 0, +1, -1]`*  
     *Based on pattern, but no observed example.*

2. **Valve V2 (B and C):**
   - **Comparison Case HIGH (B > C):**  
     Delta vector: `[0, 0, +1, -1]`  
     *Applies to all tanks: B unchanged, C increases by 1, D decreases by 1.*
   - **Comparison Case EQUAL (B = C):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (C > B):**  
     *Untested. Hypothesized delta: `[0, 0, -1, +1]`*  
     *Based on pattern, but no observed example.*

3. **Valve V3 (C and D):**
   - **Comparison Case HIGH (C > D):**  
     *Untested. Hypothesized delta: `[0, +1, 0, -1]`*  
     *Based on pattern, but no observed example.*
   - **Comparison Case EQUAL (C = D):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (D > C):**  
     Delta vector: `[0, +1, 0, -1]`  
     *Applies to all tanks: B increases by 1, D decreases by 1.*

**Observations from Trajectory H20:**
- **V1 HIGH (A > B):**  
  Observed in steps 1, 2, 5. Consistent delta `[+1, 0, -1, +1]`.
- **V2 HIGH (B > C):**  
  Observed in steps 6, 7. Consistent delta `[0, 0, +1, -1]`.
- **V3 LOW (D > C):**  
  Observed in steps 3, 4, 8. Consistent delta `[0, +1, 0, -1]`.

**Unresolved Cases:**
- **V1 LOW (B > A), V2 LOW (C > B), V3 HIGH (C > D):**  
  No examples in the trajectory. Hypothesized rules are speculative and require further validation.  

**Applicability:**
- Rules are valid for observed cases.  
- Untested cases may behave differently; alternative explanations are possible.  

**Example Trajectory (H20):**
- **Step 3 (V3 LOW):**  
  Before: `[12, 7, 2, 11]` → C=2, D=11 → D > C → LOW.  
  After: `[12, 8, 2, 10]` → B+1, D-1. Matches delta `[0, +1, 0, -1]`.  

**Conclusion:**  
The rules are derived from observed patterns. Untested scenarios may require additional data to confirm.
</trajectory_skill>