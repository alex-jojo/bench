<trajectory_skill id="H01">


### Skill: Valve Action Effects on Water Levels

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **EQUAL** (A = B): Δ = `[-1, +1, 0, 0]` (A decreases, B increases).
   - **LOW** (A < B): Δ = `[+1, -1, 0, +1]` (A increases, B decreases, D increases).
   - **HIGH** (A > B): Δ = `[0, +1, 0, 0]` (B increases).

2. **V2 (B-C comparison):**
   - **HIGH** (B > C): Δ = `[0, 0, 0, -1]` (D decreases).

3. **V3 (C-D comparison):**
   - **HIGH** (C > D): Δ = `[0, -1, -1, 0]` (B and C decrease).

**Applicability:**
- The above rules are derived from the trajectory `H01`, where these specific valve-comparison cases were tested. 
- For **V1**, all three comparison cases (EQUAL, LOW, HIGH) are supported by observed steps.
- For **V2** and **V3**, only the **HIGH** comparison case is confirmed; rules for EQUAL/LOW remain untested.

**Unresolved Cases:**
- **V2 (EQUAL/LOW):** No evidence exists for these cases in the provided trajectory.
- **V3 (EQUAL/LOW):** Similarly, no data supports these scenarios.
- **V1 (EQUAL/LOW/HIGH):** While all three are supported, the effect on D in V1's LOW case (e.g., `[+1, -1, 0, +1]`) is unique and not explained by direct valve assignment (V1 affects A-B only). This suggests potential ambiguity in the rule's logic or additional hidden dependencies.

**Evidence Ruling Out:**
- The trajectory rules out scenarios where V1's HIGH case (A > B) would alter A or C (only B increases).
- For V2's HIGH case, D is the only tank affected; no other changes are observed.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**

1. **V3 (C-D) EQUAL (C = D):**  
   - **Delta:** `[0, -1, +1, -1]`  
   - **Observation:** Trajectory H02 Step 1 (before: [4,6,4,4] → after: [4,5,5,3]).  
   - **Effect:** B decreases by 1, C increases by 1, D decreases by 1. A remains unchanged.

2. **V3 (C-D) HIGH (C > D):**  
   - **Delta:** `[0, -1, -1, 0]`  
   - **Observation:** Trajectory H02 Steps 2–3 (before: [4,5,5,3] → [4,4,4,3]; [4,4,4,3] → [4,3,3,3]).  
   - **Effect:** B and C decrease by 1. D remains unchanged.

3. **V3 (C-D) LOW (C < D):**  
   - **Delta:** `[0, +1, 0, 0]`  
   - **Observation:** Trajectory H02 Step 6 (before: [5,1,3,5] → after: [5,2,3,5]).  
   - **Effect:** B increases by 1. All others unchanged.

4. **V2 (B-C) EQUAL (B = C):**  
   - **Delta:** `[+1, -1, 0, +1]`  
   - **Observation:** Trajectory H02 Step 4 (before: [4,3,3,3] → after: [5,2,3,4]).  
   - **Effect:** A increases by 1, B decreases by 1, D increases by 1.

5. **V2 (B-C) LOW (B < C):**  
   - **Delta:** `[0, -1, 0, +1]`  
   - **Observation:** Trajectory H02 Step 5 (before: [5,2,3,4] → after: [5,1,3,5]).  
   - **Effect:** B decreases by 1, D increases by 1.

**Unresolved Cases:**
- **V2 (B-C) HIGH (B > C):** No observed instances in H02.  
- **V1 (A-B) any case:** No valve action recorded in H02.

**Applicability:**  
- Rules for V3 are fully supported by H02.  
- V2 rules apply to EQUAL and LOW cases but not HIGH.  
- Trajectory H02 confirms the goal was reached (reward: 1), validating the inferred rules.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Patterns from Trajectory H03

**Observed Rules:**
1. **V1 (A-B Valve):**
   - **LOW (A < B):** Increases A by 1, decreases B by 1, increases D by 1.  
     *Example:* Trajectory H03 steps 3, 5, 7 (before: [3,5,4,0], [3,5,4,1], [3,5,4,2] → after: [4,4,4,1], [4,4,4,2], [4,4,4,3]).
   - **EQUAL (A = B):** Decreases A by 1, increases B by 1, leaves D unchanged.  
     *Example:* Trajectory H03 steps 4, 6 (before: [4,4,4,1], [4,4,4,2] → after: [3,5,4,1], [3,5,4,2]).

