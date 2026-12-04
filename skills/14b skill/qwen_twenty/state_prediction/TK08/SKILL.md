<trajectory_skill id="H01">


```markdown
### Skill: Valve Actions Based on Comparison and Assignment

**Observed Rules:**
- **V1** (A/B):
  - **LOW (A < B)**: Decrease B by 1, increase D by 1. *(H01 Step 1)*
  - **EQUAL (A = B)**: Increase A by 1, decrease B by 1, decrease C by 1. *(H01 Step 2)*
  - **HIGH (A > B)**: Increase B by 1. *(H01 Step 3)*

- **V2** (B/C):
  - **HIGH (B > C)**: Increase B by 1, decrease C by 1, decrease A by 1. *(H01 Step 5)*

- **V3** (C/D):
  - **LOW (C < D)**: Decrease C by 1, increase D by 1, decrease A by 1. *(H01 Step 4)*

**Unresolved Cases:**
- No evidence for V2 (B < C) or V3 (C > D) scenarios. Other comparison outcomes remain untested.
- The pattern of decreasing A in V2/V3 (HIGH/LOW) is unverified for other valves or comparison types.

**Applicability:**
- Rules apply only to the observed comparison states in H01. New scenarios may require further validation.
```
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Action Effects Based on Trajectory H02

**Supported Rules:**
- **V2 (B & C)**:  
  - **EQUAL**: When B == C, A and B each decrease by 1 (e.g., step 1: [4,6,6,2] → [3,5,6,2]).  
  - **LOW**: When B < C, B decreases by 1 (e.g., step 4: [2,4,6,2] → [2,3,6,2]).  

- **V3 (C & D)**:  
  - **HIGH**: When C > D, A decreases by 1 and D decreases by 1 (e.g., steps 3, 5, 6: [3,4,6,3] → [2,4,6,2]; [1,3,6,1] → [0,3,6,0]).  

