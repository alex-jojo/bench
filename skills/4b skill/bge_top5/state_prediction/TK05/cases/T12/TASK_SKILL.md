<trajectory_skill id="H05">


The supported rules derived from trajectory H05 are as follows:

- **V1 (A/B comparison):**  
  - **HIGH (A > B):** Delta vector `[-1, +1, 0, +1]` (A-1, B+1, C0, D+1).  
    *Example: Step 1 (before [5,2,2,10] → after [4,3,2,11]).*

- **V3 (C/D comparison):**  
  - **LOW (C < D):** Delta vector `[0, -1, +1, +1]` (A0, B-1, C+1, D+1).  
    *Example: Step 2 (before [4,3,2,11] → after [4,2,3,12]).*

- **V2 (B/C comparison):**  
  - **LOW (B < C):** Delta vector `[+1, 0, +1, 0]` (A+1, B0, C+1, D0).  
    *Example: Step 4 (before [4,1,4,13] → after [5,1,5,13]).*

**Unresolved Cases:**  
Other comparison cases (EQUAL, HIGH for V3, etc.) are not observed in the trajectory and cannot be determined. The rules for these scenarios remain untested and are not supported by the provided evidence.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Output:**

Based on trajectory H06, the following rules are supported for valve actions and comparison cases:

1. **V3 (C and D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, 0, -1]` (C remains unchanged, D decreases by 1).  
     *Evidence:* First step: Before `[5,8,7,3]` → After `[5,7,7,2]`.

2. **V2 (B and C):**  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, 0, +1, -1]` (A decreases by 1, C increases by 1, D decreases by 1).  
     *Evidence:* Second step: Before `[5,7,7,2]` → After `[4,7,8,1]`.  
   - **Comparison: LOW (B < C)** → Delta: `[+1, 0, +1, 0]` (A increases by 1, C increases by 1).  
     *Evidence:* Third and fifth steps: Before `[4,7,8,1]` → After `[5,7,9,1]` and `[4,7,10,1]` → After `[5,7,11,1]`.

3. **V1 (A and B):**  
   - **Comparison: LOW (A < B)** → Delta: `[-1, 0, 0, 0]` (A decreases by 1).  
     *Evidence:* Fourth step: Before `[5,7,10,1]` → After `[4,7,10,1]`.

**Unresolved Cases:**  
- **V3** comparisons: EQUAL (C = D) or LOW (C < D) lack data.  
- **V2** comparisons: HIGH (B > C) or EQUAL (B = C) for other steps (e.g., after fifth step, B=7, C=11 → B < C).  
- **V1** comparisons: HIGH (A > B) or EQUAL (A = B) have no evidence.  

**Notes:**  
- The delta vectors for V2 and V1 include changes to tanks outside their controlled pairs (e.g., A and D for V2), which may contradict the problem's constraint that only the specified valve's tanks are affected. This suggests potential inconsistencies in the trajectory data or rules.  
- The skill is based on the provided trajectory and does not generalize beyond the observed cases.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill Output:**

Based on the trajectory H07, the following rules are supported:

1. **Valve V1 (A/B):**
   - **Comparison: HIGH (A > B)** → Delta: `[-1, +1, 0, 0]`  
     *Example: Before [4,3,7,8] → After [3,4,7,9].*
   - **Comparison: LOW (A < B)** → Delta: `[-1, 0, +1, 0]`  
     *Example: Before [3,4,9,11] → After [2,4,10,11].*

2. **Valve V2 (B/C):**
   - **Comparison: LOW (B < C)** → Delta: `[0, 0, 0, 0]`  
     *Example: Before [4,3,9,10] → After [4,3,9,10].*

3. **Valve V3 (C/D):**
   - **Comparison: LOW (C < D)** → Delta: `[0, -1, +1, +1]`  
     *Example: Before [4,4,6,7] → After [4,3,7,8].*  
     *Note: In step 3, the delta for D increases to +2, but this contradicts the fixed rule. The trajectory may contain an inconsistency here.*

**Unresolved Cases:**
- **Valve V3 (LOW)**: The delta for D varies between +1 and +2 across steps, violating the fixed rule requirement. This suggests a possible error in the trajectory or an untested scenario where the delta depends on additional factors (e.g., tank values beyond the comparison).

