<trajectory_skill id="H01">


### Skill: Valve Action Effects Based on Comparison Cases

**Established Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step H01.1: [3,4,4,5] → [3,3,4,6]).
  - **EQUAL (A = B):** `[1, -1, -1, 0]` (e.g., step H01.2: [3,3,4,6] → [4,2,3,6]).
  - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., step H01.3: [4,2,3,6] → [4,3,3,6]).

- **V3 (C-D):**
  - **LOW (C < D):** `[-1, 0, -1, +1]` (e.g., step H01.4: [4,3,3,6] → [3,3,2,7]).

- **V2 (B-C):**
  - **HIGH (B > C):** `[-1, +1, -1, 0]` (e.g., step H01.5: [3,3,2,7] → [2,4,1,7]).

**Unresolved Cases:**
- **V2 (B-C):** No evidence for EQUAL (B=C) or LOW (B < C) scenarios.
- **V3 (C-D):** No evidence for EQUAL (C=D) or HIGH (C > D) scenarios.

**Observations:** The trajectory confirms the rules for V1, V2 (HIGH), and V3 (LOW). Other comparison cases remain untested and require further evidence.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Effects Based on Trajectory H02

**Supported Rules:**
- **V1 (A-B)**: When **A is LOW** compared to B (A < B), apply delta `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
- **V2 (B-C)**:  
  - If **B is EQUAL** to C (B = C), apply delta `[-1, -1, 0, 0]` (A and B decrease by 1).  
  - If **B is LOW** compared to C (B < C), apply delta `[0, -1, 0, 0]` (B decreases by 1).  
- **V3 (C-D)**: When **C is HIGH** compared to D (C > D), apply delta `[-1, 0, 0, -1]` (A and D decrease by 1).  

**Unresolved Cases:**  
- V1 behavior for **EQUAL** (A = B) or **HIGH** (A > B) comparisons.  
- V2 behavior for **HIGH** (B > C) comparisons.  
- V3 behavior for **EQUAL** (C = D) or **LOW** (C < D) comparisons.  

**Evidence:**  
- Trajectory H02 confirms the above rules through steps 1 (V2 EQUAL), 2 (V1 LOW), 3 (V3 HIGH), and 4 (V2 LOW).  
- Other scenarios remain untested and may differ.  

This skill applies to the specific conditions observed in H02.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**
- **V1 (A-B):** When A is LOW relative to B (A < B), the change vector is `[0, -1, 0, +1]`.  
  *Evidence:* Step 4 (before: [5,8,8,8] → after: [5,7,8,9]).

- **V2 (B-C):** When B and C are EQUAL, the change vector is `[-1, -1, 0, 0]`.  
  *Evidence:* Step 6 (before: [4,7,7,10] → after: [3,6,7,10]).

- **V3 (C-D):**  
  - When C and D are EQUAL, the change vector is `[1, 0, 0, 0]`.  
    *Evidence:* Steps 1–3 (before: [2,8,8,8] → after: [3,8,8,8] etc.).  
  - When C is LOW relative to D (C < D), the change vector is `[-1, 0, -1, +1]`.  
    *Evidence:* Steps 5 and 7 (before: [5,7,8,9] → after: [4,7,7,10]; before: [3,6,7,10] → after: [2,6,6,11]).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for HIGH (A > B) or EQUAL (A = B) cases.  
- **V2 (B-C):** No evidence for HIGH (B > C) or LOW (B < C) cases.  
- **V3 (C-D):** No evidence for HIGH (C > D) cases.  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H03. Unresolved cases require further data to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Observed Rules:**
- **V1 (A-B)**: When **A < B (LOW)**, apply `[0, -1, 0, +1]`.  
  *Evidence*: Steps 1, 3, 6, 7 (A < B → B decreases, D increases).  
- **V2 (B-C)**: When **B > C (HIGH)**, apply `[-1, +1, -1, 0]`.  
  *Evidence*: Steps 2, 5 (B > C → A decreases, B increases, C decreases).  
- **V3 (C-D)**: When **C < D (LOW)**, apply `[-1, 0, -1, +1]`.  
  *Evidence*: Steps 4, 8 (C < D → A decreases, C decreases, D increases).  

**Unresolved Cases:**  
- **V1 (A > B)**, **V2 (B < C)**, **V3 (C > D)**: No observations in this trajectory.  
  *No evidence to confirm or rule out these cases.*  

**Applicability:**  
These rules apply to the comparison states observed in H04. Other scenarios (e.g., V1 in HIGH) require further testing.  

**Trajectory ID**: H04.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
From trajectory H05, the following valve-behavior rules are supported:  
- **V3 (C-D):** When C is **LOW** relative to D (C < D), apply `[-1, 0, -1, +1]` (A↓, C↓, D↑).  
- **V1 (A-B):** When A is **HIGH** relative to B (A > B), apply `[0, +1, 0, 0]` (B↑). When A equals B, apply `[+1, -1, -1, 0]` (A↑, B↓, C↓).  
- **V2 (B-C):** When B is **HIGH** relative to C (B > C), apply `[-1, +1, -1, 0]` (A↓, B↑, C↓).  

**Observations:**  
- These rules align with the steps in H05, where each valve action matched the inferred delta for its comparison case.  
- **Unresolved cases** include other comparison scenarios (e.g., V1 when A < B, V2 when B < C, V3 when C > D), which were not tested in this trajectory.  

**Note:** The evidence confirms these specific rules but does not exclude alternative behaviors for untested cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve V2 Behavior in HIGH Case

**Supported Rule:**  
When **V2** is opened and **B > C** (HIGH), the change vector is **[0, +1, -1, 0]**. This increases **B** by 1 and decreases **C** by 1. This is confirmed by steps 2–5 in trajectory **H06**, where repeated use of V2 under the HIGH condition consistently applies this delta.

**Applicability:**  
This rule applies to **V2** when the comparison between **B** and **C** is **HIGH** (B > C). It is directly supported by the observed transitions in the trajectory.

**Unresolved Cases:**  
- **V3** in the **EQUAL** case (C = D): The observed change vector is **[1, 0, 0, 0]** (step 1 of H06), but this is based on a single data point. No other instances of V3 are provided to confirm this behavior. Alternative explanations (e.g., unrelated changes due to other valves) cannot be ruled out.
- **V1** and **V3** in other comparison cases (LOW, HIGH) are not tested in this trajectory and remain unverified.

**Evidence:**  
- Trajectory **H06** confirms the V2 HIGH case rule.  
- The V3 EQUAL case change is observed once but lacks sufficient data to generalize.  

**Note:** A single example cannot establish an "always" or "never" rule. For V3, further testing is required to validate its behavior in EQUAL or other cases.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**
1. **V2 (B vs C)**  
   - **HIGH (B > C):** Delta = `[-1, +1, -1, 0]`  
     *Example:* Step 1: `[2,8,5,9]` → `[1,9,4,9]`.  
     *Clamped A to 0 in Step 5: `[0,8,2,12]` → `[0,9,1,12]` (A: -1 clamped to 0).*

2. **V3 (C vs D)**  
   - **LOW (C < D):** Delta = `[-1, 0, -1, +1]`  
     *Examples:*  
     - Step 2: `[1,9,4,9]` → `[0,9,3,10]` (A: -1 clamped to 0).  
     - Step 3: `[0,9,3,10]` → `[0,9,2,11]` (A: -1 clamped to 0).  

3. **V1 (A vs B)**  
   - **LOW (A < B):** Delta = `[0, -1, 0, +1]`  
     *Example:* Step 6: `[0,9,1,12]` → `[0,8,1,13]`.  
     *Conflict:* Step 4: `[0,9,2,12]` → `[0,8,2,12]` (D: +1 expected but unchanged).  

**Unresolved Cases:**  
- **V1 (LOW):** Inconsistent D change in Step 4 (delta for D: 0 vs +1).  
- **V2 (HIGH):** Step 5's A change (-1 clamped) aligns with the rule, but Step 1's A change (-1) was unclamped.  

**Applicability:**  
- Rules for V2 and V3 are consistent across steps.  
- V1's rule is supported by Step 6 but contradicted in Step 4.  

**Trajectory Evidence:**  
- **H07:** Confirms V2 (HIGH) and V3 (LOW) rules.  
- **Unconfirmed:** V1's rule in Step 4 (D unchanged despite +1 delta).  

**Conclusion:**  
Apply deltas for V2 (HIGH) and V3 (LOW) as observed. For V1 (LOW), use `[0, -1, 0, +1]` but note Step 4’s discrepancy.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Behavior from Trajectory H08

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step 1: A=6, B=10 → A remains, B decreases, D increases).
  - **EQUAL (A = B):** `[1, -1, -1, 0]` (e.g., step 5: A=6, B=6 → A increases, B decreases, C decreases).
  - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., step 7: A=6, B=5 → B increases, others unchanged).

- **V2 (B-C):**
  - **LOW (B < C):** `[0, -1, 0, 0]` (e.g., steps 3–4: B decreases, others unchanged).

- **V3 (C-D):**
  - **HIGH (C > D):** `[-1, 0, 0, -1]` (e.g., step 6: C remains, D decreases, A decreases).

**Unresolved Cases:**
- **V2 (B-C):** No observed behavior for EQUAL or HIGH comparisons.
- **V3 (C-D):** No observed behavior for LOW or EQUAL comparisons.

**Applicability:**
- The rules above are confirmed by the trajectory H08. For untested cases (e.g., V2 with B=C or B > C), no evidence exists to define their behavior. Alternative explanations (e.g., different delta vectors) remain possible.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Observed Trajectory H09

**Supported Rules:**
1. **V2 (B-C comparison):**  
   - If **B < C (LOW)**, opening V2 decreases **B by 1** (delta: `[0, -1, 0, 0]`).  
   - *Evidence:* Steps 1–3, 6, 8 (B reduced by 1 in all instances of B < C).

2. **V1 (A-B comparison):**  
   - If **A > B (HIGH)**, opening V1 increases **B by 1** (delta: `[0, +1, 0, 0]`).  
   - *Evidence:* Steps 4–5 (B increased by 1 when A was higher than B).

3. **V3 (C-D comparison):**  
   - If **C < D (LOW)**, opening V3 decreases **A and C by 1**, increases **D by 1** (delta: `[-1, 0, -1, +1]`).  
   - *Evidence:* Step 7 (A: 9→8, C:7→6, D:10→11 when C < D).

**Unresolved Cases:**  
- No evidence for **V1** (EQUAL, LOW), **V2** (HIGH, EQUAL), or **V3** (HIGH, EQUAL) scenarios.  
- The observed **V3** effect (A/C decrease, D increase) for C < D is novel and unexplained by valve assignments, but consistent with the data.

**Applicability:**  
- Rules apply only to the tested comparison cases. Other cases remain untested and require further observation.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
- **V2 EQUAL (B=C):** Apply `[-1, -1, 0, 0]` (observed in H10 step 1).  
- **V2 LOW (B < C):** Apply `[0, -1, 0, 0]` (observed in H10 step 3).  
- **V3 HIGH (C > D):** Observed deltas `[-1, 0, 0, -1]` (H10 step 2) and `[0, 0, 0, -1]` (H10 step 4). The evidence is inconclusive; further testing required to confirm the exact rule.  

**Observations:**  
- V2's deltas for EQUAL and LOW cases are consistent with the trajectory.  
- V3's HIGH case shows conflicting deltas, suggesting uncertainty in its rule.  
- The trajectory supports V2's rules but leaves V3's HIGH case unresolved.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Rules from Trajectory H11

**Supported Rules:**
1. **V1 (A & B):**
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *Observation:* In H11's first step, A=6, B=3 (HIGH) → B increased by 1, others unchanged.
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Observation:* In H11's fourth step, A=4, B=5 (LOW) → B decreased by 1, D increased by 1.

2. **V2 (B & C):**
   - **HIGH (B > C):** `[-1, +1, -1, 0]`  
     *Observation:* In H11's third step, B=4, C=2 (HIGH) → A decreased by 1, B increased by 1, C decreased by 1.

3. **V3 (C & D):**
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *Observation:* In H11's second step, C=3, D=7 (LOW) → A decreased by 1, C decreased by 1, D increased by 1.

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., A=B, B=C, C=D) are untested in this trajectory. No evidence confirms or rules out their corresponding delta vectors.
- **V2 in LOW (B < C)** and **V3 in HIGH (C > D)** remain untested, as no steps in H11 triggered these cases.

**Applicability:**
- The rules above apply only to the observed comparison cases in H11. Other scenarios (e.g., EQUAL, unobserved comparison directions) require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Outcomes from Trajectory H12

**Observed Rules:**
1. **V1 (A-B Valve):**
   - **LOW (A < B):** Decreases B by 1, increases D by 1.  
     *(Observed in steps 2-3: [0, -1, 0, +1] delta.)*
   - **EQUAL (A = B):** Increases A by 1, decreases B and C by 1, increases D by 1.  
     *(Observed in step 5: [+1, -1, -1, +1] delta.)*

2. **V3 (C-D Valve):**
   - **HIGH (C > D):** Decreases A and D by 1.  
     *(Observed in step 1: [-1, 0, 0, -1] delta.)*
   - **EQUAL (C = D):** Increases A by 1.  
     *(Observed in step 4: [+1, 0, 0, 0] delta.)*

**Unresolved Cases:**
- **V1 in HIGH (A > B):** No evidence in this trajectory.  
- **V3 in LOW (C < D):** No evidence in this trajectory.  
- **V2 (B-C Valve):** Not used in this trajectory.  

**Conclusion:**  
The trajectory confirms specific delta patterns for V1 and V3 under observed comparison cases. Other scenarios (e.g., V1 in HIGH, V3 in LOW, V2) remain untested and require further data.  

**Cited Trajectory:** H12 (steps 1-5).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action and Water Level Changes

**Established Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** `[-0, -1, 0, +1]`  
     *Observed in H13 steps 2 and 4.*  
     *Example: A=2, B=6 → A stays, B decreases, D increases.*
   - **EQUAL (A == B):** `[+1, -1, -1, 0]`  
     *Observed in H13 step 6.*  
     *Example: A=3, B=3 → A increases, B decreases, C decreases.*

2. **V2 (B-C):**
   - **EQUAL (B == C):** `[-1, -1, 0, 0]`  
     *Observed in H13 step 1.*  
     *Example: B=7, C=7 → B decreases, A decreases.*
   - **LOW (B < C):** `[0, -1, 0, 0]`  
     *Observed in H13 step 5.*  
     *Example: B=4, C=7 → B decreases.*

3. **V3 (C-D):**
   - **EQUAL (C == D):** `[+1, 0, 0, 0]`  
     *Observed in H13 step 3.*  
     *Example: C=7, D=7 → A increases.*

**Unresolved Cases:**
- **V1 (A-B) HIGH (A > B):** No evidence from H13.
- **V2 (B-C) HIGH (B > C):** No evidence from H13.
- **V3 (C-D) LOW (C < D) or HIGH (C > D):** No evidence from H13.

**Conclusion:**  
The trajectory confirms specific delta vectors for V1 (LOW/EQUAL), V2 (EQUAL/LOW), and V3 (EQUAL). Unobserved cases (e.g., V1 HIGH, V3 LOW/HIGH) remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Effects from Trajectory H14

**Supported Rules from Observations:**
1. **V2 (B vs C) - HIGH (B > C):**  
   - **Delta:** `[-1, +1, -1, 0]`  
   - **Evidence:** Steps 1, 2, and 5 in H14 show consistent changes when B > C (e.g., `[6,5,4,5]` → `[5,6,3,5]`).

2. **V3 (C vs D) - LOW (C < D):**  
   - **Delta:** `[-1, 0, -1, +1]`  
   - **Evidence:** Step 3 in H14 (`[4,7,2,5]` → `[3,7,1,6]`) confirms this pattern.

3. **V1 (A vs B) - LOW (A < B):**  
   - **Delta:** `[0, -1, 0, +1]`  
   - **Evidence:** Step 5 in H14 (`[2,8,0,6]` → `[2,7,0,7]`) matches this rule.

**Unresolved Cases:**  
- No observations test **V1 (HIGH: A > B)**, **V2 (EQUAL: B = C)**, or **V3 (EQUAL: C = D)**. These remain unconfirmed and could yield different deltas.  

**Applicability:**  
- The rules above apply **only** to the comparison cases observed in H14. Other scenarios require further testing.  

**Caveat:**  
- A single trajectory cannot establish "always" or "never" rules. For example, V2's HIGH case might behave differently in other contexts.  

**Trajectory ID:** H14  
**Observations:** Confirmed deltas for V2 (HIGH), V3 (LOW), and V1 (LOW). Untested cases include other comparison states for these valves.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules (from trajectory H15):**  
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *Example:* Step 4: A=7, B=4 → B increases by 1.  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Example:* Step 7: A=5, B=5 (EQUAL) → Not directly tested, but inferred from step 8 (A=5, B=6).  
   - **EQUAL (A = B):** ` [+1, -1, -1, 0]`  
     *Example:* Step 8: A=5, B=5 → A increases by 1, B decreases by 1, C decreases by 1.  

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[-1, +1, -1, 0]`  
     *Example:* Step 6: B=6, C=2 → B increases by 1, C decreases by 1, A decreases by 1.  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *Example:* Steps 1–3: C=7, D=9 → C decreases by 1, D increases by 1.  

