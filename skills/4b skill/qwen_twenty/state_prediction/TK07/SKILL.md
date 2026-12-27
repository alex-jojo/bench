<trajectory_skill id="H01">


**Skill Output:**

Based on the provided trajectory, the following rules are supported for the valves:

1. **Valve V1 (A and B):**
   - **Comparison: HIGH (A > B)** → Delta: `[0, -1]` (A remains unchanged, B decreases by 1).
   - **Comparison: EQUAL (A = B)** → Delta: `[1, 1]` (Both A and B increase by 1).

2. **Valve V2 (B and C):**
   - **Comparison: EQUAL (B = C)** → Delta: `[0, 0]` (B and C remain unchanged).
   - **Comparison: LOW (B < C)** → Delta: `[1, 1]` (B and C increase by 1).

3. **Valve V3 (C and D):**
   - **Comparison: LOW (C < D)** → Delta: `[0, 0]` (C and D remain unchanged).  
   - **Unresolved Case:** In step 2, opening V3 with C=8 and D=10 (LOW) resulted in B decreasing by 1 (from 8 to 7), which contradicts the expected behavior of only affecting C and D. This suggests an inconsistency in the trajectory data or an untested possibility where V3's effect extends beyond its assigned tanks.

**Unresolved Cases:**
- The trajectory for V3 in step 2 (before: [8,8,8,10], after: [8,7,8,10]) shows B changing despite V3 being connected to C and D. This could indicate an error in the data or an alternative rule not captured by the current evidence.

**Supported Rules:**
- V1 and V2's rules are fully validated by the trajectory. V3's rule for LOW is inferred but conflicts with the observed outcome in step 2, leaving it unverified.
</trajectory_skill>

<trajectory_skill id="H02">


The supported rules are:  
- **V1**:  
  - **EQUAL** (A = B): Δ = [1, 1]  
  - **HIGH** (A > B): Δ = [0, -1]  
- **V2**:  
  - **HIGH** (B > C): Δ = [0, -1]  
- **V3**:  
  - **EQUAL** (C = D) or **HIGH** (C > D): Δ = [1, 0]  

Unresolved cases:  
- **V1** when A < B (LOW)  
- **V2** when B < C (LOW)  
- **V3** when C < D (LOW)  

**Trajectory ID H02** confirms these rules for tested cases. For example:  
- V3’s **EQUAL** (C=3, D=3) and **HIGH** (C=3, D=1) both yield Δ = [1, 0].  
- V1’s **EQUAL** (A=9, B=9) and **HIGH** (A=8, B=9) align with Δ = [1, 1] and [0, -1].  
- V2’s **HIGH** (B=9, C=4) matches Δ = [0, -1].  

No evidence rules out alternative explanations for untested cases (e.g., V3’s **LOW** might have a different Δ). The final goal state [11,9,4,1] is achieved via these rules, validating their applicability.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill Output:**

The supported rules for the valves are derived from the trajectory's steps:

1. **V1 (A, B):**  
   - **Comparison Case: HIGH (B > A)**  
     - Delta: `[0, -1, 0, 0]` (B decreases by 1 when B > A).  
     - **Applicable in Step 7** (before: [2,9,5,8], after: [2,8,5,8]).