2. **V2 (B-C Valve):**
   - **HIGH (B > C):** Decreases D by 1.  
     *Example:* Trajectory H03 steps 1, 2 (before: [3,5,4,2], [3,5,4,1] → after: [3,5,4,1], [3,5,4,0]).

**Unresolved Cases:**
- **V1 in HIGH (A > B):** No observations in this trajectory.
- **V2 in LOW (B < C) or EQUAL (B = C):** No observations in this trajectory.
- **V3 (C-D Valve):** No observations in this trajectory.

**Conclusion:**  
The observed rules for V1 and V2 apply to the specific comparison cases seen in H03. Other valve cases (e.g., V1 HIGH, V2 LOW/EQUAL, V3) remain untested and require further data to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[+1, -1, 0, +1]` (e.g., step 2, 3).
  - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., step 5, 6).
- **V2 (B-C):**
  - **LOW (B < C):** `[0, -1, 0, +1]` (e.g., step 4, 7).
- **V3 (C-D):**
  - **EQUAL (C = D):** `[0, -1, +1, -1]` (e.g., step 1).
  - **LOW (C < D):** `[0, +1, 0, 0]` (e.g., step 8).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for `EQUAL` (A = B).
- **V2 (B-C):** No evidence for `HIGH` (B > C) or `EQUAL` (B = C).
- **V3 (C-D):** No evidence for `HIGH` (C > D).

**Observations from H04:**
- The trajectory confirms the above deltas for tested cases.
- Unobserved cases (e.g., V1 with A = B) remain **untested** and cannot be inferred from this data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Action Effects Based on Observations

**Supported Rules:**
- **V1 (A-B Valve):**
  - **EQUAL (A = B):** Decrease A by 1, increase B by 1 (e.g., `[-1, +1, 0, 0]`). Observed in trajectory **H05** (step 1).
  - **LOW (A < B):** Increase A by 1, decrease B by 1 (e.g., `[+1, -1, 0, 0]`). Observed in trajectory **H05** (step 3).

- **V2 (B-C Valve):**
  - **HIGH (B > C):** Decrease C by 1 (e.g., `[0, 0, -1, 0]`). Observed in trajectory **H05** (step 2).

**Unresolved Case:**
- **V3 (C-D Valve):** No consistent rule is established due to conflicting data. In trajectory **H05** (step 4), opening V3 with **LOW (C < D)** should affect C and D, but the observed change (B increases) contradicts this. This may indicate a data inconsistency or untested behavior for V3.

**Evidence Summary:**
- Trajectory **H05** confirms V1 and V2 rules under specific comparison cases.
- V3's behavior remains ambiguous due to inconsistent results in **H05** (step 4). Alternative explanations (e.g., valve mislabeling or data entry error) are possible but not confirmed.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Rules from Observed Trajectory

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - *When A < B (LOW)*, the delta is **[+1, -1, 0, +1]**.  
   - *Evidence:* Step 4 of trajectory H06 (before: [3,11,7,4] → after: [4,10,7,5]).

2. **V2 (B-C comparison):**  
   - *When B > C (HIGH)*, the delta is **[0, 0, 0, -1]**.  
   - *Evidence:* Steps 1–2 of trajectory H06 (D decreases by 1 each time V2 is opened in HIGH case).

3. **V3 (C-D comparison):**  
   - *When C > D (HIGH)*, the delta is **[0, -1, -1, 0]**.  
   - *Evidence:* Steps 3 and 5 of trajectory H06 (B and C decrease by 1, D unchanged).

**Unresolved Cases:**  
- No observed rules for EQUAL or LOW cases for V2 or V3.  
- No data on how V1 behaves when A = B or A > B.  

**Applicability:**  
- Apply the observed deltas strictly when the valve’s assigned tanks match the comparison case (e.g., V1 only when A < B).  
- Trajectory H06 confirms these rules work in the tested scenarios.  

**Limitations:**  
- These rules are provisional and based on a single trajectory. Other cases (e.g., V2 in EQUAL or LOW) remain untested.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects from Trajectory H07

**Observed Rules:**
- **V2 (B-C) HIGH (B > C):** Decreases D by 1.  
  *Evidence:* Steps 2 and 3 (H07) show D drops by 1 when V2 is opened in HIGH comparison cases.  
- **V1 (A-B) LOW (A < B):** Increases A by 1, decreases B by 1, increases D by 1.  
  *Evidence:* Step 1 (H07) shows this delta vector after V1 is opened.  
- **V3 (C-D) LOW (C < D):** Increases B by 1.  
  *Evidence:* Step 4 (H07) shows B increases by 1 when V3 is opened in LOW comparison.  

**Unresolved Cases:**  
- The effect of V1 and V3 in other comparison cases (e.g., EQUAL, HIGH) is untested.  
- The observed V3 delta (B+1) may not generalize beyond this single example.  

**Applicability:**  
These rules apply to the observed conditions in H07 but require further validation for universality.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules from Trajectory H08

**Observed Rules:**

1. **V1 (A-B Valve):**
   - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., Step 2: B increases by 1).
   - **EQUAL (A = B):** `[-1, +1, 0, 0]` (e.g., Step 3: A decreases by 1, B increases by 1).
   - **LOW (A < B):** `[+1, -1, 0, +1]` (e.g., Step 6: A increases by 1, B decreases by 1, D increases by 1).

2. **V3 (C-D Valve):**
   - **HIGH (C > D):** `[0, -1, -1, 0]` (e.g., Step 1 and Step 5: B and C decrease by 1).

3. **V2 (B-C Valve):**
   - **HIGH (B > C):** `[0, 0, 0, -1]` (e.g., Step 4 and Step 7: D decreases by 1).

**Unresolved Cases:**
- **V2 and V3:** No evidence for EQUAL or LOW comparison cases (e.g., B = C, C < D). These remain untested.
- **V1 (LOW case):** The +1 to D is unexplained by direct valve assignment (V1 affects A-B only). This may indicate a broader pattern or an anomaly.

**Applicability:**
- Rules above apply to the observed comparison cases in H08. Unseen cases (e.g., V2 EQUAL/LOW) require further testing.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill: Valve Action Patterns from Trajectory H09**

- **Observed Rules**:  
  - **V3 (C-D)**:  
    - **EQUAL (C=D)**: `[0, -1, +1, -1]` (e.g., step 1: B↓1, C↑1, D↓1).  
    - **HIGH (C>D)**: `[0, -1, -1, 0]` (e.g., step 3: B↓1, C↓1, D unchanged).  
    - **LOW (C<D)**: `[0, +1, 0, 0]` (e.g., steps 5,7: B↑1, others unchanged).  

  - **V2 (B-C)**:  
    - **LOW (B<C)**: `[0, -1, 0, +1]` (e.g., steps 2,6,8: B↓1, D↑1).  

- **Applicability**:  
  - These rules apply when the valve’s assigned tanks (V2: B-C; V3: C-D) are compared. Changes are applied to all four tanks simultaneously, with clamping to zero if negative.  

- **Unresolved Cases**:  
  - **V2 (EQUAL or HIGH)**: Not tested in this trajectory (e.g., B=C or B>C).  
  - **V1**: Not used in this trajectory.  

**Evidence**:  
- Trajectory H09 confirms V3’s behavior across all comparison cases and V2’s behavior in the LOW case.  
- Clamping is implicit (e.g., step 4: B=0 → no further decrease).  

**Conclusion**:  
Use the observed vectors for V2 (LOW) and V3 (EQUAL/HIGH/LOW) in future tasks. Assume other cases (V2: EQUAL/HIGH) require further testing.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
- **V1 (A & B):**
  - **EQUAL (A=B):** `[ -1, +1, 0, 0 ]` (e.g., step 3).
  - **LOW (A < B):** `[ +1, -1, 0, +1 ]` (e.g., step 4).
- **V2 (B & C):**
  - **LOW (B < C):** `[ 0, -1, 0, +1 ]` (e.g., step 2).
- **V3 (C & D):**
  - **HIGH (C > D):** `[ 0, -1, -1, 0 ]` (e.g., step 1).

**Unresolved Cases:**
- V1's **HIGH (A > B)** case, V2's **EQUAL (B=C)** or **HIGH (B > C)**, and V3's **EQUAL (C=D)** or **LOW (C < D)** remain untested in this trajectory.  
- No evidence contradicts the observed rules, but further data is needed to confirm their universality.  

**Trajectory Support:**  
- Confirmed via steps in `H10` where valve actions and comparison cases align with the observed delta vectors.  
- All changes respect the nonnegative constraint (no negative levels).  

**Application:**  
Use these deltas for matching comparison cases when opening the specified valve. Unobserved cases require additional testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Valve Actions

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A=B):** Decreases A by 1, increases B by 1, and leaves C/D unchanged.  
     *Observed in H11 step 1: [5,5,9,2] → [4,6,9,2].*
   - **LOW (A < B):** Increases A by 1, decreases B by 1, and increases D by 1.  
     *Observed in H11 step 3: [4,5,8,2] → [5,4,8,3].*

2. **V3 (C-D):**
   - **HIGH (C > D):** Decreases C by 1 and B by 1, leaving A/D unchanged.  
     *Observed in H11 step 2: [4,6,9,2] → [4,5,8,2].*

3. **V2 (B-C):**
   - **LOW (B < C):** Decreases B by 1, increases D by 1, leaving A/C unchanged.  
     *Observed in H11 step 4: [5,4,8,3] → [5,3,8,4].*

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **HIGH (A > B)** or other side effects (e.g., changes to C/D).
- **V2 (B-C):** No evidence for **EQUAL (B=C)** or **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **EQUAL (C=D)** or **LOW (C < D)**.

**Key Insight:**  
Valve actions may affect non-connected tanks (e.g., V1 altering D). These rules apply only to the observed cases in **H11**. Other scenarios remain untested and require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H12:**

1. **V2 (B vs C) - EQUAL Case**  
   - When B = C:  
     `[A+1, B-1, C+0, D+1]`  
     *Observed in step 1: [7,3,3,3] → [8,2,3,4].*

2. **V2 (B vs C) - HIGH Case**  
   - When B > C:  
     `[A+0, B+0, C+0, D-1]`  
     *Observed in step 4: [8,4,3,4] → [8,4,3,3].*

3. **V3 (C vs D) - LOW Case**  
   - When C < D:  
     `[A+0, B+1, C+0, D+0]`  
     *Observed in steps 2–3: [8,2,3,4] → [8,3,3,4] and [8,3,3,4] → [8,4,3,4].*

4. **V1 (A vs B) - HIGH Case**  
   - When A > B:  
     `[A+0, B+1, C+0, D+0]`  
     *Observed in step 5: [8,4,3,3] → [8,5,3,3].*

**Unresolved Cases:**  
- **V2 (B vs C) - LOW Case** (B < C): No evidence provided.  
- **V3 (C vs D) - EQUAL/High Cases**: No evidence provided.  
- **V1 (A vs B) - EQUAL/LOW Cases**: No evidence provided.  

**Applicability:**  
- Rules apply only to the specific comparison cases observed.  
- Unobserved cases (e.g., V2 when B < C) remain untested and cannot be inferred from this trajectory.  

**Trajectory ID:** H12  
**Evidence:** Steps 1–5 confirm the above rules.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill: V3 Action Rules**  
- **Observations from trajectory H13:**  
  - When **V3** is opened and **C > D** (HIGH), the change vector is `[0, -1, -1, 0]` (B and C decrease by 1).  
  - When **V3** is opened and **C == D** (EQUAL), the change vector is `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **Unresolved Cases:**  
  - The **C < D** (LOW) case for **V3** is untested in this trajectory.  