**Unresolved Cases:**  
- **V1:** No evidence for **EQUAL** case beyond step 8 (though inferred).  
- **V2:** No data for **EQUAL** or **LOW** (C ≥ B).  
- **V3:** No data for **HIGH** (C > D) or **EQUAL** (C = D).  

**Constraints:**  
- Changes apply simultaneously; negative levels are clamped to 0.  
- Trajectory H15 confirms these deltas but does not rule out alternative explanations for untested cases.  

**Applicability:**  
This skill applies to valve actions in the same instance, using observed deltas for known comparison cases. Unobserved cases remain speculative.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Observations (Trajectory H16):**
1. **V2 (B-C) when EQUAL**:  
   - **Delta**: `[A-1, B-1, C-0, D-0]`  
   - Observed in Step 1 and 3.  
   - Example: `[5,3,3,10]` → `[4,2,3,10]` and `[4,3,3,10]` → `[3,2,3,10]`.

2. **V1 (A-B) when HIGH (A > B)**:  
   - **Delta**: `[A-0, B+1, C-0, D-0]`  
   - Observed in Step 2.  
   - Example: `[4,2,3,10]` → `[4,3,3,10]`.

3. **V3 (C-D) when LOW (C < D)**:  
   - **Delta**: `[A-1, B-0, C-1, D+1]`  
   - Observed in Step 4.  
   - Example: `[3,2,3,10]` → `[2,2,2,11]`.

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 when A-B is EQUAL/LOW, V2 when B-C is HIGH/LOW, V3 when C-D is EQUAL/HIGH) are untested in this trajectory.  
- No evidence supports or rules out alternative delta vectors for these scenarios.  

