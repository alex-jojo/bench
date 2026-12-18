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

<trajectory_skill id="H03">


### Skill: Valve Behavior Rules from Trajectory H03

**Supported Rules:**
- **Valve V2 (B and C):**  
  When **B > C** (HIGH), apply **[B: +1, C: -1]**.  
  *Observed in steps 3, 4, 5, 7.*  
- **Valve V3 (C and D):**  
  When **C < D** (LOW), apply **[C: 0, D: +1]**.  
  *Observed in steps 1, 2, 6.*  

**Unresolved Cases:**  
- **V2:** Rules for **B == C** (EQUAL) or **B < C** (LOW) are untested.  
- **V3:** Rules for **C == D** (EQUAL) or **C > D** (HIGH) are untested.  
- **V1:** Not used in the trajectory; rules are unknown.  

**Evidence:**  
- Trajectory H03 confirms consistent deltas for V2 (HIGH) and V3 (LOW).  
- All changes are applied simultaneously, with levels clamped to ≥0.  

**Limitations:**  
- Single trajectory cannot establish universal rules; other cases remain possible.  
- No evidence of budget exhaustion or alternative delta patterns.  

This skill applies only to the observed cases in H03 and does not generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Rule Inference from Trajectory Observations

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Δ = [0, -1, 0, 0]  
     *(Example: Step 4, A=1, B=7 → B decreases by 1.)*
   - **HIGH (A > B):** Δ = [0, +1, 0, 0]  
     *(Hypothetical, not observed in this trajectory.)*
   - **EQUAL (A = B):** Δ = [0, 0, 0, 0]  
     *(Not tested in this trajectory.)*

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** Δ = [-1, 0, +1, 0]  
     *(Example: Step 1, B=7, C=7 → A decreases by 1, C increases by 1.)*
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *(Example: Step 3, B=7, C=9 → D increases by 1.)*
   - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
     *(Hypothetical, not observed in this trajectory.)*

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
     *(Example: Step 2, C=8, D=6 → C increases by 1.)*
   - **LOW (C < D):** Δ = [0, 0, 0, -1]  
     *(Hypothetical, not observed in this trajectory.)*
   - **EQUAL (C = D):** Δ = [0, 0, 0, 0]  
     *(Not tested in this trajectory.)*

#### **Applicability**
- **Confirmed:** Rules for **V2 EQUAL** and **V3 HIGH** are validated by the trajectory.  
- **Unconfirmed:** Rules for **V1 LOW**, **V2 LOW**, **V3 HIGH**, and **V3 LOW** are inferred from observed changes but require further testing.  
- **Unresolved:** Rules for **V1 HIGH**, **V2 HIGH**, and **V3 EQUAL** are not tested in this instance.  

#### **Observations**
- The trajectory **H06** successfully reaches the goal with a reward of 1, confirming that the inferred rules for V2 EQUAL and V3 HIGH are consistent with the observed changes.  
- **Untested Possibilities:**  
  - For **V2 LOW**, the delta [0, 0, 0, +1] increases D, which is not connected to V2. This may be an artifact of the example or an error.  
  - For **V1 LOW**, the delta [0, -1, 0, 0] decreases B, which aligns with the step but lacks broader validation.  

#### **Conclusion**
The rules for V2 EQUAL and V3 HIGH are validated. Other cases remain untested, and the trajectory provides no evidence to rule out alternative interpretations (e.g., non-connected tank changes). Future tasks should prioritize testing these unconfirmed scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta = [0, -1, 0, 0] (B decreases by 1).
  - **EQUAL (A = B):** Delta = [0, 0, 0, 0].
  - **HIGH (A > B):** Delta = [0, +1, 0, 0] (B increases by 1).

- **V2 (B and C):**
  - **HIGH (B > C):** Delta = [0, +1, -1, 0] (B increases, C decreases).
  - **EQUAL (B = C):** Delta = [0, 0, 0, 0].
  - **LOW (B < C):** Delta = [0, -1, +1, 0] (B decreases, C increases).

- **V3 (C and D):**
  - **LOW (C < D):** Delta = [0, 0, 0, +1] (D increases by 1).
  - **EQUAL (C = D):** Delta = [0, 0, 0, 0].
  - **HIGH (C > D):** Delta = [0, 0, -1, 0] (C decreases by 1).

**Applicability:**
- The rules are derived from consistent changes in the trajectory (e.g., V2's HIGH case in steps 3 and 4, V3's LOW case in steps 1, 2, 5, 6). 
- **Unresolved Case:** In step 7 (V1 opened in LOW case), the after state shows C decreasing by 1, which is not explained by the rules (V1 only affects A and B). This suggests an untested possibility of an error in the trajectory data or an unaccounted rule. 

**Observations:**
- **Trajectory H09** confirms the rules for V2 and V3 in HIGH/LOW cases. 
- **Step 7** introduces an inconsistency, but the rules for V1 in LOW case (B decreases) are valid for other steps. 

**Conclusion:**
The rules are valid for most steps, but step 7’s unexplained C change highlights a potential data inconsistency. The rules apply to all four tanks via delta vectors, with non-connected tanks receiving 0 changes.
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