2. **V2 (B, C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[0, 0, -1, 0]` (C decreases by 1 when B > C).  
     - **Applicable in Steps 2–4** (before: [2,10,9,8]–[2,10,7,8], after: [2,10,8,8]–[2,10,6,8]).  
     - **Unresolved Case:** Step 6 (before: [2,9,5,8], after: [2,9,5,8]) contradicts this rule, as no change occurs despite B > C. This suggests an untested possibility (e.g., a different delta or a cap at zero).

3. **V3 (C, D):**  
   - **Comparison Case: EQUAL (C = D)**  
     - Delta: `[0, 0, +1, 0]` (C increases by 1 when C = D).  
     - **Applicable in Step 1** (before: [2,9,8,8], after: [2,10,9,8]).  
   - **Comparison Case: LOW (C < D)**  
     - Delta: `[0, 0, 0, 0]` (no change when C < D).  
     - **Applicable in Step 5** (before: [2,9,6,8], after: [2,9,6,8]).

**Unresolved Cases:**  
- **V2 in HIGH case (Step 6):** The rule predicts a delta of `[0, 0, -1, 0]` (C decreases by 1), but the after state shows no change. This could indicate an untested edge case (e.g., a cap at zero, or a different delta for this specific comparison).  
- **V3 in LOW case:** The rule holds in Step 5, but no further evidence is provided.  

**Conclusion:**  
The rules are supported by the trajectory's steps where they are consistent. Step 6 introduces an untested possibility for V2 in HIGH case, requiring further data to resolve.
</trajectory_skill>

<trajectory_skill id="H04">


The skill identifies the valve rules based on the trajectory's observed changes. Here's the breakdown:

### Supported Rules:
1. **V1 (A/B):**
   - **HIGH (A > B):** `[0, -1, 0, 0]` (B decreases by 1).
   - **EQUAL (A = B):** `[0, 0, 0, 0]` (no change).
   - **LOW (A < B):** `[0, +1, 0, 0]` (B increases by 1).

2. **V2 (B/C):**
   - **LOW (B < C):** `[-1, +1, -1, 0]` (A decreases by 1, B +1, C -1).
   - **EQUAL (B = C):** `[0, 0, 0, 0]` (no change).
   - **HIGH (B > C):** `[0, +1, -1, 0]` (B +1, C -1).

3. **V3 (C/D):**
   - **HIGH (C > D):** `[+1, 0, +1, 0]` (A +1, C +1).
   - **EQUAL (C = D):** `[0, 0, 0, 0]` (no change).
   - **LOW (C < D):** `[0, 0, -1, 0]` (C -1).

### Applicability:
- **V1** is applied when A and B are compared.
- **V2** is applied when B and C are compared.
- **V3** is applied when C and D are compared.

### Unresolved Cases:
- The **V2** rule for **LOW** (step 2) causes **A** to decrease, which contradicts the problem's assertion that only B/C are affected. This suggests a possible inconsistency in the example or a misinterpretation of the delta vector application.
- **V3**'s **HIGH** rule (step 4) affects **A**, which is not part of its assigned tanks (C/D), indicating a potential error in the example or an exception to the problem's constraints.

### Evidence:
- **Trajectory H04** confirms the rules for V1, V2 (LOW), and V3 (HIGH). The delta vectors are derived from the observed after states.  
- **Unverified possibilities** remain for V2 (HIGH) and V3 (LOW), as the example does not provide sufficient data to confirm these cases.  

This skill reflects the observed patterns but acknowledges unresolved discrepancies in the example.
</trajectory_skill>

<trajectory_skill id="H05">


The skill is derived from the trajectory's steps, where each valve's effect is determined by the comparison of its assigned tanks. The rules are as follows:

1. **V1 (A/B):**  
   - **EQUAL (A = B):** Delta vector `[1, 1, 0, -1]` (A and B increase by 1, D decreases by 1).  
   - **Applies to:** Step 1 (initial state [2,2,2,5] → [3,3,2,4]).  

2. **V2 (B/C):**  
   - **HIGH (B > C):** Delta vector `[0, 0, -1, 0]` (C decreases by 1).  
   - **Applies to:** Steps 2 and 4 (B/C comparisons where B > C).  

3. **V3 (C/D):**  
   - **LOW (C < D):** Delta vector `[0, 0, 0, 0]` (no change).  
   - **Applies to:** Step 3 (C/D comparison where C < D).  

**Unresolved Cases:**  
- **V1:** No data for HIGH (A > B) or LOW (A < B) comparisons.  
- **V2:** No data for EQUAL (B = C) or LOW (B < C) comparisons.  
- **V3:** No data for HIGH (C > D) comparisons.  

**Evidence:**  
- Trajectory ID "H05" confirms the rules for V1 (EQUAL), V2 (HIGH), and V3 (LOW).  
- The delta for V1 in the EQUAL case includes an unexpected change to D, which contradicts the valve's assigned tanks (A/B). This suggests a possible error in the trajectory or rules.  

**Conclusion:**  
The rules are supported by the trajectory's steps, but the V1 delta for D is inconsistent with the valve's assignment. Other comparison cases remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Output:**

Based on trajectory H06, the following rules are inferred for valve changes:

1. **V2 (B/C):**  
   - **Comparison: EQUAL** (B=5, C=5) → Delta: **[-1, 0, 0, 1]**  
     (A decreases by 1, D increases by 1; B/C unchanged).  

2. **V1 (A/B):**  
   - **Comparison: HIGH** (A=9 > B=5) → Delta: **[0, -1, +1, 0]**  
     (B decreases by 1, C increases by 1; A unchanged).  

3. **V3 (C/D):**  
   - **Comparison: LOW** (C=7 < D=8) → Delta: **[0, -1, 0, 0]**  
     (B decreases by 1; C/D unchanged).  

**Supported Rules:**  
- **V2 EQUAL** → [-1, 0, 0, 1]  
- **V1 HIGH** → [0, -1, +1, 0]  
- **V3 LOW** → [0, -1, 0, 0]  

**Unresolved Cases:**  
- **V2 HIGH/LOW:** No evidence in this trajectory.  
- **V1 EQUAL/LOW:** No data for these cases.  
- **V3 HIGH/EQUAL:** No data for these cases.  

**Notes:**  
- The delta for V2 (EQUAL) includes changes to A and D, which contradicts the problem's stated valve assignments (V2 affects B/C only). This may indicate an error in the example or an implicit rule allowing cross-tank effects.  
- The delta for V1 (HIGH) and V3 (LOW) align with the problem's valve assignments but require further validation.  

**Trajectory ID:** H06  
**Observations:**  
- The sequence of valve openings (V2 → V1 → V1 → V3) successfully achieves the goal [9,1,7,8] within budget.  
- Untested scenarios (e.g., V2 HIGH/LOW, V1 EQUAL/LOW) remain unexplored.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill Output:**

The supported rules derived from trajectory H07 are:

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`.  
     *Applies to steps where A < B (e.g., before [0,5,4,6] → after [0,4,4,6]).*

2. **V2 (B/C):**  
   - **Comparison: LOW (B < C)** → Delta: `[-1, +1, -1, 0]`.  
     *Applies to steps where B < C (e.g., before [2,3,6,6] → after [1,4,5,6]).*  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]`.  
     *Applies to steps where B > C (e.g., before [0,4,3,6] → after [0,4,2,6]).*

**Unresolved Cases:**  
- **V1:** No evidence for **HIGH (A > B)** or **EQUAL (A = B)** cases.  
- **V2:** No evidence for **EQUAL (B = C)** case.  
- **V3 (C/D):** No steps involve V3, so its rules are unknown.  

**Evidence:**  
- Trajectory H07 confirms the rules for V1 (LOW) and V2 (LOW/HIGH) in the steps provided.  
- No data exists to infer rules for other cases, as the trajectory does not include V3 or other comparison scenarios for V1/V2.  

**Untested Possibilities:**  
- For V1, **HIGH** or **EQUAL** cases could have different deltas (e.g., [1, +1, 0, 0] for HIGH).  
- For V2, **EQUAL** (B = C) could have a delta like `[0, 0, 0, 0]` or `[0, -1, 0, 0]`.  
- V3’s rules remain entirely unverified.  

**Conclusion:**  
The rules for V1 (LOW) and V2 (LOW/HIGH) are supported by the trajectory, but other cases remain untested and cannot be generalized.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill Output:**  
The trajectory H08 establishes the following rules for valve actions:  

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`.  
     *Example:* When A=8, B=10 (LOW), V1 reduces B by 1 (from 10 → 9).  