**Conclusion:**  
Apply confirmed deltas for the observed comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 on A-B when A < B).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Rules from Observed Trajectory H17

**Supported Rules:**
- **V1 (A-B valve):**  
  - *Case: LOW (A < B)* → `[A:0, B:-1, C:0, D:+1]`  
    Observed in step 1 (before: [4,6,8,4] → after: [4,5,8,5]) and step 4 (before: [3,4,8,4] → after: [3,3,8,5]).

- **V3 (C-D valve):**  
  - *Case: HIGH (C > D)* → `[A:-1, B:0, C:0, D:-1]`  
    Observed in step 2 (before: [4,5,8,5] → after: [3,5,8,4]) and step 5 (before: [3,3,8,5] → after: [2,3,8,4]).

- **V2 (B-C valve):**  
  - *Case: LOW (B < C)* → `[A:0, B:-1, C:0, D:0]`  
    Observed in step 3 (before: [3,5,8,4] → after: [3,4,8,4]).

**Unresolved Cases:**
- No evidence for **V1** in HIGH (A > B) or EQUAL (A = B) cases.  
- No evidence for **V2** in HIGH (B > C) or EQUAL (B = C) cases.  
- No evidence for **V3** in LOW (C < D) or EQUAL (C = D) cases.  

**Applicability:**  
These rules apply only to the specific comparison cases observed in trajectory H17. Other scenarios (e.g., V2 with B ≥ C) remain untested and require further data to confirm.  

