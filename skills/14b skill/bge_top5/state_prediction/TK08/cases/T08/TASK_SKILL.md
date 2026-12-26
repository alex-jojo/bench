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