- **Applicability:**  
  - These rules apply exclusively when **V3** is the active valve. Other valves (V1, V2) are not evaluated here.  

Trajectory H13 confirms V3's behavior for HIGH and EQUAL comparisons but does not provide evidence for the LOW case.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, opening V1 increases **B by +1**.  
  *Evidence:* Trajectory H14 steps 3-6 (e.g., [7,2,4,10] → [7,3,4,10], [7,3,4,10] → [7,4,4,10], etc.).
  
- **V2 (B-C):**  
  - **B = C (EQUAL):** Opens V2 → **A +1, B -1, D +1**.  
    *Evidence:* Step 1 of H14 ([6,4,4,8] → [7,3,4,9]).  
  - **B < C (LOW):** Opens V2 → **B -1, D +1**.  
    *Evidence:* Step 2 of H14 ([7,3,4,9] → [7,2,4,10]).  
  - **B > C (HIGH):** Opens V2 → **D -1**.  
    *Evidence:* Step 6 of H14 ([7,5,4,10] → [7,5,4,9]).  

**Unresolved Cases:**  
- V1's **EQUAL** (A=B) and **LOW** (A < B) scenarios are untested in this trajectory.  
- V3 (C-D) rules are not observed in the provided data.  

**Applicability:**  
The rules above apply to the observed comparison cases in H14. Unobserved cases remain hypotheses.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Action Rules from Trajectory H15

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - *When A is LOW relative to B (A < B), opening V1 increases A by 1 and decreases B by 1.*  
   - Observed in steps: `[8,9,6,8]` → `[9,8,6,6]` (step 6).  
   - Confirmed by consistent `[+1, -1, 0, 0]` delta for V1 in LOW comparison cases.