**Citations:**  
- V1 LOW: Steps 1, 4 of H17.  
- V3 HIGH: Steps 2, 5 of H17.  
- V2 LOW: Step 3 of H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Observed Transitions

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[+1, -1, -1, 0]` (e.g., H18 step 1: A↑1, B↓1, C↓1).
  - **HIGH (A>B):** `[0, +1, 0, 0]` (e.g., H18 step 2: B↑1).
  - **LOW (A<B):** `[0, -1, 0, +1]` (e.g., H18 step 5: B↓1, D↑1).

- **V2 (B-C):**
  - **HIGH (B>C):** `[-1, +1, -1, 0]` (e.g., H18 step 4: A↓1, B↑1, C↓1).

- **V3 (C-D):**
  - **LOW (C<D):** `[-1, 0, 0, +1]` (e.g., H18 step 6: C↓1, D↑1).

**Unresolved Cases:**
- **V2 (B-C):** EQUAL (B=C) and LOW (B<C) cases are untested.
- **V3 (C-D):** EQUAL (C=D) and HIGH (C>D) cases are untested.

**Observations from H18:**
- The transitions confirm the above rules for V1, V2 (HIGH), and V3 (LOW).
- No evidence contradicts these rules within the trajectory.
- Unobserved scenarios (e.g., V2 on EQUAL/LOW, V3 on EQUAL/HIGH) remain hypothetical and require further testing.

**Limitation:**
- A single trajectory cannot confirm universal rules; alternative explanations for untested cases exist.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Patterns from Trajectory H19

**Observed Rules:**
- **V3 (C-D):**  
  - **LOW (C < D):** Decrease A by 1, decrease C by 1 (if possible), increase D by 1.  
    *Evidence:* Steps 1, 4 (consistent), Step 6 (C=0, so C change=0).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Decrease A by 1, increase B by 1, decrease C by 1 (if possible).  
    *Evidence:* Step 2 (C=2 → 1), Step 5 (C=0, so C change=0).  
- **V1 (A-B):**  
  - **LOW (A < B):** Decrease B by 1, increase D by 1.  
    *Evidence:* Step 3 (B=7 → 6, D=8 → 9).  

**Unresolved Cases:**  
- V3’s LOW case may vary if C=0 (Step 6), but no evidence confirms this is a general rule.  
- V2’s HIGH case may differ when C=0 (Step 5), but no counterexamples exist.  

**Applicability:**  
These rules apply to the observed trajectory. Other scenarios (e.g., EQUAL comparisons, C=0 in V2’s HIGH case) remain untested.  

**Trajectory IDs:** H19 (Steps 1-7).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Observed Trajectory H20

**Supported Rules:**
1. **V1 (A-B)**:  
   - **LOW (A < B)** → `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
   - Observed in steps 3–4 (before [7,10,4,5] → [7,9,4,6] and [7,9,4,6] → [7,8,4,7]).

2. **V2 (B-C)**:  
   - **HIGH (B > C)** → `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).  
   - Observed in steps 1–2 (before [9,8,6,5] → [8,9,5,5] and [8,9,5,5] → [7,10,4,5]).

3. **V3 (C-D)**:  
   - **LOW (C < D)** → `[-1, 0, -1, +1]` (A decreases by 1, C decreases by 1, D increases by 1).  
   - Observed in steps 5–6 (before [7,8,4,7] → [6,8,3,8] and [6,8,3,8] → [5,8,2,9]).

**Unresolved Cases:**  
- No evidence for **V1 in HIGH (A > B)**, **V2 in EQUAL (B = C)**, or **V3 in HIGH (C > D)**. These remain untested and cannot be ruled out.  
- The observed rules are specific to the comparison cases and valves in trajectory H20. Generalization to other scenarios requires further validation.  

**Citations:**  
- Trajectory H20 steps 1–2 (V2 HIGH), 3–4 (V1 LOW), 5–6 (V3 LOW).  
- All changes applied simultaneously with non-negative clamping (e.g., A ≥ 0).
</trajectory_skill>