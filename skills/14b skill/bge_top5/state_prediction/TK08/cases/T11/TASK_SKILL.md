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