<trajectory_skill id="H03">


**Skill Output:**

Based on the trajectory H03, the following rules are supported for valve operations:

1. **Valve V3**:
   - **Comparison: EQUAL (C = D)** → Delta vector: `[1, 0, 0, 0]` (A increases by 1, others unchanged).
   - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, -1, 1]` (A decreases by 1, C decreases by 1, D increases by 1).

2. **Valve V2**:
   - **Comparison: EQUAL (B = C)** → Delta vector: `[-1, 0, 0, 0]` (B decreases by 1, others unchanged).

3. **Valve V1**:
   - **Comparison: LOW (A < B)** → Delta vector: `[0, 0, 0, 0]` (no change).

**Unresolved Cases**:
- **High comparison cases** for all valves (e.g., V1: A > B, V2: B > C, V3: C > D) are not observed in the trajectory and cannot be inferred. These cases remain untested and may have different rules.

**Key Observations**:
- The delta vector for V3 in EQUAL case increases A by 1, which contradicts the valve's assigned tanks (C and D). This suggests a possible inconsistency in the problem setup or trajectory data.
- The delta vector for V2 in EQUAL case decreases B by 1, aligning with the valve's assigned tanks (B and C).
- The delta vector for V1 in LOW case results in no change, which may indicate a rule where the valve has no effect when the comparison is LOW.

**Conclusion**:
The supported rules are derived from the observed steps, but high comparison cases for all valves remain unresolved. The trajectory confirms specific rules for V3 (EQUAL and LOW), V2 (EQUAL), and V1 (LOW), while other scenarios require further evidence.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill Output:**

Based on trajectory H05, the following rules are supported:

1. **V1 (A/B):**
   - **HIGH (A > B):** Delta [0, +1, 0, 0] (e.g., step 2: A=7→7, B=4→5).
   - **EQUAL (A = B):** Delta [+1, -1, 0, 0] (e.g., step 4: A=6→7, B=6→5).

2. **V2 (B/C):**
   - **HIGH (B > C):** Delta [0, 0, 0, 0] (e.g., step 3: B=6→6, C=2→2).

3. **V3 (C/D):**
   - **LOW (C < D):** Delta [-1, 0, -1, +1] (e.g., step 1: C=4→3, D=5→6).

**Unresolved Cases:**
- V1 **LOW (A < B)**: No data.
- V2 **EQUAL (B = C)** or **LOW (B < C)**: No data.
- V3 **EQUAL (C = D)** or **HIGH (C > D)**: No data.

**Evidence:**
- Step 1 (V3, LOW): Confirmed delta [-1, 0, -1, +1].
- Step 2 (V1, HIGH): Confirmed delta [0, +1, 0, 0].
- Step 4 (V1, EQUAL): Confirmed delta [+1, -1, 0, 0].
- Step 3 (V2, HIGH): Confirmed delta [0, 0, 0, 0].

**Unverified Possibilities:**
- V2's EQUAL/LOW cases could involve no change (like step 3), but no data to confirm.
- V3's EQUAL/HIGH cases remain untested. 

This skill applies the observed rules to future instances, while unresolved cases require further data.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Output:**

The observed trajectory establishes the following rules for valve **V2** and **V3**, based on the provided steps:

1. **Valve V2 (B, C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
     - This is confirmed in steps 2–5, where B increases and C decreases consistently when B > C.

2. **Valve V3 (C, D):**  
   - **Comparison Case: EQUAL (C = D)**  
     - Delta: `[0, 0, 0, 0]` (no change to C or D).  
     - However, the first step’s after state shows **A increases by 1** ([10,6,5,5] → [11,6,5,5]), which contradicts the problem’s assertion that only the specified valve’s tanks are affected. This suggests an **unresolved inconsistency** in the first step’s data, possibly due to an error or special case not covered by the general rule.

**Unverified Possibility:**  
The first step’s delta for **V3** (EQUAL comparison) includes an unexpected **+1 to A**, which is not part of V3’s assigned tanks (C, D). This could imply a hidden rule or data anomaly, but the evidence does not confirm this. The general rule for V3 (EQUAL → [0,0,0,0]) is supported by the rest of the trajectory, but the first step remains unexplained.

**Supported Rules:**  
- **V2 (B, C):** HIGH → B+1, C-1.  
- **V3 (C, D):** EQUAL → C+0, D+0.  

**Resolving Uncertainty:**  
The first step’s anomaly (A increasing with V3) is untested and not confirmed by subsequent steps, so it is preserved as an unresolved case. The rules for V2 are fully validated by the trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**  
Based on the trajectory H12, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **Comparison Case LOW (A < B):** Delta = [0, -1, 0, +1].  
     - Example: Step 2 (before [5,8,3,1] → after [5,7,3,2]).  
   - **Comparison Case EQUAL (A = B):** Delta = [1, -1, -1, 0].  
     - Example: Step 5 (before [6,6,3,3] → after [7,5,2,3]).  

2. **Valve V3 (C/D):**  
   - **Comparison Case HIGH (C > D):** Delta = [-1, 0, 0, -1].  
     - Example: Step 1 (before [6,8,3,2] → after [5,8,3,1]).  
   - **Comparison Case EQUAL (C = D):** Delta = [1, 0, 0, 0].  
     - Example: Step 4 (before [5,6,3,3] → after [6,6,3,3]).  

**Unresolved Cases:**  
- **Valve V2 (B/C):** No data in the trajectory to determine its rules.  
- **Valve V1 (HIGH comparison):** No evidence for A > B scenarios.  
- **Valve V3 (LOW comparison):** No evidence for C < D scenarios.  

**Evidence Rules Out:**  
- **V1 with HIGH comparison (A > B):** No observed cases to confirm or deny behavior.  
- **V3 with LOW comparison (C < D):** No observed cases to confirm or deny behavior.  

**Notes:**  
The delta vectors are applied to all four tanks simultaneously, even if the valve only connects to two tanks. This approach aligns with the trajectory’s step 4, where V3’s delta [1, 0, 0, 0] affects all tanks. The skill is derived solely from the provided trajectory and does not assume external rules.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill Output:**

Based on the provided trajectory, the following rules are supported for the valves and comparison cases:

1. **V2 (B and C):**  
   - **Comparison Case: HIGH (B > C)**  
     - Delta: `[-1, +1, -1, 0]`  
     - Applies to all four tanks.  
     - Verified in steps 1, 2, and 4.  

2. **V3 (C and D):**  
   - **Comparison Case: LOW (C < D)**  
     - Delta: `[-1, 0, -1, +1]`  
     - Applies to all four tanks.  
     - Verified in step 3.  

3. **V1 (A and B):**  
   - **Comparison Case: LOW (A < B)**  
     - Delta: `[0, -1, 0, 0]`  
     - Applies to all four tanks.  
     - Verified in step 5.  

**Unresolved Case:**  
Step 6 (before: `[1,8,0,7]`, valve: `V2`, after: `[1,8,0,7]`) contradicts the rule for V2 in HIGH. Applying the delta `[-1, +1, -1, 0]` would change A to 0, B to 9, C to -1 (→ 0), and D to 7, but the after state remains unchanged. This suggests either an error in the trajectory or an untested possibility where the delta for V2 in HIGH is not fixed.  

**Supported Rules:**  
- The rules for V2 in HIGH, V3 in LOW, and V1 in LOW are consistent with the trajectory.  
- The inconsistency in step 6 indicates that further evidence is needed to resolve the rule for V2 in HIGH.  

**Citation:**  
- Trajectory ID: `H14`  
- Observations: Steps 1, 2, 3, 5 confirm the rules, while step 6 highlights an unresolved case.
</trajectory_skill>