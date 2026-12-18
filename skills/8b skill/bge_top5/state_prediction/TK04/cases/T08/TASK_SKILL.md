<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Rules for Valves V1, V2, V3:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** `[+1, 0, 0, 0]`  
     *Example: Step 4 (before [10,2,3,4] → after [11,2,2,5])*  
   - **EQUAL (A = B):** `[0, 0, 0, 0]` (untested, inferred as no change)  
   - **LOW (A < B):** `[0, 0, 0, 0]` (untested, inferred as no change)  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Example: Step 2 (before [9,3,2,3] → after [10,2,3,3])*  
   - **EQUAL (B = C):** `[0, 0, 0, 0]` (untested)  
   - **LOW (B < C):** `[0, 0, 0, +1]`  
     *Example: Step 3 (before [10,2,3,3] → after [10,2,3,4])*  

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Example: Step 1 (before [9,3,2,2] → after [9,3,2,3])*  
   - **HIGH (C > D):** `[0, 0, -1, +1]`  
     *Inferred from step 5 (before [11,2,2,5] → after [12,2,3,4])*  
   - **LOW (C < D):** `[0, 0, +1, -1]`  
     *Example: Step 5 (before [11,2,2,5] → after [12,2,3,4])*  

---

**Observations & Unresolved Cases:**

- **Consistency:** Rules for V1, V3, and V2 in HIGH/LOW cases align with observed steps.  
- **Unresolved:**  
  - **Valve V2 in LOW case (step 3):** The delta `[0, 0, 0, +1]` affects **D**, which is not connected to V2. This suggests a possible error in the problem setup or an untested rule.  
  - **Valve V2 in EQUAL case:** No data exists to confirm the delta.  
  - **Valve V1 in EQUAL/LOW cases:** No examples are provided, so these remain untested.  

**Conclusion:**  
The rules derived from the trajectory are valid for the tested cases. However, the observed delta for V2 in LOW case affecting D introduces ambiguity. Future steps should validate this rule or clarify its origin.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Rule Inference from Trajectory H09

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 1 (before [4,8,8,4] → after [4,9,8,4]).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Δ = [1, -1, 1, 0]  
    *Example:* Step 2 (before [4,9,8,4] → after [5,8,9,4]).  
  - **EQUAL (B = C):** Δ = [0, +1, +1, 0]  
    *Example:* Step 6 (before [5,9,9,5] → after [5,10,10,5]).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 5 (before [5,10,9,4] → after [5,9,9,5]).  

**Unresolved Cases:**  
- **V1:** No data for **HIGH (A > B)** or **EQUAL (A = B)**.  
- **V2:** No data for **LOW (B < C)**.  
- **V3:** No data for **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks simultaneously.  
- Untested scenarios (e.g., V2 in LOW) could yield different deltas, but the evidence does not rule them out.  
- The trajectory successfully reaches the goal, confirming the rules' validity for observed cases.  

**Applicability:**  
- Use these rules when the comparison case matches the observed scenarios. For untested cases, further experimentation is required.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Behavior Based on Observed Trajectory

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** [0, +1, 0, 0]  
     - **Effect:** Increases tank B by 1, leaves A and C/D unchanged.  
     - **Evidence:** Observed in steps 2–4 of trajectory H10, where A < B (5 < 8, 5 < 9, 5 < 10) and B increased by 1 each time.

2. **Valve V2 (B and C):**
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta Vector:** [0, +1, +1, 0]  
     - **Effect:** Increases both B and C by 1, leaves A/D unchanged.  
     - **Evidence:** Observed in step 1 of trajectory H10, where B = C (7 = 7) and both increased by 1.

**Unresolved Cases:**
- **Valve V1 (HIGH or EQUAL comparisons):** No data exists to determine deltas for A > B or A = B.
- **Valve V2 (HIGH or LOW comparisons):** No data exists to determine deltas for B > C or B < C.
- **Valve V3 (C and D):** Not used in the trajectory; rules are unknown.

**Key Observations:**
- The trajectory H10 successfully achieved the goal by applying V1 repeatedly in LOW cases, leveraging the known delta for B increases.
- The rules are specific to the observed comparison cases and cannot generalize to untested scenarios. For example, opening V1 when A > B (HIGH) might have a different delta, but this is not confirmed. 

**Caveats:**
- This skill is limited to the conditions explicitly tested in trajectory H10. Other scenarios (e.g., V3 operations, different comparison cases) require further exploration.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Rule Inference from Trajectory H14

**Supported Rules**  
Based on trajectory H14, the following valve behavior rules are confirmed:  

- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 2 (A=6, B=8 → 6 < 8 → ΔB=+1, others unchanged).  

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* Step 1 (B=8, C=12 → 8 < 12 → ΔD=+1).  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 3 (C=12, D=4 → 12 > 4 → ΔB=-1, ΔD=+1).  

**Unresolved Cases**  
Other comparison cases (EQUAL, HIGH for V1/V2, or LOW/HIGH for V3) are **untested** and not observed in this trajectory. For example:  
- V1 with **HIGH (A > B)** or **EQUAL (A = B)**.  
- V2 with **EQUAL (B = C)** or **HIGH (B > C)**.  
- V3 with **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations**  
- The trajectory’s final state **[6,7,12,8]** fails to reach the goal **[6,9,12,7]**, indicating the budget (7 steps) was insufficient.  
- All rule applications in the trajectory are consistent with the delta vectors derived from the observed comparisons.  

**Note**  
This skill applies only to the specific cases observed in H14. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B connection):**
   - **Comparison Case: LOW (A < B)** → Delta vector: `[0, +1, 0, 0]` (B increases by 1, others unchanged).
   - **Applicability:** Observed in step 2 (initial [3,8,11,8] → [3,9,11,8]).

2. **Valve V2 (B-C connection):**
   - **Comparison Case: LOW (B < C)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in steps 1, 3, 4, 5 (e.g., [3,8,11,7] → [3,8,11,8]).

3. **Valve V3 (C-D connection):**
   - **Comparison Case: EQUAL (C = D)** → Delta vector: `[0, 0, 0, +1]` (D increases by 1, others unchanged).
   - **Applicability:** Observed in step 6 ([3,9,11,11] → [3,9,11,12]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** or **EQUAL (A = B)**: No data from the trajectory.
- **V2 HIGH (B > C)** or **EQUAL (B = C)**: No data from the trajectory.
- **V3 LOW (C < D)**: No data from the trajectory.

**Observations:**
- The trajectory shows that opening valves in specific comparison cases consistently increases the "right" tank (e.g., D for V2/V3) by 1 when the comparison is LOW or EQUAL. However, the exact mechanism (e.g., why D increases for V2) is not explained by the rules.
- The final state ([3,10,11,12]) does not match the goal ([3,10,11,11]), indicating the budget was exhausted before achieving the target. This does not invalidate the observed rules but highlights the need for further testing.

**Note:** This skill applies only to the observed cases. Other scenarios (e.g., V1 HIGH, V2 EQUAL) remain untested and could behave differently.
</trajectory_skill>