2. **V2 (B/C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]`.  
     *Example:* When B=10, C=3 (HIGH), V2 reduces C by 1 (from 3 → 2).  

3. **V3 (C/D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[0, 0, +1, 0]`.  
     *Example:* When C=3, D=3 (EQUAL), V3 increases C by 1 (from 3 → 4).  

**Unresolved Cases:**  
- **V1:** Rules for **EQUAL (A = B)** or **HIGH (A > B)** are untested.  
- **V2:** Rules for **EQUAL (B = C)** or **LOW (B < C)** are untested.  
- **V3:** Rules for **HIGH (C > D)** or **LOW (C < D)** are untested.  

**Evidence:**  
- Step 1 (V3, EQUAL): C increases by 1.  
- Step 2 (V1, LOW): B decreases by 1.  
- Step 3 (V2, HIGH): C decreases by 1.  
- Step 6 (V2, HIGH): C=0 → delta -1 clamped to 0.  

**Note:** The trajectory confirms these rules but does not cover all possible comparisons. Untested cases may have different behavior.
</trajectory_skill>

<trajectory_skill id="H09">


The skill derived from the trajectory **H09** establishes the following rules based on observed valve behaviors:

### Supported Rules:
1. **Valve V2 (B and C):**
   - **Comparison Case: EQUAL (B = C):** Delta vector `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).
   - **Comparison Case: LOW (B < C):** Delta vector `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).