**Supported Rules:**
- V1's delta is determined by the comparison between A and B, with distinct outcomes for HIGH and LOW.
- V2's delta is zero when B < C, as observed in step 4.
- V3's delta for LOW is consistent in step 1 but inconsistent in step 3, indicating a potential anomaly in the trajectory.

**Conclusion:** The rules for V1 and V2 are fully supported by the trajectory, while V3's rule for LOW is partially supported, with an unresolved inconsistency in step 3. Further evidence is needed to confirm the correct delta for V3 in LOW cases.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

**Supported Rules:**

1. **Valve V1 (A, B):**  
   - **Comparison: EQUAL** → Delta: `[ -1, 0, 0, 0 ]`  
     *Applies when A = B. A decreases by 1, B remains unchanged.*

2. **Valve V2 (B, C):**  
   - **Comparison: LOW** (B < C) → Delta: `[ +1, 0, +1, 0 ]`  
     *Applies when B < C. B increases by 1, C increases by 1.*

3. **Valve V3 (C, D):**  
   - **Comparison: HIGH** (C > D) → Delta: `[ 0, 0, 0, -1 ]`  
     *Applies when C > D. D decreases by 1, C remains unchanged.*

**Unresolved Cases:**

- **Valve V1:**  
  - **Comparison: HIGH** (A > B) or **LOW** (A < B) → No observed examples.  
  - **Delta:** Unknown. Could involve changes to A or B, but no data to infer.

- **Valve V2:**  
  - **Comparison: HIGH** (B > C) or **EQUAL** (B = C) → No observed examples.  
  - **Delta:** Unknown. Could involve changes to B or C, but no data to infer.

- **Valve V3:**  
  - **Comparison: EQUAL** (C = D) or **LOW** (C < D) → No observed examples.  
  - **Delta:** Unknown. Could involve changes to C or D, but no data to infer.

**Evidence from Trajectory H08:**  
- The rules for V1 (EQUAL), V2 (LOW), and V3 (HIGH) are confirmed by the trajectory's steps.  
- All changes are applied simultaneously, and tank levels are capped at zero if negative.  

**Untested Possibilities:**  
- The delta for V1 in HIGH or LOW cases could involve different changes (e.g., B increasing or decreasing).  
- The delta for V2 in HIGH or EQUAL cases might involve different tank updates.  
- The delta for V3 in EQUAL or LOW cases might involve changes to C or D.  

**Conclusion:**  
The trajectory confirms specific rules for V1 (EQUAL), V2 (LOW), and V3 (HIGH). Other cases remain unresolved due to insufficient data. Future steps require additional observations to infer untested rules.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**  
Based on trajectory **H12**, the rules for valve actions are:  

1. **V1 (A/B):**  
   - **Comparison_case = EQUAL or LOW (A ≤ B):** Delta = `[-1, 0, 0, 0]`.  
   - **Unresolved:** No evidence for HIGH (A > B).  

2. **V2 (B/C):**  
   - **Comparison_case = HIGH (B > C):** Delta = `[0, 0, +1, 0]`.  
   - **Unresolved:** No evidence for EQUAL or LOW.  

3. **V3 (C/D):**  
   - **Comparison_case = LOW (C < D):** Delta = `[0, 0, +1, +1]`.  
   - **Unresolved:** No evidence for EQUAL or HIGH.  

**Supported Rules:**  
- V1’s delta is fixed at `[-1, 0, 0, 0]` for EQUAL or LOW (A/B).  
- V2’s delta is `[0, 0, +1, 0]` for HIGH (B/C).  
- V3’s delta is `[0, 0, +1, +1]` for LOW (C/D).  

**Unverified Cases:**  
- V1’s HIGH (A > B) and other comparison cases for V2/V3 remain untested.  
- No evidence to confirm or refute rules for these scenarios.  

**Trajectory Evidence:**  
- Steps 1, 3, 5 (V1) and 2 (V2), 4 (V3) confirm the above rules.  
- All updates apply simultaneously, with max(0, before[i] + delta[i]).  

**Conclusion:**  
The rules are derived from observed cases in **H12**, but untested scenarios (e.g., V1 HIGH, V2 EQUAL/LOW, V3 EQUAL/HIGH) require further data.
</trajectory_skill>