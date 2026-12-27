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

<trajectory_skill id="H09">


The supported rules are derived from the provided trajectory, where each valve's effect is determined by the comparison between its assigned tanks before opening.  

**Rules:**  
- **V1 (A, B):**  
  - **HIGH (A > B):** Delta [0, +1] (A unchanged, B increases by 1).  
  - **Unresolved:** No evidence for EQUAL or LOW cases.  

- **V2 (B, C):**  
  - **LOW (B < C):** Delta [-1, 0] (B decreases by 1, C unchanged).  
  - **Unresolved:** No evidence for HIGH or EQUAL cases.  

- **V3 (C, D):**  
  - **LOW (C < D):** Delta [0, 0, -1, +1] (C decreases by 1, D increases by 1).  
  - **Unresolved:** No evidence for HIGH or EQUAL cases.  

**Unresolved Cases:**  
- Other comparison cases (HIGH, EQUAL) for all valves are not tested in the trajectory.  
- The rules for V1, V2, and V3 in non-LOW (for V2/V3) or non-HIGH (for V1) comparisons remain unverified.  

**Evidence:**  
- V1's HIGH case is confirmed by steps 4 and 5.  
- V2's LOW case is confirmed by steps 1–3, 6, and 8.  
- V3's LOW case is confirmed by step 7.  

**Untested Possibilities:**  
- Valves may behave differently in HIGH or EQUAL comparisons (e.g., V2 in HIGH could have a different delta).  
- The trajectory does not include cases where tanks are equal (EQUAL) for any valve.  

This skill is based on the observed data and cannot generalize beyond the tested cases.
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

<trajectory_skill id="H13">


The supported rules for the instance are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks based on the comparison case between its controlled tanks. 

**Rules:**
- **V1 (A/B):**
  - **LOW (A < B):** Delta `[0, -1, 0, +1]` (A unchanged, B decreases by 1, D increases by 1).
  - **EQUAL (A = B):** Delta `[+1, -1, -1, 0]` (A increases by 1, B decreases by 1, C decreases by 1).
- **V2 (B/C):**
  - **EQUAL (B = C):** Delta `[-1, -1, 0, 0]` (A and B decrease by 1).
  - **LOW (B < C):** Delta `[0, 0, 0, 0]` (no change).
- **V3 (C/D):**
  - **EQUAL (C = D):** Delta `[+1, 0, 0, 0]` (A increases by 1).

**Unresolved Cases:**
- **V1** in **HIGH (A > B)**: No data in the trajectory.
- **V2** in **HIGH (B > C)**: No data.
- **V3** in **HIGH (C > D)**: No data.
- **V2** in **EQUAL** (step 5) has a delta of `[0, 0, 0, 0]`, which contradicts the earlier rule for EQUAL (step 1), but this is an exception not covered by the given data.

**Evidence:**
- Trajectory ID: **H13**. Steps 1–6 validate the rules for V1 (LOW/EQUAL), V2 (EQUAL/LOW), and V3 (EQUAL). The discrepancy in V2's EQUAL case (step 5) suggests an exception not captured by the rules. 

**Conclusion:** The rules are supported by the trajectory's steps, but other comparison cases remain untested and require further evidence.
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