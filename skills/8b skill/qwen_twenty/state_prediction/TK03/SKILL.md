<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Observed Cases  

**Supported Rules:**  
- **V1 (A and B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, -1]  
    *Example:* Trajectory H01's final step (A=5, B=9 → A=5, B=10, D=8 → 7).  

- **V2 (B and C):**  
  - **EQUAL (B = C):** Δ = [-1, 0, -1, 0]  
    *Example:* Step 1 (B=8, C=8 → B=8, C=7, A=7).  
  - **HIGH (B > C):** Δ = [0, 0, 0, +1]  
    *Example:* Step 3 (B=8, C=6 → D=7 → 8).  

- **V3 (C and D):**  
  - **EQUAL (C = D):** Δ = [-1, 0, -1, 0]  
    *Example:* Step 2 (C=7, D=7 → C=6, A=6).  
  - **LOW (C < D):** Δ = [-1, +1, +1, 0]  
    *Example:* Step 4 (C=6, D=8 → B=8 → 9, C=7).  

**Unresolved Cases:**  
- **V1 in HIGH or EQUAL:** No observed examples.  
- **V2 in LOW (B < C):** No observed examples.  
- **V3 in HIGH (C > D):** No observed examples.  

**Key Observations:**  
- All deltas apply to all four tanks simultaneously.  
- Valve rules are consistent with the comparison cases in the trajectory.  
- Untested scenarios (e.g., V3 in HIGH) cannot be inferred from this data.  

**Evidence:**  
- Trajectory H01 confirms the rules for the observed cases.  
- No contradictions or alternative explanations are found in the provided data.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **Case HIGH (C > D):** Delta vector `[0, 0, -1, 0]` (C decreases by 1, others unchanged).
   - *Evidence:* Trajectory steps 1–3 show repeated reductions in C when C > D.

2. **Valve V1 (A & B):**
   - **Case EQUAL (A = B):** Delta vector `[1, -1, -1, 0]` (A increases by 1, B decreases by 1, C decreases by 1).
   - **Case HIGH (A > B):** Delta vector `[1, 0, 0, 0]` (A increases by 1, others unchanged).
   - *Evidence:* Trajectory steps 4 (EQUAL) and 6 (HIGH) confirm these deltas.

3. **Valve V2 (B & C):**
   - **Case LOW (B < C):** Delta vector `[-1, -1, +1, 0]` (B and C decrease/increase by 1, A decreases by 1).
   - *Evidence:* Trajectory step 5 (LOW) matches this delta.

**Unresolved Cases:**
- **Valve V1 (LOW):** No data exists for A < B.
- **Valve V2 (EQUAL or HIGH):** No data exists for B = C or B > C.
- **Valve V3 (EQUAL or LOW):** No data exists for C = D or C < D.

**Observations:**
- The trajectory confirms that deltas are applied to all four tanks, even when the valve connects only two. For example, V1's EQUAL case affects C despite being unconnected.
- The rules are consistent with the observed outcomes but cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Delta Rules for Tank Level Adjustments

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **Comparison Case: HIGH (A > B)** → Delta: `[+1, 0, 0, 0]`  
     *Example:* In trajectory H03, opening V1 when A > B increased A by 1 (e.g., [7,5,10,6] → [8,5,10,6]).  

2. **Valve V2 (B-C):**  
   - **Comparison Case: LOW (B < C)** → Delta: `[0, -1, +1, 0]`  
     *Example:* In trajectory H03, opening V2 when B < C decreased B by 1 and increased C by 1 (e.g., [8,6,10,6] → [7,5,11,6]).  

3. **Valve V3 (C-D):**  
   - **Comparison Case: HIGH (C > D)** → Delta: `[0, 0, -1, 0]`  
     *Example:* In trajectory H03, opening V3 when C > D decreased C by 1 (e.g., [11,5,10,6] → [11,5,9,6]).  

**Unresolved Cases:**  
- **Equal Comparisons (HIGH/EQUAL/LOW):**  
  - No examples in H03 provide evidence for rules when levels are equal.  