2. **Valve V1 (A and B):**
   - **Comparison Case: HIGH (A > B):** Delta vector `[0, 0, 0, 0]` (no changes).

3. **Valve V3 (C and D):**
   - **Comparison Case: LOW (C < D):** Delta vector `[0, 0, 0, 0]` (no changes).

### Unresolved Cases:
- **Valve V2 (B > C):** No observed steps for this case.
- **Valve V1 (A = B or A < B):** No observed steps for these cases.
- **Valve V3 (C > D or C = D):** No observed steps for these cases.

### Observations:
- **Step 1 (V2, EQUAL):** Delta applied as `[-1, 0, 0, +1]`.
- **Step 8 (V2, LOW):** Delta applied as `[-1, +1, -1, 0]`.
- **Step 3 (V1, HIGH):** Delta applied as `[0, 0, 0, 0]`.
- **Steps 4, 6, 7 (V3, LOW):** Delta applied as `[0, 0, 0, 0]`.

### Notes:
- The delta vectors are applied simultaneously to all four tanks, even though valves are assigned to two tanks. This implies that the delta vector may affect non-target tanks in some cases (e.g., V2 with EQUAL case).
- Unresolved cases cannot be determined from the provided trajectory, as no steps occurred for these scenarios.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Output:**  
The trajectory H10 establishes the following rules for valve effects:  
- **V1 (A/B):** When A > B (HIGH), apply delta `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).  
- **V3 (C/D):**  
  - **C < D (LOW):** Apply `[0, -1, 0, 0]` (B decreases by 1).  
  - **C = D (EQUAL):** Apply `[0, +1, +1, 0]` (B increases by 1, C increases by 1).  
  - **C > D (HIGH):** Apply `[1, -1, +1, 0]` (A increases by 1, B decreases by 1, C increases by 1).  

**Unresolved Cases:**  
- **V2 (B/C):** No trajectory data exists to infer its rules.  
- **Other comparison cases:** The rules for V3 cover all possible comparisons (HIGH, EQUAL, LOW), but V1’s rules are only tested for HIGH.  

**Evidence:**  
- Step 1 (V3, LOW): B decreases by 1.  
- Step 2 (V1, HIGH): B decreases by 1, C increases by 1.  
- Step 3 (V3, EQUAL): B increases by 1, C increases by 1.  
- Step 4 (V3, HIGH): A increases by 1, B decreases by 1, C increases by 1.  

**Untested Possibilities:**  
- V2’s behavior remains unknown.  
- V1’s rules for EQUAL or LOW comparisons are unverified.  

**Conclusion:**  
The rules for V1 and V3 are supported by the trajectory, but V2’s rules and other untested cases require further data.
</trajectory_skill>

<trajectory_skill id="H11">


The skill is derived from the observed trajectory, inferring delta vectors for each valve and comparison case based on the steps provided. 

**Supported Rules:**
1. **V1 (A/B):**  
   - **HIGH (A > B):** Delta = `[0, -1, +1, 0]`  
     (Step 1: A=10, B=6 → A=10, B=5, C=4, D=3)  

2. **V2 (B/C):**  
   - **HIGH (B > C):** Delta = `[0, 0, -1, 0]`  
     (Step 2: B=5, C=4 → B=5, C=3, D=3)  

3. **V3 (C/D):**  
   - **EQUAL (C = D):** Delta = `[0, +1, +1, 0]`  
     (Step 3: C=3, D=3 → B=6, C=4, D=3)  
   - **HIGH (C > D):** Delta = `[1, -1, +1, 0]`  
     (Step 4: C=4, D=3 → A=11, B=5, C=5, D=3)  

**Unresolved Cases:**  
- **V1 (LOW):** No evidence.  
- **V2 (LOW/EQUAL):** No evidence.  
- **V3 (LOW):** No evidence.  

**Key Observations:**  
- The delta vectors apply to all four tanks, even though valves are assigned to two tanks.  
- The comparison between assigned tanks determines the delta, but the delta vector includes changes to unassigned tanks (e.g., V3 affects B in step 3).  
- The trajectory’s steps confirm the rules for HIGH comparisons but leave other cases untested.  

**Conclusion:**  
The rules for HIGH comparisons are supported, but other cases remain unresolved. The delta vectors are applied universally, not restricted to assigned tanks, as per the observed steps.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**  
Based on the trajectory "H12", the following rules are supported:  

1. **Valve V1**:  
   - **Comparison LOW (A < B)**: Delta vector `[0, -1, 0, 0]` (B decreases by 1).  
   - **Comparison EQUAL (A = B)**: Delta vector `[+1, +1, 0, -1]` (A and B increase by 1, D decreases by 1).  

2. **Valve V2**:  
   - **Comparison EQUAL (B = C)**: Delta vector `[-1, -1, 0, +1]` (A and B decrease by 1, D increases by 1).  
   - **Comparison LOW (B < C)**: Delta vector `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  

