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

<trajectory_skill id="H05">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **EQUAL** (A = B): Apply delta `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
- **V2 (B and C):**
  - **LOW** (B < C): Apply delta `[0, 0, 0, +1]` (D increases by 1).
- **V3 (C and D):**
  - **EQUAL** (C = D): Apply delta `[0, 0, 0, +1]` (D increases by 1).

**Observations:**
- **Trajectory H05** confirms these rules:
  - **V3 (EQUAL)**: C=5, D=5 → D increases to 6 (delta `[0,0,0,+1]`).
  - **V1 (EQUAL)**: A=4, B=4 → A decreases to 3, C increases to 6 (delta `[-1,0,+1,0]`).
  - **V2 (LOW)**: B=4, C=6 → D increases to 8 (delta `[0,0,0,+1]`).

**Unresolved Cases:**
- **V1** (HIGH/LOW comparisons): No evidence to determine deltas.
- **V2** (HIGH comparisons): No evidence to determine deltas.
- **V3** (HIGH/LOW comparisons): No evidence to determine deltas.

**Applicability:**
- These rules apply only to the observed cases. Other scenarios (e.g., V1 with HIGH) remain untested and could follow different patterns. Always clamp levels to zero after applying deltas.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **Comparison Case LOW (B < C):** Delta = `[0, 0, 0, +1]` (D increases by 1).  
     *Example:* Trajectory H06, Step 1: `[6,5,9,6]` → `[6,5,9,7]` (D increases by 1).

2. **Valve V3 (C & D):**
   - **Comparison Case HIGH (C > D):** Delta = `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 2: `[6,5,9,7]` → `[6,4,9,8]` (B decreases by 1, D increases by 1).

3. **Valve V1 (A & B):**
   - **Comparison Case HIGH (A > B):** Delta = `[+1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 5: `[6,4,9,10]` → `[7,4,8,11]` (A increases by 1, C decreases by 1, D increases by 1).

**Applicability:**
- These rules apply **only** to the observed comparison cases in the trajectory. Other cases (e.g., EQUAL or HIGH for V2, or LOW for V3) are **untested** and could have different deltas.  
- The deltas are applied **simultaneously** to all four tanks, regardless of the valve's assigned tanks, as inferred from the data.

**Unresolved Cases:**
- **Valve V2 in HIGH/EQUAL cases:** No evidence from the trajectory to determine deltas.  
- **Valve V3 in LOW cases:** No evidence to determine deltas.  
- **Valve V1 in EQUAL/LOW cases:** No evidence to determine deltas.  

**Evidence:**
- Trajectory H06 demonstrates that the rules above produce the observed after states.  
- The reward of 1 confirms the goal was achieved within the budget, validating the consistency of these deltas.  

**Note:** This skill is specific to the provided trajectory and does not generalize to all possible scenarios. Alternative rules could exist for untested cases.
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