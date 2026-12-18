<trajectory_skill id="H02">


### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**
1. **Valve V3 (C/D):**
   - **EQUAL (C = D):** Δ = [-1, -1, +1, 0]  
     *Example:* Initial [3,2,7,7] → [2,1,8,7] (C/D = 7/7 → Δ for A/B/C/D: -1/-1/+1/0).
   - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
     *Example:* [2,1,9,7] → [2,1,10,7] (C/D = 9/7 → Δ for C: +1, others unchanged).

2. **Valve V1 (A/B):**
   - **HIGH (A > B):** Δ = [0, -1, +1, +1]  
     *Example:* [2,1,10,7] → [2,0,11,8] (A/B = 2/1 → Δ for B: -1, C/D: +1/+1).

3. **Valve V2 (B/C):**
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *Example:* [2,0,12,8] → [2,0,12,9] (B/C = 0/12 → Δ for D: +1).

**Unresolved Cases:**
- **V3 (LOW C < D):** No data to determine Δ.
- **V1 (EQUAL or LOW A/B):** No data to determine Δ.
- **V2 (EQUAL or HIGH B/C):** No data to determine Δ.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just connected ones.
- The delta vector depends on the **comparison case** of the valve’s connected tanks.
- The trajectory confirms that **valve V3’s EQUAL case reduces A/B and increases C**, while **HIGH case only increases C**.

**Note:** This skill applies only to the observed rules. Uncovered cases (e.g., V3 LOW, V1 EQUAL/LOW, V2 EQUAL/HIGH) remain untested and require additional data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Rule Inference from Trajectory H05

#### Supported Rules
1. **Valve V1**:
   - **Comparison Case**: HIGH (A > B)
     - **Delta Vector**: `[0, -1, +1, +1]`
     - **Applicability**: When A > B, opening V1 reduces B by 1, increases C and D by 1 each.
     - **Observation**: Confirmed in steps 1–3 of trajectory H05, where A > B consistently (8 > 7, 8 > 6, 8 > 5) and the delta vector applied matches the observed changes.

2. **Valve V2**:
   - **Comparison Case**: LOW (B < C)
     - **Delta Vector**: `[0, 0, 0, +1]`
     - **Applicability**: When B < C, opening V2 increases D by 1.
     - **Observation**: Confirmed in step 4 of trajectory H05, where B=4 < C=11, and D increased from 7 to 8.

#### Unresolved Cases
- **Valve V1**:
  - **Comparison Cases**: EQUAL (A = B) or LOW (A < B)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests HIGH.
- **Valve V2**:
  - **Comparison Cases**: EQUAL (B = C) or HIGH (B > C)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests LOW.

#### Key Evidence
- **Trajectory H05**:
  - Steps 1–3: V1 opened three times with A > B, confirming the HIGH rule.
  - Step 4: V2 opened once with B < C, confirming the LOW rule.
- **Consistency**: All deltas applied simultaneously and reset to zero if negative, as per the problem's constraints.

#### Notes
- The delta vectors for V1 and V2 apply to **all four tanks** (A–D) regardless of valve connections, implying non-local effects. This contradicts intuitive expectations but is enforced by the problem's rules.
- The success of the trajectory (reward=1) validates the inferred rules but does not rule out alternative explanations for untested cases.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** Delta = `[0, -1, +1, +1]`  
     *Example:* Initial `[7,5,5,2]` → After `[7,4,6,3]` (A=7, B=5 → A > B).  
   - **Applicability:** Confirmed in steps 1, 3, and 5 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (A < B)** or **EQUAL (A = B)** is untested.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
     *Example:* Initial `[7,3,8,4]` → After `[7,3,8,5]` (B=3, C=8 → B < C).  
   - **Applicability:** Confirmed in steps 4, 6, and 7 of trajectory H08.  
   - **Unresolved:** Behavior for **HIGH (B > C)** or **EQUAL (B = C)** is untested.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** Delta = `[0, 0, +1, 0]`  
     *Example:* Initial `[7,4,6,3]` → After `[7,4,7,3]` (C=6, D=3 → C > D).  
   - **Applicability:** Confirmed in step 2 of trajectory H08.  
   - **Unresolved:** Behavior for **LOW (C < D)** or **EQUAL (C = D)** is untested.