2. **V2 (B-C comparison):**  
   - *When B is HIGH relative to C (B > C), opening V2 decreases D by 1.*  
   - Observed in steps: `[7,10,6,8]` → `[7,10,6,7]` (step 1), and repeated in steps 3–5 and 7–8.  
   - Confirmed by consistent `[0, 0, 0, -1]` delta for V2 in HIGH comparison cases.

**Unresolved Cases:**  
- No evidence for V1 in EQUAL (A=B) or HIGH (A>B) comparisons.  
- No evidence for V2 in EQUAL (B=C) or LOW (B<C) comparisons.  
- No evidence for V3 (C-D comparison) in this trajectory.

**Applicability:**  
- Rules apply to the observed comparison cases in this instance.  
- Trajectory H15 confirms these rules but does not rule out alternative behaviors for untested cases.  

**Example:**  
If V2 is opened and B > C, D decreases by 1 (as seen in steps 1, 3–5, 7–8). If V1 is opened and A < B, A increases by 1 while B decreases by 1 (as seen in steps 6).  

**Untested Possibility:**  
The effect of V2 when B = C or B < C remains unknown. Similarly, V1’s behavior in EQUAL or HIGH comparisons is not established here.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**  
- **V2 (B and C):** When **B < C** (LOW), the change vector is **[0, -1, 0, +1]**.  
  - Example: In step 2 of H16, opening V2 reduced B by 1 and increased D by 1.  