3. **Valve V3**:  
   - **Comparison LOW (C < D)**: Delta vector `[0, -1, 0, 0]` (B decreases by 1).  

**Unresolved Cases**:  
- **V1**: No data for **HIGH (A > B)**.  
- **V2**: No data for **HIGH (B > C)**.  
- **V3**: No data for **HIGH (C > D)** or **EQUAL (C = D)**.  

**Evidence**:  
- Step 1 (V2, EQUAL): `[6,6,6,10] → [5,6,6,11]` confirms V2's EQUAL delta.  
- Step 2 (V1, LOW): `[5,6,6,11] → [5,5,6,11]` confirms V1's LOW delta.  
- Step 3 (V1, EQUAL): `[5,5,6,11] → [6,6,6,10]` confirms V1's EQUAL delta.  
- Step 4 (V3, LOW): `[6,6,6,10] → [6,5,6,10]` confirms V3's LOW delta.  
- Step 5 (V2, LOW): `[6,5,6,10] → [5,6,5,10]` confirms V2's LOW delta.  

**Untested Possibilities**:  
- **V1 HIGH**: Could result in A or B increasing, or D changing.  
- **V2 HIGH**: Might alter A/B or C/D differently.  
- **V3 HIGH/EQUAL**: May affect B or D in ways not observed.  

**Conclusion**: The rules derived from the trajectory are consistent for the observed cases but require further data to validate other comparison scenarios.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill Output:**

Based on the provided trajectory, the following rules are supported for valve operations:

1. **Valve V3:**
   - **Comparison Case: EQUAL (C = D):**  
     Delta vector: `[0, +1, +1, 0]`  
     *Applies when C and D are equal. Increases B and C by 1, others unchanged.*
   - **Comparison Case: HIGH (C > D):**  
     Delta vector: `[+1, -1, +1, 0]`  
     *Applies when C > D. Increases A and C by 1, decreases B by 1, others unchanged.*

2. **Valve V2:**
   - **Comparison Case: HIGH (B > C):**  
     Delta vector: `[0, 0, -1, 0]`  
     *Applies when B > C. Decreases C by 1, others unchanged.*

3. **Valve V1:**
   - **Comparison Case: HIGH (A > B):**  
     Delta vector: `[0, -1, 0, 0]`  
     *Applies when A > B. Decreases B by 1, others unchanged.*

**Unresolved Cases:**
- **Valve V3** with **LOW (C < D)**: No evidence in the trajectory to determine the delta vector.
- **Valve V2** with **EQUAL (B = C)** or **LOW (B < C)**: No observed cases to infer rules.
- **Valve V1** with **EQUAL (A = B)** or **LOW (A < B)**: No observed cases to infer rules.