**Key Observations:**
- All deltas apply **simultaneously to all four tanks** (A, B, C, D) regardless of the valve's direct connection.  
- **Negative values** (e.g., `-1`) reduce tank levels, while **positive values** (e.g., `+1`) increase them.  
- **Zero deltas** leave levels unchanged.  
- **Untested cases** (e.g., V1 in LOW or EQUAL) could have different deltas, but this trajectory does not provide evidence to rule them out.  

**Caveats:**  
- This skill is derived from trajectory H08 and applies only to the observed cases.  
- Other scenarios (e.g., valves opened in different sequences or with different comparisons) may require additional rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Valve Rule Inference from Trajectory Evidence

**Supported Rules:**
1. **Valve V3 (C & D):**  
   - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
     *Observed in steps 1, 3, 5, 8.*  
     *Example: [9,10,5,6] → [8,10,5,7] (C=5 < D=6 → ΔA=-1, ΔD=+1).*

2. **Valve V1 (A & B):**  
   - **LOW (A < B):** Δ = [0, -1, -1, 0]  
     *Observed in step 2.*  
     *Example: [8,10,5,7] → [8,9,4,7] (A=8 < B=10 → ΔB=-1, ΔC=-1).*

3. **Valve V2 (B & C):**  
   - **HIGH (B > C):** Δ = [0, +1, -1, +1]  
     *Observed in steps 4, 6, 7.*  
     *Example: [7,9,4,8] → [7,10,3,9] (B=9 > C=4 → ΔB=+1, ΔC=-1, ΔD=+1).*

**Unresolved Cases:**  
- **V1 (EQUAL or HIGH):** No evidence in trajectory.  
- **V2 (EQUAL or LOW):** No evidence in trajectory.  
- **V3 (EQUAL or HIGH):** No evidence in trajectory.  

**Key Observations:**  
- The trajectory uses only specific comparison cases for each valve.  
- The rules are deterministic for observed cases but cannot generalize to untested scenarios.  
- All changes are applied simultaneously to all four tanks, even if the valve connects only two.  

**Example Trajectory (H15):**  
- **Step 2 (V1, LOW):** [8,10,5,7] → [8,9,4,7] (ΔB=-1, ΔC=-1).  
- **Step 4 (V2, HIGH):** [7,9,4,8] → [7,10,3,9] (ΔB=+1, ΔC=-1, ΔD=+1).  
- **Step 8 (V3, LOW):** [6,12,1,12] → [5,12,1,13] (ΔA=-1, ΔD=+1).  

**Conclusion:**  
The rules derived are valid for the observed cases but cannot rule out alternative behaviors for untested comparisons. Future tasks must account for this limitation.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Δ = [0, -1, -1, 0]  
    *Example:* [1,2,4,9] → [1,1,3,9] (A stays, B↓1, C↓1, D stays).
  - **EQUAL (A == B):** Δ = [0, 0, -1, 0]  
    *Example:* [1,1,3,11] → [1,1,2,11] (A/B stay, C↓1, D stays).
- **V2 (B and C):**
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* [3,2,4,6] → [3,2,4,7] (B/C stay, D↑1).
- **V3 (C and D):**
  - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
    *Example:* [3,2,4,7] → [2,2,4,8] (A↓1, B stays, C stays, D↑1).

**Unresolved Cases:**
- **V1 (HIGH A > B):** No observed data; possible Δ unknown.
- **V2 (HIGH B > C) / EQUAL (B == C):** No observed data; possible Δ unknown.
- **V3 (HIGH C > D) / EQUAL (C == D):** No observed data; possible Δ unknown.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just the connected ones.  
- The same Δ vector applies to all tanks for a given valve and comparison case.  
- Negative deltas (e.g., -1) may reduce non-connected tanks (e.g., C in V1's LOW case).  

**Note:** This skill applies only to the observed cases in the trajectory. Untested scenarios (e.g., HIGH comparisons) require further validation.
</trajectory_skill>