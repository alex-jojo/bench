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