**Key Observations:**
- The trajectory shows that valve operations depend on the comparison between the two tanks it controls, with delta vectors determined by the comparison case.
- The failure (reward 0) does not invalidate individual steps but indicates the goal `[6,6,7,2]` was not achieved, possibly due to untested rules or incorrect application of deltas in later steps.

**Notes:**
- The delta vectors are applied to all four tanks simultaneously, even if only two tanks are controlled by the valve. This may reflect a fixed rule structure not tied to tank assignments.
- Unobserved cases (e.g., V3 with LOW) remain untested and cannot be generalized from the given data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

**Rules Inferred:**

1. **Valve V2 (B and C):**  
   - **Comparison EQUAL**: Delta vector `[-1, 0, 0, +1]` (applies to steps 2 and 6).  
   - **Comparison LOW**: Delta vector `[0, +1, -1, 0]` (applies to step 1).  
     *Note: Step 5 (V2, LOW) contradicts this, suggesting possible inconsistency or error in the data.*  

2. **Valve V3 (C and D):**  
   - **Comparison LOW**: Delta vector `[0, -1, 0, 0]` (applies to steps 4, 7).  
     *Note: Step 3 (V3, LOW) shows delta `[0, 0, 0, 0]`, conflicting with this rule.*  

**Unresolved Cases:**  
- **V2, LOW**: Step 5 (before: [3,2,3,5], after: [2,2,2,5]) shows delta `[ -1, 0, -1, 0 ]`, conflicting with step 1's `[0, +1, -1, 0]`. This suggests the rule for V2, LOW may vary, or the data contains errors.  
- **V3, LOW**: Step 3 (before: [3,2,3,5], after: [3,2,3,5]) shows no change, conflicting with step 4's `[0, -1, 0, 0]`. This indicates potential inconsistency in the rules for V3, LOW.  

**Supported Rules:**  
- V2, EQUAL → `[-1, 0, 0, +1]` (steps 2, 6).  
- V3, LOW → `[0, -1, 0, 0]` (steps 4, 7).  