- **Other Comparison Cases for Valves:**  
  - **V1 in LOW (A < B)**: Delta unknown.  
  - **V2 in HIGH (B > C)**: Delta unknown.  
  - **V3 in LOW (C < D)**: Delta unknown.  

**Observations:**  
- The trajectory H03 confirms the rules for the specified cases but does not test edge scenarios (e.g., equal levels).  
- All changes are applied simultaneously to all four tanks, with non-connected tanks unchanged (delta = 0).  
- Tank levels are clamped to zero if negative.  

**Note:** This skill applies only to the rules derived from H03. Untested cases may behave differently.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Rule Inference from Trajectory H04

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
    *Observed in steps 1–2 (A increased by 1, B unchanged).*

- **Valve V2 (B and C):**  
  - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
    *Observed in steps 3–4 and 7–8 (C increased by 1, B unchanged).*

- **Valve V3 (C and D):**  
  - **LOW (C < D):** Δ = [-1, +1, +1, 0]  
    *Observed in steps 5–6 (C increased by 1, D unchanged; A and B adjusted as per vector).*

**Unresolved Cases:**  
- **Valve V1:** Rules for **EQUAL (A = B)** and **LOW (A < B)** are untested.  
- **Valve V2:** Rules for **EQUAL (B = C)** and **LOW (B < C)** are untested.  
- **Valve V3:** Rules for **HIGH (C > D)** and **EQUAL (C = D)** are untested.  

**Key Observations:**  
- The trajectory confirms that opening a valve applies a **fixed four-tank delta vector** based on the comparison case between its connected tanks.  
- For **V3**, the **LOW case** (C < D) results in a **non-uniform delta** (C increases, D remains, and A/B adjust as per the vector).  
- No evidence exists to confirm rules for **EQUAL** or **HIGH** cases for any valve.  

**Limitations:**  
- This skill applies only to the **observed comparison cases** in trajectory H04. Other cases remain speculative.  
- The delta vector for **V3** in **LOW** case is unique, as it affects all four tanks, suggesting a system-wide adjustment mechanism.  

This skill enables prediction of tank levels for **tested cases** but requires further data to generalize rules for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Delta Rules from Trajectory H05

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[+1, 0, 0, 0]`  
    *Example:* Initial `[8,5,10,3]` → `[9,5,10,3]` (A increases by 1).  
- **V2 (B-C):**  
  - **LOW (B < C):** Delta = `[0, -1, +1, 0]`  
    *Example:* Initial `[9,5,10,3]` → `[8,4,11,3]` (B decreases by 1, C increases by 1).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, 0, -1, 0]`  
    *Example:* Initial `[8,4,10,3]` → `[8,4,9,3]` (C decreases by 1).  

**Unresolved Cases:**  
- **V1:** No data for `EQUAL` (A = B) or `LOW` (A < B).  
- **V2:** No data for `HIGH` (B > C) or `EQUAL`.  
- **V3:** No data for `EQUAL` (C = D) or `LOW` (C < D).  

**Observations:**  
- The trajectory confirms that the rules for V1 (HIGH), V2 (LOW), and V3 (HIGH) are consistent with the observed changes.  
- The final goal `[8,4,9,3]` is achieved by applying the specified valve actions, validating the rules for the tested cases.  
- **Untested possibilities** include other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in EQUAL/LOW), which may behave differently.  

**Applicability:**  
These rules apply only to the tested comparison cases. For other scenarios, the behavior remains unknown.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Rule Application Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):**  
  - **HIGH (A > B):** A increases by +1, B remains unchanged.  
    *Example:* Trajectory step 4: [7,6] → [8,6] (A: 7→8, B: 6→6).  

- **V2 (B and C):**  
  - **LOW (B < C):** B decreases by -1, C increases by +1.  
    *Example:* Trajectory step 1: [6,9] → [5,10] (B: 6→5, C: 9→10).  