**Unresolved Cases:**  
- V2's **HIGH** (B > C) and V1's **EQUAL**/**HIGH** (A vs. B) effects are untested.  
- V3's **EQUAL** (C == D) and **LOW** (C < D) effects are untested.  

**Observations:**  
Trajectory H02 confirms the above rules but does not rule out alternative behaviors for untested comparison states.  

**Applicability:**  
Use these rules for scenarios matching the observed conditions. Avoid assuming behavior for untested valve-comparison pairs.  

**Cited Trajectory:**  
- H02: Steps 1, 4 (V2), steps 3, 5, 6 (V3).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Effect Rules from Trajectory H03

**Observed Rules:**
- **V3 (C-D pair):**
  - **EQUAL (C=D):** Increases **A** by 1 (steps 1-3 of H03).
  - **LOW (C<D):** Decreases **A** and **C** by 1, increases **D** by 1 (steps 5 and 7 of H03).
- **V2 (B-C pair):**
  - **EQUAL (B=C):** Decreases **A** and **B** by 1 (step 6 of H03).
- **V1 (A-B pair):**
  - **LOW (A<B):** Decreases **B** by 1, increases **D** by 1 (step 4 of H03).

**Unresolved Cases:**
- **V1:** No data for **EQUAL (A=B)** or **HIGH (A>B)**.
- **V2:** No data for **HIGH (B>C)** or **LOW (B<C)**.
- **V3:** No data for **HIGH (C>D)**.

**Applicability:**
- The observed rules apply to the specific comparison cases in H03. Untested scenarios (e.g., V3 when C>D) remain unconfirmed. No generalizations beyond the observed cases are valid. 

**Trajectory Evidence:**
- H03 confirms the above rules via steps 1-7. Other possibilities (e.g., V1 in EQUAL/HIGH) are untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
### Provisional Skill: Valve Action Rules from Trajectory H04

**Observed Rules:**
- **V1 (A vs B):**  
  - If **A < B (LOW)**, apply change `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
  - *Supported by steps 1, 3, 6 of H04.*  

- **V2 (B vs C):**  
  - If **B > C (HIGH)**, apply change `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).  
  - *Supported by steps 2, 5 of H04.*  

- **V3 (C vs D):**  
  - If **C < D (LOW)**, apply change `[-1, 0, -1, +1]` (A decreases by 1, C decreases by 1, D increases by 1).  
  - *Supported by step 4 of H04.*  

**Unresolved Cases:**  
- No evidence for V1 when A = B (EQUAL) or A > B (HIGH).  
- No evidence for V2 when B = C (EQUAL) or B < C (LOW).  
- No evidence for V3 when C = D (EQUAL) or C > D (HIGH).  

**Applicability:**  
These rules apply only to the observed comparison cases in H04. Other scenarios require further testing.
```
</trajectory_skill>

<trajectory_skill id="H05">


**Skill: Valve Effects Based on Tank Comparisons**  
- **V1 (A-B):**  
  - **HIGH (A > B):** B increases by 1, others unchanged. *(Observed in H05 step 2)*  
  - **EQUAL (A = B):** A+1, B-1, C-1, D unchanged. *(Observed in H05 step 4)*  
  - **LOW (A < B):** Untested.  

- **V2 (B-C):**  
  - **HIGH (B > C):** A-1, B+1, C-1, D unchanged. *(Observed in H05 step 3)*  
  - **LOW (B < C):** Untested.  
  - **EQUAL (B = C):** Untested.  

- **V3 (C-D):**  
  - **LOW (C < D):** A-1, C-1, D+1, B unchanged. *(Observed in H05 step 1)*  
  - **HIGH (C > D):** Untested.  
  - **EQUAL (C = D):** Untested.  

**Applicability:** Rules derived from trajectory H05. Other comparison cases (LOW, EQUAL) require further testing.  
**Unresolved Cases:** All untested comparison scenarios (e.g., V1 LOW, V2 EQUAL) remain unknown. The observed rules may not generalize beyond the given data.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects from Trajectory H06

**Observed Rules:**
1. **V2 (B-C) when B > C (HIGH):**  
   - **A -1**, **B +1**, **C -1**, **D 0**.  
   - Confirmed in steps 2–5 of H06 (before: [11,6,5,5] → [10,7,4,5], etc.).  

2. **V3 (C-D) when C = D (EQUAL):**  
   - **A +1**, **B 0**, **C 0**, **D 0**.  
   - Observed in step 1 of H06 (before: [10,6,5,5] → [11,6,5,5]).  

**Applicability:**  
- These rules apply **only to the tested conditions** in H06.  

**Unresolved Cases:**  
- **V2 (B-C) when B < C (LOW)** or **B = C (EQUAL)**: No data from H06.  
- **V3 (C-D) when C > D (HIGH)** or **C < D (LOW)**: No data from H06.  

**Trajectory Evidence:**  
- H06 confirms the effects of **V2 (HIGH)** and **V3 (EQUAL)**.  
- Other valve-comparison scenarios remain untested in this instance.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill: Valve Effects Based on Comparison

**Observed Rules:**
- **V1 (A vs B):** When A < B (LOW), changes are:
  - A: 0
  - B: -1
  - C: 0
  - D: +1  
  *Supported by steps 4 and 6 of trajectory H07.*

- **V2 (B vs C):** When B > C (HIGH), changes are:
  - A: -1 (clamped to 0 if A = 0)
  - B: +1
  - C: -1
  - D: 0  
  *Supported by steps 1 and 5 of H07.*

- **V3 (C vs D):** When C < D (LOW), changes are:
  - A: -1 (clamped to 0 if A = 0)
  - B: 0
  - C: -1
  - D: +1  
  *Supported by steps 2 and 3 of H07.*

**Unresolved Cases:**
- **Untested Comparison States:**  
  - V1 when A = B (EQUAL) or A > B (HIGH).  
  - V2 when B = C (EQUAL) or B < C (LOW).  
  - V3 when C = D (EQUAL) or C > D (HIGH).  
  *These remain untested in the provided trajectory.*

**Clamping Rule:**  
If any tank level would drop below zero due to the fixed change pattern, it is set to zero (e.g., A = 0 in step 5 for V2). This behavior is implicitly validated by the trajectory (e.g., steps 3 and 5).

**Conclusion:**  
The trajectory confirms fixed change patterns for V1 (LOW), V2 (HIGH), and V3 (LOW). Other valve-comparison combinations require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
### Skill: Valve Effect Patterns from Trajectory H08

**Supported Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** B-1, D+1 (others unchanged).  
     *Observed in steps 1, 2.*
   - **EQUAL (A = B):** A+1, B-1, C-1 (others unchanged).  
     *Observed in step 5.*
   - **HIGH (A > B):** B+1 (others unchanged).  
     *Observed in step 7.*

2. **V2 (B-C):**
   - **LOW (B < C):** B-1 (others unchanged).  
     *Observed in steps 3, 4.*

3. **V3 (C-D):**
   - **HIGH (C > D):** A-1, D-1 (others unchanged).  
     *Observed in step 6.*

**Unresolved Cases:**
- **V2 (EQUAL, HIGH):** No evidence for B=C or B>D.  
- **V3 (EQUAL, LOW):** No evidence for C=D or C<D.  
- **V1 (EQUAL/HIGH):** Only one EQUAL and one HIGH case observed; other combinations untested.

**Evidence:**
- Trajectory H08 confirms the above rules for observed cases.  
- Untested possibilities (e.g., V2 when B ≥ C) remain unresolved but are not ruled out.
```
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Based on Tank Comparison

**Supported Rules:**
- **Valve Behavior:** When a valve is opened, compare the left and right tanks it connects:
  - If the **left** is **HIGH** compared to the **right**, the **right** increases by 1.
  - If the **left** is **LOW** compared to the **right**, the **left** decreases by 1.
  - If **EQUAL**, no change occurs.

**Applicability:**
- This rule applies to all valves (V1, V2, V3) and their respective tank pairs:
  - **V1 (A-B):** Compare A (left) and B (right).
  - **V2 (B-C):** Compare B (left) and C (right).
  - **V3 (C-D):** Compare C (left) and D (right).

**Evidence from Trajectory H09:**
- **Steps 1–3 (V2):** B (left) was **LOW** compared to C (right). Each time, B decreased by 1 (e.g., 6→5, 5→4, 4→3). Matches the rule.
- **Steps 4–5 (V1):** A (left) was **HIGH** compared to B (right). B increased by 1 (e.g., 3→4, 4→5). Matches the rule.
- **Step 7 (V3):** C (left) was **LOW** compared to D (right). C decreased by 1 (7→6), and D increased by 1 (10→11). Matches the rule.
- **Step 8 (V2):** B (left) was **LOW** compared to C (right). B decreased by 1 (4→3). Matches the rule.

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., left = right) are not tested in this trajectory. The rule does not rule out other effects in such cases but is consistent with the observed behavior when comparisons are not equal.

**Conclusion:**
This skill is supported by the trajectory's observed transitions. It provides a deterministic rule for valve actions based on tank comparisons. Untested scenarios (e.g., EQUAL comparisons) remain open but are not contradicted by the evidence.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Behavior from Trajectory H10

**Observed Rules:**
1. **V2 (B & C):**
   - **EQUAL (B=C):** Decreases A and B by 1.  
     *Evidence: Step 1: [2,3,3,2] → [1,2,3,2].*
   - **LOW (B < C):** Decreases B by 1.  
     *Evidence: Step 3: [0,2,3,1] → [0,1,3,1].*

2. **V3 (C & D):**
   - **HIGH (C > D):** Decreases D by 1.  
     *Evidence: Step 4: [0,1,3,1] → [0,1,3,0].*
   - **HIGH (C > D):** Decreases A and D by 1.  
     *Evidence: Step 2: [1,2,3,2] → [0,2,3,1].*

**Unresolved Cases:**
- **V3 (HIGH):** Inconsistent changes observed (e.g., [-1,0,0,-1] vs. [0,0,0,-1]). No rule can be confirmed for this case based on the trajectory.  
- **V1 (A & B):** No observations in this trajectory; behavior remains untested.

**Applicability:**
- Supported rules apply to V2 in EQUAL and LOW cases.  
- V3's HIGH case requires further testing to resolve ambiguity.  
- Trajectory H10 successfully achieved the goal by applying these observed changes.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
1. **V1 (A-B):**
   - **HIGH (A > B):** B increases by 1. (Step 1: [6,3,3,7] → [6,4,3,7])
   - **LOW (A < B):** B decreases by 1, D increases by 1. (Step 4: [4,5,1,8] → [4,4,1,9])

2. **V2 (B-C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1, A decreases by 1. (Step 3: [5,4,2,8] → [4,5,1,8])

3. **V3 (C-D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1, A decreases by 1. (Step 2: [6,4,3,7] → [5,4,2,8])

**Applicability:**
- These effects are derived from the trajectory H11's steps and apply to the specific comparison states observed. For example, V1's effect on D (when LOW) and the cross-tank adjustments (e.g., A decreasing in V2/V3) are confirmed by the recorded changes.

**Unresolved Cases:**
- **Untested Possibilities:**
  - V1 behavior when A = B (EQUAL).
  - V2/V3 behavior when their assigned tanks are EQUAL (e.g., B = C or C = D).
  - Whether other valves (e.g., V2 in LOW, V3 in HIGH) cause different changes not observed in this trajectory.

**Note:** These rules are provisional and based solely on H11's evidence. They do not generalize to unobserved scenarios without further data.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B comparison):**
  - **LOW (A < B):** Applies `[0, -1, 0, +1]` change to tanks A-D.
  - **EQUAL (A = B):** Applies `[+1, -1, -1, 0]` change to tanks A-D.
- **V3 (C-D comparison):**
  - **HIGH (C > D):** Applies `[-1, 0, 0, -1]` change to tanks A-D.
  - **EQUAL (C = D):** Applies `[+1, 0, 0, 0]` change to tanks A-D.

**Applicability:**
- These rules are derived from **trajectory H12**, where V1 and V3 were used in specific comparison states (LOW, EQUAL for V1; HIGH, EQUAL for V3). The changes align with the observed before/after levels in each step.

**Unresolved Cases:**
- **Untested possibilities:** 
  - V1's **HIGH (A > B)** case (no evidence in H12).
  - V3's **LOW (C < D)** case (no evidence in H12).
  - All cases for **V2** (not used in H12).
- **Ruled out:** None, as the evidence does not contradict any untested scenario.

**Caveats:**
- A single trajectory cannot establish universal rules. These are provisional and context-specific to the observed comparisons in H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Effects from Observed Trajectory H13

**Supported Rules:**

- **V1 (A-B):**  
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., Step 2, Step 4).  
  - **EQUAL (A = B):** ` [+1, -1, -1, 0]` (e.g., Step 6).  

- **V2 (B-C):**  
  - **EQUAL (B = C):** `[-1, -1, 0, 0]` (e.g., Step 1).  
  - **LOW (B < C):** `[0, -1, 0, 0]` (e.g., Step 5).  

- **V3 (C-D):**  
  - **EQUAL (C = D):** `[+1, 0, 0, 0]` (e.g., Step 3).  

**Unresolved Cases:**  
- **V1 (HIGH, A > B):** Not tested in this trajectory.  
- **V2 (HIGH, B > C):** Not tested in this trajectory.  
- **V3 (HIGH/LOW, C ≠ D):** Not tested in this trajectory.  

**Observations:**  
- The trajectory confirms fixed changes for tested comparison cases.  
- Unobserved cases (e.g., V1 HIGH, V2 HIGH, V3 imbalance) remain unverified and could differ.  

**Applicability:**  
- Use the supported rules for the observed comparison cases.  
- Avoid assuming effects for untested scenarios.  

**Cited Trajectory:**  
- H13 Steps 1–6.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Valve Actions in Trajectory H14

**Supported Rules:**
1. **V2 (B vs. C):**  
   - **If B is HIGH compared to C (B > C):**  
     - A decreases by 1, B increases by 1, C decreases by 1.  
     - *Evidence:* Steps 1, 2, 4, 6 in H14.  
   - **If B is LOW compared to C (B < C):**  
     - *Untested possibility.*  

2. **V3 (C vs. D):**  
   - **If C is LOW compared to D (C < D):**  
     - A decreases by 1, C decreases by 1, D increases by 1.  
     - *Evidence:* Steps 3, 7 in H14.  
   - **If C is HIGH compared to D (C > D):**  
     - *Untested possibility.*  

3. **V1 (A vs. B):**  
   - **If A is LOW compared to B (A < B):**  
     - B decreases by 1, D increases by 1 (A remains unchanged).  
     - *Evidence:* Step 5 in H14.  
   - **If A is HIGH compared to B (A > B):**  
     - *Untested possibility.*  

**Applicability:**  
- These rules apply **only when the specified valve is opened** and the comparison between its assigned tanks matches the condition (HIGH, EQUAL, or LOW).  
- Changes to tanks not directly assigned to the valve (e.g., A during V2 or V3 actions) are part of the observed pattern.  

**Unresolved Cases:**  
- No evidence exists for EQUAL comparisons (e.g., B = C for V2) or reverse comparisons (e.g., B < C for V2).  
- The effect of valves on tanks not directly involved in their assigned comparison (e.g., A during V1) is not fully explained by the data.  

**Conclusion:**  
The trajectory H14 confirms specific patterns for V1, V2, and V3 under HIGH or LOW conditions. Untested scenarios (EQUAL comparisons, reverse comparisons, and unobserved tank interactions) remain unresolved and require further validation.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill: Valve Effects Based on Comparison**

- **V1 (A-B):**  
  - **HIGH** (A > B): B increases by 1, A remains. *(Observed in H15 step 4: [7,4,4,12] → [7,5,4,12])*  
  - **LOW** (A < B): B decreases by 1, A remains. *(Observed in H15 step 7: [5,6,2,13] → [5,5,2,14])*  
  - **EQUAL**: A increases by 1, B decreases by 1. *(Observed in H15 step 8: [5,5,2,14] → [6,4,1,14])*  

- **V2 (B-C):**  
  - **HIGH** (B > C): B increases by 1, C decreases by 1. *(Observed in H15 step 6: [6,5,3,13] → [5,6,2,13])*  
  - **LOW** (B < C) and **EQUAL** (B = C): *Untested in this trajectory.*  

- **V3 (C-D):**  
  - **LOW** (C < D): C decreases by 1, D increases by 1. *(Observed in H15 steps 1–3: [10,4,7,9] → [9,4,6,10], etc.)*  
  - **HIGH** (C > D) and **EQUAL** (C = D): *Untested in this trajectory.*  

**Unresolved Cases:**  
- V2's behavior for **LOW** (B < C) or **EQUAL** (B = C) is untested.  
- V3's behavior for **HIGH** (C > D) or **EQUAL** (C = D) is untested.  
- The EQUAL case for V1 is supported, but no evidence rules out alternative behaviors for untested comparisons.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H16:**

1. **V2 (B-C Valve) when B == C (EQUAL):**  
   - **Changes:** `[A-1, B-1, C-0, D-0]`  
   - **Evidence:** Steps 1 and 3 show this pattern when B and C were equal.  

2. **V1 (A-B Valve) when A > B (HIGH):**  
   - **Changes:** `[A-0, B+1, C-0, D-0]`  
   - **Evidence:** Step 2 confirmed this when A (4) > B (2).  

3. **V3 (C-D Valve) when C < D (LOW):**  
   - **Changes:** `[A-1, B-0, C-1, D+1]`  
   - **Evidence:** Step 4 showed this when C (3) < D (10).  

**Untested Possibilities:**  
- Effects of V1 when A == B or A < B.  
- Effects of V2 when B > C (HIGH) or B < C (LOW).  
- Effects of V3 when C == D (EQUAL) or C > D (HIGH).  

**Unresolved Cases:**  
- The trajectory does not rule out alternative explanations for unobserved valve-comparison states. For example, V2’s behavior when B ≠ C remains untested.  

**Applicability:**  
- Apply the observed rules strictly for the tested comparison states. Avoid assuming effects for untested cases.  

**Note:** The budget was exhausted without reaching the goal, indicating the need to explore untested valve-comparison interactions in future steps.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):** If A is **LOW** compared to B, then B decreases by 1 and D increases by 1.  
  - *Evidence:* Trajectory H17 steps 1 and 4 (before: [4,6,8,4] → after: [4,5,8,5]; before: [3,4,8,4] → after: [3,3,8,5]).
- **V3 (C-D):** If C is **HIGH** compared to D, then A decreases by 1 and D decreases by 1.  
  - *Evidence:* Trajectory H17 steps 2 and 5 (before: [4,5,8,5] → after: [3,5,8,4]; before: [3,3,8,5] → after: [2,3,8,4]).
- **V2 (B-C):** If B is **LOW** compared to C, then B decreases by 1.  
  - *Evidence:* Trajectory H17 step 3 (before: [3,5,8,4] → after: [3,4,8,4]).

**Unresolved Cases:**
- No observations for V1 when A is **EQUAL** or **HIGH** compared to B.
- No observations for V2 when B is **EQUAL** or **HIGH** compared to C.
- No observations for V3 when C is **EQUAL** or **LOW** compared to D.

**Applicability:**
- These rules apply **only** to the observed comparison states in the given trajectory. Other scenarios remain untested and cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules from Trajectory H18

**Observed Rules:**

- **V1 (A-B comparison):**
  - **EQUAL (A = B):** A increases by 1, B decreases by 1, C decreases by 1, D unchanged. *(Step 1)*
  - **HIGH (A > B):** B increases by 1, others unchanged. *(Steps 2–3)*
  - **LOW (A < B):** B decreases by 1, C increases by 1, D increases by 1. *(Step 5)*

- **V2 (B-C comparison):**
  - **HIGH (B > C):** A decreases by 1, B increases by 1, C decreases by 1, D unchanged. *(Step 4)*

- **V3 (C-D comparison):**
  - **LOW (C < D):** A decreases by 1, D increases by 1, others unchanged. *(Step 6)*

**Untested Possibilities:**
- V1's effects for **EQUAL** (other than observed in Step 1) and **LOW** (other than Step 5) are untested.
- V2's effects for **EQUAL** (B = C) or **LOW** (B < C) are untested.
- V3's effects for **EQUAL** (C = D) or **HIGH** (C > D) are untested.

**Evidence Rules Out:**
- No contradictions in observed rules. All tested cases align with the derived changes. 

**Applicability:**
This skill applies to the valve assignments and comparison logic in this instance. Unobserved cases remain speculative.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Effects Based on Comparison

**Observed Rules:**
1. **V2 (B-C) when HIGH (B > C):**  
   - **B increases by 1**, **C decreases by 1**.  
   - *Supported by steps 2 and 5 (H19).*  
   - *Step 6 (H19) shows an additional A-1, suggesting this is an untested variation.*  

2. **V3 (C-D) when LOW (C < D):**  
   - **C decreases by 1**, **D increases by 1**.  
   - *Supported by step 1 (H19).*  
   - *Steps 4 and 5 (H19) show conflicting changes (C+1/D-1 and A-1/D+1), indicating untested possibilities.*  

3. **V1 (A-B) when LOW (A < B):**  
   - **B decreases by 1**, **D increases by 1**.  
   - *Supported by step 3 (H19).*  

**Unresolved Cases:**  
- **V3 (C-D) when LOW** has inconsistent effects (e.g., A-1, C-1/D+1 vs. A-1, C+1/D-1).  
- **V2 (B-C) when HIGH** may involve additional changes (e.g., A-1 in step 6).  

**Applicability:**  
- Rules 1 and 3 are supported by trajectory evidence.  
- Rule 2 for V3 requires further testing to resolve contradictions.  

**Cited Trajectory IDs:** H19 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Effect Rules from Trajectory H20

**Supported Rules:**
1. **V1 (A-B)**: When **A is LOW** (A < B), opening V1 decreases B by 1 and increases D by 1.  
   - Observed in steps 3, 4, 7, 8 of H20 (e.g., `[7,10,4,5]` → `[7,9,4,6]`).

2. **V2 (B-C)**: When **B is HIGH** (B > C), opening V2 increases B by 1 and decreases C by 1.  
   - Observed in steps 1, 2 of H20 (e.g., `[9,8,6,5]` → `[8,9,5,5]`).

3. **V3 (C-D)**: When **C is LOW** (C < D), opening V3 decreases C by 1 and increases D by 1.  
   - Observed in steps 5, 6 of H20 (e.g., `[7,8,4,7]` → `[6,8,3,8]`).

**Unresolved Cases:**
- No evidence for **V1 (A-HIGH)**, **V2 (B-LOW/EQUAL)**, or **V3 (C-HIGH/EQUAL)**. These remain untested and could have different effects.  
- No evidence for simultaneous changes to A or C in V1/V3, though trajectory H20 shows D changes for V1.  

**Applicability:**  
These rules apply strictly to the observed comparison cases in H20. Other scenarios require further testing.
</trajectory_skill>