**Untested Possibility:**  
- The delta for V2, LOW may depend on additional factors (e.g., tank A's value), as step 5 shows a change in A (from 3 → 2) not reflected in step 1.  

**Evidence from Trajectory H14:**  
- Steps 2, 6 confirm V2, EQUAL → `[-1, 0, 0, +1]`.  
- Steps 4, 7 confirm V3, LOW → `[0, -1, 0, 0]`.  
- Steps 1 and 5 for V2, LOW show conflicting deltas, indicating unresolved ambiguity.  

**Conclusion:**  
The rules for V2, EQUAL and V3, LOW are supported by the trajectory. However, inconsistencies in V2, LOW and V3, LOW suggest further data or clarification is needed.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# Skill: Valve Delta Rules Inferred from Trajectory

## Supported Rules
1. **V1 (A/B)**:  
   - **LOW (A < B)**: Delta `[0, -1, 0, 0]` (B decreases by 1).  
   - **EQUAL (A = B)**: Not observed in this trajectory.  
   - **HIGH (A > B)**: Not observed in this trajectory.  

2. **V2 (B/C)**:  
   - **LOW (B < C)**: Delta `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
   - **EQUAL (B = C)**: Delta `[0, -1, 0, 0]` (B decreases by 1).  
   - **HIGH (B > C)**: Not observed in this trajectory.  

3. **V3 (C/D)**:  
   - **HIGH (C > D)**: Delta `[0, 0, +1, 0]` (C increases by 1).  
   - **LOW (C < D)**: Not observed in this trajectory.  
   - **EQUAL (C = D)**: Not observed in this trajectory.  

## Unresolved Cases
- **V1 in HIGH or EQUAL**: No evidence from the trajectory.  
- **V2 in HIGH**: No evidence.  
- **V3 in LOW or EQUAL**: No evidence.  
- **Fourth Step (V3 in HIGH)**: The after-state shows A increases by 1, conflicting with the delta `[0, 0, +1, 0]`. This suggests a possible error in the step or an untested rule where V3 affects A in HIGH cases.  

## Evidence-Based Applicability
- **V1 in LOW**: Confirmed in steps 1–2 and 7.  
- **V2 in LOW**: Confirmed in steps 3 and 5.  
- **V2 in EQUAL**: Confirmed in step 6.  
- **V3 in HIGH**: Confirmed in steps 8 and (possibly) 4 (with an inconsistency).  

## Untested Possibilities
- **V1 in HIGH or EQUAL**: No observations.  
- **V2 in HIGH**: No observations.  
- **V3 in LOW or EQUAL**: No observations.  
- **V3 in HIGH affecting A**: The fourth step's after-state suggests this, but it contradicts the assigned valve logic.  

## Notes
The fourth step's after-state for V3 in HIGH case is inconsistent with the assigned valve logic, indicating a potential error in the trajectory or an unaccounted rule. The derived rules are based on the majority of observed steps, but untested cases remain unresolved.  
```
</trajectory_skill>

<trajectory_skill id="H16">


**Skill Output:**  
Based on trajectory H16, the following rules are supported:  

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`  
     *Applies to steps 2 and 3 (before: [6,9,7,9] → after: [6,8,7,9]; before: [6,8,7,9] → after: [6,7,7,9]).*  

2. **V2 (B/C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]`  
     *Applies to step 1 (before: [6,9,8,9] → after: [6,9,7,9]).*  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, 0, 0, +1]`  
     *Applies to step 4 (before: [6,7,7,9] → after: [5,7,7,10]).*  

**Unresolved Cases:**  
- **V1** in **HIGH (A > B)** or **EQUAL (A = B)** cases (no evidence in H16).  
- **V3 (C/D)** (no steps in H16).  
- **V2** in **LOW (B < C)** cases (no evidence in H16).  

**Evidence Rules Out:**  
- **V2** in **HIGH** case does not affect D (confirmed by step 1).  
- **V2** in **EQUAL** case does not affect B/C (confirmed by step 4).  

**Notes:**  
- The delta vectors are applied simultaneously to all tanks, even if the valve is assigned to only two.  
- Trajectory H16 provides no data for V1 in HIGH/EQUAL or V3, leaving these cases untested.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill Output:**  
Based on the trajectory, the following rules are supported:  
- **V1 (A/B):** When **HIGH** (A > B), delta = [0, -1, 0, 0].  
- **V2 (B/C):** When **HIGH** (B > C), delta = [0, 0, -1, 0].  
- **V3 (C/D):** When **EQUAL** (C = D), delta = [0, +1, +1, 0]; when **HIGH** (C > D), delta = [1, -1, +1, 0].  

**Unresolved Cases:**  
- **V1** in **EQUAL** (A = B) or **LOW** (A < B).  
- **V2** in **EQUAL** (B = C) or **LOW** (B < C).  
- **V3** in **LOW** (C < D).  

**Evidence:**  
- Trajectory ID: H17.  
- Steps 1–5 confirm rules for V1 (HIGH), V2 (HIGH), and V3 (EQUAL, HIGH).  
- No evidence for other comparison cases (e.g., V3 in LOW, V1/EQUAL, V2/EQUAL).  

**Note:** Untested cases remain possible but cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
## Skill: Valve Delta Rules for [A,B,C,D] Tanks

### Supported Rules
1. **V1 (A,B):**
   - **EQUAL (A=B):** Delta [1, 1, 0, -1]
   - **HIGH (A>B):** Delta [0, -1, 1, 0]

2. **V3 (C,D):**
   - **HIGH (C>D):** Delta [0, -1, 1, 0]

3. **V2 (B,C):**
   - **LOW (B<C):** Delta [0, 1, -1, 0]

### Applicability
- **V1** is triggered when comparing A and B. Delta applies to all tanks, but only A and B are directly affected by the comparison.
- **V3** is triggered when comparing C and D. Delta applies to all tanks, but only C and D are directly affected by the comparison.
- **V2** is triggered when comparing B and C. Delta applies to all tanks, but only B and C are directly affected by the comparison.

### Unresolved Cases
- **V3's HIGH case** causes a delta of [0, -1, 1, 0], which affects B (not assigned to V3), but this is consistent with the trajectory's observed changes.
- **V1's EQUAL case** causes a delta of [1, 1, 0, -1], which affects D (not assigned to V1), but this is consistent with the trajectory's observed changes.

### Evidence
- **Trajectory H18** confirms the delta vectors for V1, V3, and V2 in their respective comparison cases.
- **Unverified**: The delta for V3 in HIGH case might also affect B, but this is supported by the trajectory's steps.
```
</trajectory_skill>