- **V3 (C and D):** When **C > D** (HIGH), the change vector is **[0, -1, -1, 0]**.  
  - Example: In step 1 of H16, opening V3 reduced B and C by 1 each.  

**Unresolved Cases:**  
- No observations for V1 (A and B) or other comparison cases (EQUAL, HIGH for V2/V3).  
- No evidence for V2 in HIGH (C > B) or LOW (B < C) beyond the observed case.  

**Limitations:**  
- A single trajectory cannot confirm these rules apply universally.  
- Alternative explanations (e.g., different change vectors for other comparison cases) remain possible.  

**Trajectory Cited:**  
- H16: Demonstrates V2 (LOW) and V3 (HIGH) effects.  

**Applicability:**  
- Use observed rules for V2 (B < C) and V3 (C > D) in similar scenarios, but verify with additional data.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** Increases A by 1, decreases B by 1, increases D by 1. (Trajectory H17, step 4)
  - **EQUAL (A = B):** Decreases A by 1, increases B by 1. (Trajectory H17, step 5)
- **V2 (B-C):**
  - **HIGH (B > C):** Decreases D by 1. (Trajectory H17, step 2)
- **V3 (C-D):**
  - **LOW (C < D):** Increases B by 1. (Trajectory H17, steps 1 and 3)