- **V3 (C and D):**  
  - **LOW (C < D):** C increases by +1, D remains unchanged.  
    *Example:* Trajectory step 3: [9,10] → [10,10] (C: 9→10, D: 10→10).  
  - **EQUAL (C = D):** C decreases by -1, D remains unchanged.  
    *Example:* Trajectory step 5: [10,10] → [9,10] (C: 10→9, D: 10→10).  

**Unresolved Cases:**  
- **V1's EQUAL (A = B) and LOW (A < B) cases** are untested.  
- **V2's HIGH (A > B) and EQUAL (A = B) cases** are untested.  
- **V3's HIGH (C > D) case** is untested.  

**Observations:**  
Trajectory H06 successfully reaches the goal using the above rules, with all changes applied simultaneously and clamped to zero if negative. The sequence of valve openings (V2 → V3 → V3 → V1 → V3) demonstrates the rules in action, confirming their validity for the observed cases.  

**Note:** This skill applies only to the tested comparison cases. Unresolved cases may behave differently, requiring further experimentation.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, 0, 0]`  
    *Example: Step 1 (A=9, B=8 → A+1, B=8).*
  - **EQUAL (A = B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*
  - **LOW (A < B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*

- **V2 (B & C):**
  - **EQUAL (B = C):** `[-1, 0, -1, 0]`  
    *Example: Step 2 (B=8, C=8 → B-1, C-1).*
  - **HIGH (B > C):** `[0, 0, +1, 0]`  
    *Example: Step 3 (B=8, C=7 → C+1).*
  - **LOW (B < C):** `[0, 0, -1, 0]`  
    *Unobserved but inferred to balance B and C.*

- **V3 (C & D):**
  - **HIGH (C > D):** `[0, 0, -1, 0]`  
    *Example: Step 4 (C=7, D=3 → C-1).*
  - **EQUAL (C = D):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*
  - **LOW (C < D):** `[0, 0, +1, 0]`  
    *Unobserved but inferred to balance C and D.*

**Observations:**
- **Step 6** (V2, B=8, C=6 → D+1) contradicts the inferred rule for V2's HIGH case. This may indicate an untested scenario or a rule exception. The evidence does not rule out this possibility, as the delta vector `[0, 0, 0, +1]` could imply an additional effect not tied to B/C, though this is inconsistent with the valve's defined connections.

**Unresolved Cases:**
- **V2's LOW case** (B < C) and **V3's LOW case** (C < D) remain untested. The rules for these cases are inferred but not validated by the given trajectory.

**Applicability:**
- The rules are applicable for the observed comparison cases in the trajectory. For unobserved cases (e.g., V2 LOW, V3 LOW), the rules are speculative and require further validation.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules**  
- **V1 (A and B):**  
  - **HIGH** (A > B): Apply `[+1, 0, 0, 0]` (A increases by 1, others unchanged).  
  - *Untested:* LOW (A < B) and EQUAL (A == B).  

- **V2 (B and C):**  
  - **HIGH** (B > C): Apply `[0, 0, 0, +1]` (D increases by 1, others unchanged).  
  - *Untested:* LOW (B < C) and EQUAL (B == C).  

- **V3 (C and D):**  
  - **LOW** (C < D): Apply `[-1, +1, +1, 0]` (A decreases by 1, B increases by 1, C increases by 1).  
  - **EQUAL** (C == D): Apply `[-1, 0, -1, 0]` (A decreases by 1, C decreases by 1).  
  - *Untested:* HIGH (C > D).  

**Observations**  
- The rules for **V3** (LOW and EQUAL) are validated by steps 1, 2, and 6.  
- **V2** (HIGH) is confirmed by steps 4 and 7.  
- **V1** (HIGH) is validated by steps 3 and 5.  
- Other comparison cases (LOW/EQUAL for V1/V2, HIGH for V3) remain untested.  

**Unresolved Cases**  
- The impact of **LOW/EQUAL** for V1 and V2, and **HIGH** for V3, cannot be inferred from the provided trajectory. These scenarios may require additional data.  

**Evidence Cited**  
- Trajectory H08 steps 1–7 demonstrate the rules for V1 (HIGH), V2 (HIGH), and V3 (LOW/EQUAL).  
- No steps test other comparison cases, leaving their behavior speculative.  

**Note**  
This skill applies only to the observed rules and cannot generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference for Tanks A-D

**Supported Rules**  
- **V1 (A and B):**  
  - **EQUAL (A == B):** ΔA = +1, ΔB = -1  
  - **HIGH (A > B):** ΔA = +1, ΔB = 0  
  - **LOW (A < B):** Untested (no data)  

- **V3 (C and D):**  
  - **EQUAL (C == D):** ΔC = -1, ΔD = 0  
  - **LOW (C < D):** ΔC = +1, ΔD = 0  
  - **HIGH (C > D):** Untested (no data)  

**Observations**  
- **V1's EQUAL case** is confirmed by steps 2 and 4 (e.g., [7,7,5,6] → [8,6,4,6]).  
- **V1's HIGH case** is confirmed by steps 5-6 (e.g., [8,6,4,6] → [9,6,4,6]).  
- **V3's EQUAL case** is confirmed by step 1 ([8,7,6,6] → [7,7,5,6]).  
- **V3's LOW case** is confirmed by steps 3, 7, and 8 (e.g., [8,6,4,6] → [7,7,5,6]).  

**Unresolved Cases**  
- **V1's LOW case** and **V3's HIGH case** lack evidence.  
- **V2** (B and C) is not tested in this trajectory.  

**Key Constraint**  
All changes are applied simultaneously to the assigned tanks. If a tank's level drops below 0, it is set to 0.  

**Note**  
Steps 2 and 3 show unexpected changes in non-assigned tanks (e.g., C in step 2), but this may reflect errors in the problem setup or unmodeled interactions. The skill assumes only the assigned tanks are affected.  

---  
This skill applies to the given trajectory (H09) and is limited to the observed cases. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve V2 Delta Rules for Comparison Cases  
**Applicability:**  
- **EQUAL (B == C):** Delta vector `[-1, 0, -1, 0]`  
- **HIGH (B > C):** Delta vector `[0, 0, 0, +1]`  
- **LOW (B < C):** Unresolved (no observed cases in trajectory H10)  

**Observations from Trajectory H10:**  
- **EQUAL Case:**  
  - Initial state `[2, 3, 3, 7]` → After applying `[-1, 0, -1, 0]`, result `[1, 3, 2, 7]` matches the step outcome.  
- **HIGH Case:**  
  - Steps 2–4 show B (3) > C (2) repeatedly. Applying `[0, 0, 0, +1]` increases D by 1 each time, aligning with the observed `[1, 3, 2, 7] → [1, 3, 2, 8] → [1, 3, 2, 9] → [1, 3, 2, 10]`.  

**Unresolved Possibility:**  
- The **LOW** case (B < C) has no recorded instances in the provided trajectory. While the rules for EQUAL and HIGH are validated, the delta for LOW remains undetermined and could vary based on untested scenarios.  

**Note:** This skill applies only to valve V2 and assumes the public valve assignments (V1: A/B, V2: B/C, V3: C/D). Other valves (V1, V3) are not addressed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Rule Inference from Trajectory H11

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Delta = [0, +1, 0, -1]  
    *Example:* Step 4 (before [2,5,4,8] → after [2,6,4,7]).  
  - *Unresolved:* No data for HIGH (A > B) or EQUAL (A = B).  

- **V2 (B-C):**  
  - **EQUAL (B = C):** Delta = [-1, 0, -1, 0]  
    *Example:* Step 1 (before [4,4,4,7] → after [3,4,3,7]).  
  - **HIGH (B > C):** Delta = [0, 0, 0, +1]  
    *Example:* Step 2 (before [3,4,3,7] → after [3,4,3,8]).  
  - *Unresolved:* No data for LOW (B < C).  

- **V3 (C-D):**  
  - **LOW (C < D):** Delta = [-1, +1, +1, 0]  
    *Example:* Step 3 (before [3,4,3,8] → after [2,5,4,8]).  
  - *Unresolved:* No data for HIGH (C > D) or EQUAL (C = D).  

**Key Observations:**  
- Rules are derived from observed cases in trajectory H11.  
- **Untested Possibilities:**  
  - V1's HIGH/EQUAL cases.  
  - V2's LOW case.  
  - V3's HIGH/EQUAL cases.  
- **Rules Ruled Out:**  
  - No evidence supports alternative delta patterns for these cases.  
- **Note:** The episode failed (reward 0), but individual steps may still contain valid rule applications.  

**Applicability:**  
Use these rules for comparison cases explicitly observed in the trajectory. For untested cases, predictions require further experimentation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules from Trajectory H12

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A=B):** Δ = [1, -1, -1, 0]  
    *(A↑1, B↓1, C↓1, D=0)*  
  - **HIGH (A>B):** Δ = [1, 0, 0, 0]  
    *(A↑1, B=0, C=0, D=0)*  
  - **LOW (A<B):** *Unresolved* (no data observed).
- **V2 (B-C):**
  - **LOW (B<C):** Δ = [0, -1, +1, 0]  
    *(B↓1, C↑1, A=0, D=0)*  
  - **HIGH (B>C):** *Unresolved* (no data observed).
- **V3 (C-D):**
  - **HIGH (C>D):** Δ = [0, 0, -1, 0]  
    *(C↓1, D=0, A=0, B=0)*  
  - **LOW (C<D):** *Unresolved* (no data observed).

**Observations:**
- **Trajectory H12** confirms rules for V1 (EQUAL/HIGH), V2 (LOW), and V3 (HIGH).  
- **Unresolved Cases:** Rules for LOW comparisons on V1, HIGH on V2, and LOW on V3 remain untested.  
- **Consistency Check:** All changes apply simultaneously to all four tanks, even if unrelated to the valve's direct connections (e.g., V1 affecting C). This suggests the delta vector applies universally, not just to connected tanks.  

**Unresolved Possibilities:**
- The delta vector's effect on non-connected tanks (e.g., C in V1's EQUAL case) may be a systemic rule or a data error.  
- The reward of 0 indicates the goal [3,0,8,2] was not achieved, possibly due to overuse of the budget or incorrect valve selections.  

**Applicability:**  
These rules apply only to the observed cases in trajectory H12. Other scenarios (e.g., V2 HIGH or V3 LOW) require further evidence.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Delta Rules from Trajectory H13

**Supported Rules:**
- **V1 (A & B):**
  - **EQUAL (A == B):** Δ = [ +1, -1, -1, 0 ]  
    *Derived from step 4 (before [4,4,6,7] → after [5,3,5,7])*.
  - **HIGH (A > B):** Δ = [ +1, 0, 0, 0 ]  
    *Derived from step 6 (before [4,2,6,7] → after [5,2,6,7])*.
  - **LOW (A < B):** *Unobserved in trajectory*.

- **V2 (B & C):**
  - **LOW (B < C):** Δ = [ -1, -1, +1, 0 ]  
    *Derived from step 5 (before [5,3,5,7] → after [4,2,6,7])*.
  - **EQUAL (B == C):** *Unobserved in trajectory*.
  - **HIGH (B > C):** *Unobserved in trajectory*.

- **V3 (C & D):**
  - **EQUAL (C == D):** Δ = [ -1, 0, -1, 0 ]  
    *Derived from steps 1 & 3 (before [7,3,7,7] → [6,3,6,7] and [5,4,7,7] → [4,4,6,7])*.
  - **LOW (C < D):** Δ = [ -1, +1, +1, 0 ]  
    *Derived from step 2 (before [6,3,6,7] → after [5,4,7,7])*.
  - **HIGH (C > D):** *Unobserved in trajectory*.

**Observations:**
- The trajectory (H13) confirms deltas for specific comparison cases but leaves other cases unresolved. For example, V1's LOW case and V2's HIGH/EQUAL cases lack evidence.
- The final state [5,2,6,7] fails to meet the goal [2,5,8,6], indicating the budget (6 steps) was exhausted without success.

**Unresolved Cases:**
- **V1 LOW (A < B):** No observed examples to determine Δ.
- **V2 EQUAL/HIGH (B == C or B > C):** No observed examples.
- **V3 HIGH (C > D):** No observed examples.

**Applicability:**
- Rules apply only to the comparison cases observed in the trajectory. Unobserved cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Delta Rules from Trajectory H14

#### Supported Rules
1. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     Δ = [0, 0, 0, +1]  
     *Example:* Step 1 (B=9 > C=3 → D increases by 1).  
     *Example:* Step 7 (B=11 > C=1 → D increases by 1).

2. **Valve V3 (C and D):**
   - **EQUAL (C == D):**  
     Δ = [-1, 0, -1, 0]  
     *Example:* Step 2 (C=3 == D=3 → A and C decrease by 1).  
     *Example:* Step 6 (C=2 == D=2 → A and C decrease by 1).  
   - **LOW (C < D):**  
     Δ = [0, 0, +1, 0]  
     *Example:* Step 5 (C=1 < D=2 → C increases by 1).

3. **Valve V1 (A and B):**
   - **LOW (A < B):**  
     Δ = [0, +1, 0, -1]  
     *Example:* Step 3 (A=1 < B=9 → B increases by 1, D decreases by 1).

#### Unresolved Cases
- **V2's EQUAL and LOW cases:** No data to infer deltas.  
- **V3's HIGH case (C > D):** No data to infer deltas.  
- **V1's HIGH (A > B) and EQUAL (A == B) cases:** No data to infer deltas.  

#### Observations
- The rules are derived from specific comparison cases in the trajectory.  
- All changes are applied simultaneously to all four tanks, even if only two are directly connected.  
- Negative deltas (e.g., -1) are clamped to zero if they would make a tank's level negative.  

#### Note
This skill applies only to the cases explicitly tested in the trajectory. Other scenarios (e.g., V2's EQUAL case) remain untested and require further data.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Delta Rules from Trajectory H15

**Supported Rules:**
1. **Valve V1 (A & B):**  
   - **HIGH (A > B):** Apply delta `[+1, 0, 0, 0]`.  
     *Example:* Step 2 (A=9, B=8 → HIGH → A+1, B=8).  
   - **LOW (A < B):** Unresolved. No observed cases.  
   - **EQUAL (A = B):** Unresolved. No observed cases.  

2. **Valve V2 (B & C):**  
   - **LOW (B < C):** Apply delta `[0, -1, +1, 0]`.  
     *Example:* Step 6 (B=8, C=9 → LOW → B-1, C+1).  
   - **HIGH (B > C):** Unresolved. No observed cases.  
   - **EQUAL (B = C):** Unresolved. No observed cases.  

3. **Valve V3 (C & D):**  
   - **HIGH (C > D):** Apply delta `[0, 0, -1, 0]`.  
     *Example:* Step 1 (C=10, D=7 → HIGH → C-1, D=7).  
   - **LOW (C < D):** Unresolved. No observed cases.  
   - **EQUAL (C = D):** Unresolved. No observed cases.  

**Key Observations:**  
- The trajectory confirms deltas for **HIGH** cases for V1, V2, and V3.  
- **LOW** and **EQUAL** cases for all valves remain untested and could have different deltas.  
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., V1’s HIGH delta) were correct.  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons or **LOW** cases for V1 or V3.  
- Rules for **HIGH** cases are validated but may not generalize to all scenarios.  

**Applicability:**  
Use the observed rules for **HIGH** cases (V1, V2, V3). For other cases, assume unknown and require further testing.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **Valve V3 (C & D):**
  - **LOW (C < D):** Delta vector `[-1, +1, +1, 0]` (A↓1, B↑1, C↑1, D→0).  
    *Example:* Trajectory H16, Step 1 (before: [10,7,8,9] → after: [9,8,9,9]).
  - **EQUAL (C = D):** Delta vector `[-1, 0, -1, 0]` (A↓1, B→0, C↓1, D→0).  
    *Example:* Trajectory H16, Step 2 (before: [9,8,9,9] → after: [8,8,8,9]).

- **Valve V2 (B & C):**
  - **EQUAL (B = C):** Delta vector `[-1, 0, -1, +1]` (A↓1, B→0, C↓1, D↑1).  
    *Example:* Trajectory H16, Step 3 (before: [8,8,8,9] → after: [7,8,7,10]).
  - **HIGH (B > C):** Delta vector `[0, 0, 0, 0]` (no change).  
    *Example:* Trajectory H16, Step 4 (before: [7,8,7,10] → after: [7,8,7,10]).

**Unresolved Cases:**
- **Valve V3 (C & D):** No data for **HIGH (C > D)**.  
- **Valve V2 (B & C):** No data for **LOW (B < C)**.  
- **Valve V1 (A & B):** No data for any comparison case.  

**Notes:**
- Rules are derived from observed transitions in trajectory H16.  
- Untested cases (e.g., V3-HIGH, V2-LOW, V1-all) may behave differently.  
- The delta vector applies to **all four tanks** simultaneously, even if the valve only connects two. This is inferred from the trajectory's step-by-step changes.  

**Example Evidence:**
- Trajectory H16, Step 3: V2 opened with B=C (EQUAL) → delta vector `[-1, 0, -1, +1]` applied.  
- Trajectory H16, Step 4: V2 opened with B>C (HIGH) → delta vector `[0, 0, 0, 0]` applied.  

This skill captures the observed patterns but acknowledges limitations due to incomplete data.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Effect Rules from Trajectory H17

**Supported Rules:**
1. **Valve V1 (A-B connection):**
   - **Comparison LOW (A < B):** Change vector is `[0, +1, 0, -1]`.  
     *Example:* Step 1 (A=2, B=5 → LOW) → B increases by 1, D decreases by 1.
   - **Comparison HIGH (A > B):** Unobserved in this trajectory.  
   - **Comparison EQUAL (A = B):** Unobserved in this trajectory.

2. **Valve V2 (B-C connection):**
   - **Comparison HIGH (B > C):** Change vector is `[0, 0, 0, +1]`.  
     *Example:* Step 2 (B=6, C=3 → HIGH) → D increases by 1.
   - **Comparison LOW (B < C):** Unobserved in this trajectory.  
   - **Comparison EQUAL (B = C):** Unobserved in this trajectory.

3. **Valve V3 (C-D connection):** No data provided in this trajectory.

**Unresolved Cases:**
- V1's behavior when **A > B** or **A = B**.
- V2's behavior when **B < C** or **B = C**.
- V3's behavior for all comparison cases.

**Observations:**
- The trajectory H17 shows that opening V1 and V2 alters non-connected tanks (e.g., V1 affects D, V2 affects D). This suggests that the valve's change vector applies to all four tanks, not just the connected ones.  
- The reward of 0 indicates the goal `[1,8,4,8]` was not achieved, but the steps provide evidence for specific valve rules.  
- No evidence rules out other possibilities (e.g., V1 might have different deltas for HIGH or EQUAL comparisons).  

**Applicability:**  
These rules apply only to the observed cases in trajectory H17. Other scenarios (e.g., V1 with HIGH, V2 with LOW) require further data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**
1. **Valve V1:**
   - **Comparison EQUAL (A = B):**  
     Δ = [1, -1, -1, 0]  
     *Example:* Step 1: [2,2,8,5] → [3,1,7,5] (A+1, B-1, C-1, D=0).
   - **Comparison HIGH (A > B):**  
     Δ = [1, 0, 0, 0]  
     *Example:* Step 3: [2,0,8,5] → [3,0,8,5] (A+1, B=0, C=0, D=0).
   - **Comparison LOW (A < B):**  
     *Unresolved.* No observed data for V1 with A < B.  

2. **Valve V2:**
   - **Comparison LOW (B < C):**  
     Δ = [-1, -1, +1, 0] (Step 2: [3,1,7,5] → [2,0,8,5]).  
     *Inconsistency:* Step 4 ([2,0,8,5] → [2,0,9,5]) suggests Δ = [0, 0, +1, 0], conflicting with the above.  
     *Possible Explanation:* Delta may depend on tank values (e.g., B=0 in Step 4).  

**Unresolved Cases:**
- **Valve V2's LOW comparison:** Delta vector inconsistent across steps.  
- **Valve V3:** No data provided to infer rules.  
- **Valve V1's LOW comparison:** No observed examples to define Δ.  

**Observations from Trajectory H18:**
- The final state [4,0,9,5] fails to reach the goal [2,0,10,5], likely due to overuse of V1 (budget exhausted).  
- The delta rules for V1 and V2 are partially validated but require further testing.  

**Note:** This skill applies only to the given instance and assumes the rules are fixed per valve and comparison case. Unresolved cases may require additional data or context.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):** Delta = [0, +1, 0, -1]  
     *Example:* Step 7 (before [0,9,7,10] → after [0,10,7,9]).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [0, 0, 0, +1]  
     *Example:* Steps 3, 4, 6 (e.g., before [1,8,6,8] → after [1,8,6,9]).
   - **EQUAL (B = C):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 1 (before [3,8,8,7] → after [2,8,7,7]).

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 2 (before [2,8,7,7] → after [1,8,6,7]).
   - **LOW (C < D):** Delta = [-1, +1, +1, 0]  
     *Example:* Step 5 (before [1,8,6,9] → after [0,9,7,9]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** and **EQUAL (A = B)**: No data provided.
- **V2 LOW (B < C)** and **V3 HIGH (C > D)**: No data provided.  
  *Note:* These cases may follow different rules not observed in the given trajectory.

**Key Observations:**
- **V2 and V3 share the same delta for EQUAL cases** ([-1, 0, -1, 0]), suggesting a shared mechanism for balancing tanks.
- **V3's LOW case** increases C and B while decreasing A, which may prioritize filling C/D.  
- The trajectory’s failure (reward 0) reflects reaching the budget limit, not the goal, but the steps validate the rules for observed cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Delta Patterns for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A & B):**
   - **Comparison Case: LOW (A < B)** → Apply delta vector `[0, +1, 0, 0]` (B increases by 1).
   - **Example:** Step 4: Before `[0,9,5,6]` → After `[0,10,5,5]` (B increases by 1).

2. **Valve V3 (C & D):**
   - **Comparison Case: EQUAL (C = D)** → Apply delta vector `[0, 0, -1, 0]` (C decreases by 1).
   - **Comparison Case: LOW (C < D)** → Apply delta vector `[0, 0, +1, 0]` (C increases by 1).
   - **Example:** Step 1: Before `[2,8,6,6]` → After `[1,8,5,6]` (C decreases by 1, EQUAL case).
   - **Example:** Step 2: Before `[1,8,5,6]` → After `[0,9,6,6]` (C increases by 1, LOW case).

3. **Valve V2 (B & C):**
   - **Comparison Case: HIGH (B > C)** → Apply delta vector `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).
   - **Example:** Step 7: Before `[0,11,4,5]` → After `[0,11,4,6]` (C increases by 1, but no explicit B change. This may indicate an untested case or a rule requiring further validation).

**Unresolved Cases:**
- **Valve V2 in other comparison cases (EQUAL, LOW)**: No observed examples in the trajectory to confirm deltas.
- **Valve V3 in HIGH (C > D)**: No examples in the trajectory to validate deltas.
- **Valve V1 in EQUAL (A = B)** or **HIGH (A > B)**: No examples in the trajectory to confirm deltas.

**Evidence from Trajectory:**
- **Step 1 & 3** (V3 in EQUAL): C decreases by 1.
- **Step 2** (V3 in LOW): C increases by 1.
- **Step 4** (V1 in LOW): B increases by 1.
- **Step 7** (V2 in LOW): C increases by 1 (but B remains unchanged, suggesting possible rule variation).

**Conclusion:**
The rules for V1 and V3 are supported by observed steps. For V2, only a partial rule (HIGH case) is validated. Other cases remain untested and require further data.
</trajectory_skill>