<trajectory_skill id="H19">


**Skill Output:**

Based on the provided trajectories, the following rules are supported for valve operations:

1. **V2 (B and C):**  
   - **Comparison: LOW (B < C)** → Delta: `[0, +1, -1, 0]`.  
     *Example:* Before `[4, 2, 10, 6]`, after `[3, 3, 9, 6]` (B increases by 1, C decreases by 1).

2. **V3 (C and D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, +1, 0]`.  
     *Example:* Before `[3, 3, 9, 6]`, after `[4, 2, 10, 6]` (C increases by 1, D unchanged).  
     *Note:* The after-state change in A and B here is inconsistent with the rule, suggesting a possible data error.

3. **V1 (A and B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[+1, -1, 0, 0]`.  
     *Example:* Before `[4, 2, 10, 6]`, after `[5, 0, 12, 6]` (A increases by 1, B decreases by 2).  
     *Note:* The B decrease of 2 violates the allowed delta range (-1, 0, +1), indicating a possible data inconsistency.

**Unresolved Cases:**  
- **V2:** No data for EQUAL or HIGH comparisons (B = C or B > C).  
- **V3:** No data for EQUAL or LOW comparisons (C = D or C < D).  
- **V1:** No data for EQUAL or LOW comparisons (A = B or A < B).  

**Un-tested Possibilities:**  
- **V2:** Rules for EQUAL or HIGH comparisons (B = C or B > C) are not confirmed.  
- **V3:** Rules for EQUAL or LOW comparisons (C = D or C < D) are not confirmed.  
- **V1:** Rules for EQUAL or LOW comparisons (A = B or A < B) are not confirmed.  

**Evidence Rules Out:**  
- The rule for V3 in HIGH comparison (C > D) is confirmed, but the inconsistency in A/B changes in step 2 suggests potential data errors.  
- The rule for V1 in HIGH comparison (A > B) is partially supported but conflicts with the allowed delta range in step 4.  

**Conclusion:**  
The rules for V2 and V3 in specific comparison cases are supported by the trajectories, but unresolved cases and data inconsistencies remain. Future steps require validation of these rules and clarification of conflicting data.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill Output:**  
The supported rules for valve operations are derived from the trajectory "H20" (ID: H20).  

1. **Valve V1 (A-B):**  
   - **Comparison: HIGH (A > B):** Delta vector `[0, -1, +1, 0]`.  
     - Example: Step 2 (before [9,4,4,7], after [9,3,5,7]).  

2. **Valve V2 (B-C):**  
   - **Comparison: EQUAL (B = C):** Delta vector `[-1, 0, 0, +1]`.  
     - Example: Step 1 (before [10,4,4,6], after [9,4,4,7]).  
   - **Comparison: LOW (B < C):** Delta vector `[-1, +1, -1, 0]`.  
     - Example: Step 3 (before [9,3,5,7], after [8,4,4,7]).  

3. **Valve V3 (C-D):**  
   - **Comparison: LOW (C < D):** Delta vector `[0, -1, 0, 0]`.  
     - Example: Step 4 (before [8,4,4,7], after [8,3,4,7]).  

**Unresolved Cases:**  
- **V1:** No data for EQUAL (A = B) or LOW (A < B).  
- **V2:** No data for HIGH (B > C).  
- **V3:** No data for EQUAL (C = D) or HIGH (C > D).  

**Evidence:**  
- Trajectory H20 confirms the rules for V1 (HIGH), V2 (EQUAL, LOW), and V3 (LOW).  
- No evidence rules out alternative scenarios for unresolved cases.  

**Conclusion:**  
The rules for V1 (HIGH), V2 (EQUAL, LOW), and V3 (LOW) are supported by the trajectory. Other cases remain untested and cannot be generalized.
</trajectory_skill>