**Unresolved Cases:**
- **V1:** Effects for **HIGH (A > B)** and other scenarios (e.g., C, D changes) are untested.
- **V2:** Effects for **EQUAL (B = C)** or **LOW (B < C)** are untested.
- **V3:** Effects for **EQUAL (C = D)** or **HIGH (C > D)** are untested.

**Applicability:**
- The observed rules apply when the valve's connected tanks match the specified comparison (e.g., V1 acts on A-B, V2 on B-C, V3 on C-D). Changes to other tanks (e.g., B for V3) are inferred from the trajectory's after states.
- **Unconfirmed** whether these rules are deterministic or context-dependent (e.g., budget constraints, prior steps).
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**  
- **V1 (A vs B):** If A > B (HIGH), increase B by 1.  
- **V2 (B vs C):** If B > C (HIGH), decrease D by 1.  
- **V3 (C vs D):** If C > D (HIGH), decrease B and C by 1.  

**Observations:**  
- These rules are confirmed by **trajectory H18**, where:  
  - V2 (B=6 > C=5) reduced D by 1 (step 1).  
  - V3 (C=5 > D=1) reduced B and C by 1 (step 2).  
  - V2 (B=5 > C=4) reduced D by 1 (step 3).  
  - V3 (C=4 > D=0) reduced B and C by 1 (step 4).  
  - V1 (A=8 > B=4) increased B by 1 (step 6).  

**Unresolved Cases:**  
- **EQUAL** or **LOW** comparisons (e.g., B ≤ C for V2) are untested in this trajectory.  
- No evidence rules out alternative behaviors for these cases.  

**Note:** This skill applies only to the observed HIGH cases. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V2 (B vs C) - LOW (B < C):**  
   - Change vector: `[0, -1, 0, +1]`  
   - Observed in steps: H19-1, H19-2  
   - B decreases by 1, D increases by 1.  

2. **V3 (C vs D) - HIGH (C > D):**  
   - Change vector: `[0, -1, -1, 0]`  
   - Observed in steps: H19-3, H19-7  
   - B decreases by 1, C decreases by 1.  

3. **V3 (C vs D) - EQUAL (C = D):**  
   - Change vector: `[0, -1, +1, -1]`  
   - Observed in step: H19-4  
   - B decreases by 1, C increases by 1, D decreases by 1.  

4. **V1 (A vs B) - HIGH (A > B):**  
   - Change vector: `[0, +1, 0, 0]`  
   - Observed in step: H19-5  
   - B increases by 1.  

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or LOW (A < B)  
- V2 in HIGH (B > C) or EQUAL (B = C)  
- V3 in LOW (C < D)  

**Evidence:**  
- Rules confirmed by H19’s transitions.  
- No contradictions observed.  
- Untested cases remain hypothetical.  
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Trajectory H20

**Supported Rules:**  
1. **V1 (A-B):**  
   - **HIGH (A > B):** `[0, +1, 0, 0]` (observed in steps 3-7).  
   - **EQUAL (A = B):** `[-1, +1, 0, 0]` (observed in step 7).  
   - **LOW (A < B):** `[+1, -1, 0, +1]` (observed in step 8).  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** `[+1, -1, 0, +1]` (observed in step 1).  
   - **LOW (B < C):** `[0, -1, 0, +1]` (observed in step 2).  
   - **HIGH (B > C):** *Unobserved* (no evidence in trajectory).  

3. **V3 (C-D):**  
   - **LOW (C < D):** `[0, +1, 0, 0]` (observed in step 5).  
   - **EQUAL (C = D):** *Unobserved*.  
   - **HIGH (C > D):** *Unobserved*.  

**Unresolved Cases:**  
- **V2 HIGH** (B > C) and **V3 EQUAL/HIGH** (C = D or C > D) are untested and cannot be ruled out.  

**Observations from H20:**  
- V1 adjusts B when A and B are imbalanced, with distinct deltas per comparison.  
- V2 modifies B and D when B and C are equal or B < C.  
- V3 increases B when C < D, but its behavior in other cases is unknown.  

**Limitations:**  
- No evidence confirms or denies V2 HIGH or V3 EQUAL/HIGH rules. Alternative explanations remain possible.
</trajectory_skill>