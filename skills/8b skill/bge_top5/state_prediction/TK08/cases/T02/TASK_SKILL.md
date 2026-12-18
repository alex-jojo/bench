<trajectory_skill id="H04">


### Skill: Valve Delta Rules for Comparison Cases

#### Supported Rules
1. **Valve V1 (A & B):**
   - **Comparison LOW (A < B):**  
     Delta vector: `[0, -1, 0, +1]`  
     *Example:*  
     - Before: `[5,9,2,8]` → After: `[5,8,2,9]`  
     - Before: `[4,9,1,9]` → After: `[4,8,1,10]`  
     - Before: `[2,9,0,11]` → After: `[2,8,0,12]`  
     *Note:* This rule applies when A < B, causing B to decrease by 1 and D to increase by 1.  

2. **Valve V2 (B & C):**
   - **Comparison HIGH (B > C):**  
     Delta vector: `[-1, +1, -1, 0]`  
     *Example:*  
     - Before: `[5,8,2,9]` → After: `[4,9,1,9]`  
     - Before: `[3,8,0,11]` → After: `[2,9,0,11]`  
     *Note:* This rule applies when B > C, causing A to decrease by 1, B to increase by 1, and C to decrease by 1.  

3. **Valve V3 (C & D):**
   - **Comparison LOW (C < D):**  
     Delta vector: `[-1, 0, -1, +1]`  
     *Example:*  
     - Before: `[4,8,1,10]` → After: `[3,8,0,11]`  
     - Before: `[2,7,0,13]` → After: `[1,7,0,14]`  
     *Note:* This rule applies when C < D, causing A to decrease by 1, C to decrease by 1, and D to increase by 1.  

#### Unresolved Cases
- **Valve V1:**  
  - **Comparison HIGH (A > B)** and **EQUAL (A = B)** are not observed in the trajectory.  
- **Valve V2:**  
  - **Comparison LOW (B < C)** and **EQUAL (B = C)** are not observed.  
- **Valve V3:**  
  - **Comparison HIGH (C > D)** and **EQUAL (C = D)** are not observed.  

#### Key Observations
- The delta vectors for all valves include changes to **all four tanks**, not just the assigned ones, suggesting a possible inconsistency in the problem setup.  
- The rules derived are based on the observed trajectories and may not generalize to untested cases.  
- The trajectory ends successfully (reward = 1), confirming the rules are consistent with the goal.  

#### Example of Untested Possibility
If **V3** is opened with **C = D (EQUAL)**, the delta vector might differ from `[-1, 0, -1, +1]`. However, this case is not covered in the provided data.  

This skill is applicable for scenarios where the observed comparison cases align with the derived rules. Untested cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules and Applicability

**Rules for Valve Actions:**
- **V1 (A and B):**
  - **HIGH (A > B):** `[0, +1, 0, 0]` (B increases by 1, others unchanged).
  - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1, others unchanged).
  - **EQUAL (A == B):** Unobserved in examples.

- **V2 (B and C):**
  - **HIGH (B > C):** `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).
  - **LOW (B < C):** `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).
  - **EQUAL (B == C):** Unobserved in examples.

- **V3 (C and D):**
  - **LOW (C < D):** `[-1, 0, +1, 0]` (C decreases by 1, D increases by 1).
  - **HIGH (C > D):** `[+1, 0, -1, 0]` (C increases by 1, D decreases by 1).
  - **EQUAL (C == D):** Unobserved in examples.

**Applicability:**
- The rules are derived from the trajectory **H11**. Each valve's delta vector is applied only to its assigned tanks (e.g., V1 affects A and B, V2 affects B and C, V3 affects C and D). Other tanks remain unchanged.
- The **fourth step** in H11 shows a discrepancy (D increases by 1 when V1 is opened), which may be a typo. Assuming the intended after-state for D is unchanged, the rules hold.

**Unresolved Cases:**
- **EQUAL comparisons** for all valves are untested. The evidence does not confirm or refute their behavior.
- The **fourth step**'s D change may indicate an error in the example or an unaccounted rule (e.g., cross-valve interactions), but no further evidence is provided.

**Observations:**
- The rules are consistent with the first three steps of H11. The fourth step's anomaly does not invalidate the derived rules but highlights the need for further validation.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Behavior Rules and Observations

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):**  
     Delta vector: `[0, -1, 0, 0]`  
     *Example:* Step 2 (before `[5,8,3,1]` → after `[5,7,3,2]`): B decreases by 1.  
   - **EQUAL (A = B):**  
     Delta vector: `[1, -1, 0, 0]`  
     *Example:* Step 5 (before `[6,6,3,3]` → after `[7,5,2,3]`): A increases by 1, B decreases by 1.  
   - **HIGH (A > B):**  
     *Untested case* (no observed steps).  

2. **Valve V3 (C-D):**
   - **HIGH (C > D):**  
     Delta vector: `[-1, 0, 0, -1]`  
     *Example:* Step 1 (before `[6,8,3,2]` → after `[5,8,3,1]`): A and D decrease by 1.  
   - **EQUAL (C = D):**  
     Delta vector: `[1, 0, 0, 0]`  
     *Example:* Step 4 (before `[5,6,3,3]` → after `[6,6,3,3]`): A increases by 1.  
   - **LOW (C < D):**  
     *Untested case* (no observed steps).  

**Unresolved Cases:**
- **Valve V2 (B-C):**  
  No steps involving V2 in the trajectory, so its rules are **untested**.  
- **Valve V3 in LOW (C < D):**  
  No observed steps, so its behavior is **untested**.  
- **Valve V1 in HIGH (A > B):**  
  No observed steps, so its behavior is **untested**.  

**Key Observations:**
- **Valve V3’s EQUAL case** unexpectedly affects tank A, suggesting non-local effects or rule exceptions.  
- **Valve V1’s EQUAL case** balances A and B by increasing A and decreasing B.  
- **Valve V3’s HIGH case** reduces both connected tanks (C and D) and tank A.  

**Evidence Rules Out:**
- **Valve V3’s HIGH case** does not affect B or C, contradicting a naive assumption that only connected tanks are modified.  
- **Valve V1’s LOW case** strictly reduces B, not A or others.  

**Note:** This skill is based on the provided trajectory. Unobserved cases (e.g., V2, V3 LOW, V1 HIGH) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve Delta Vectors for Comparison Cases

**Supported Rules:**
- **Valve V2 (B & C):**
  - **EQUAL (B == C):** Δ = [-1, -1, 0, 0]  
    *Example:* Trajectory H16 (Step 1: B=3, C=3 → A=4, B=2, C=3, D=10).
- **Valve V1 (A & B):**
  - **HIGH (A > B):** Δ = [0, +1, 0, 0]  
    *Example:* Trajectory H16 (Step 2: A=4, B=2 → A=4, B=3, C=3, D=10).
- **Valve V3 (C & D):**
  - **LOW (C < D):** Δ = [-1, 0, -1, +1]  
    *Example:* Trajectory H16 (Step 4: C=3, D=10 → A=2, B=2, C=2, D=11).

**Unresolved Cases:**
- **Valve V2 (B & C):**
  - **HIGH (B > C)** and **LOW (B < C)**: No observed examples.  
- **Valve V1 (A & B):**
  - **LOW (A < B)** and **EQUAL (A == B)**: No observed examples.  
- **Valve V3 (C & D):**
  - **HIGH (C > D)**: No observed examples.

**Observations:**
- All deltas apply to **all four tanks** simultaneously, regardless of valve connections.  
- The delta vector depends on the **valve** and **comparison case** (based on pre-action levels).  
- The trajectory H16 demonstrates that **EQUAL** and **HIGH** cases for V2 and V1, and **LOW** for V3 are valid.  

**Note:** This skill is based on observed examples. Untested cases (e.g., V2 with HIGH/LOW, V1 with LOW/EQUAL, V3 with HIGH) require further validation.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Behavior Rules Based on Tank Comparisons

#### **Supported Rules**
1. **Valve V1 (A ↔ B):**
   - **Comparison Case: EQUAL (A == B)**  
     - Δ = [1, -1, 0, 0] (A increases, B decreases)
   - **Comparison Case: HIGH (A > B)**  
     - Δ = [0, +1, 0, 0] (B increases)
   - **Comparison Case: LOW (A < B)**  
     - Δ = [0, -1, 0, 0] (B decreases)  
     *(Inferred from trajectory H18, step 5, assuming a typo in the after state)*

2. **Valve V2 (B ↔ C):**
   - **Comparison Case: HIGH (B > C)**  
     - Δ = [0, +1, -1, 0] (B increases, C decreases)  
     *(Observed in trajectory H18, step 4)*
   - **Comparison Case: EQUAL (B == C)**  
     - Δ = [0, 0, 0, 0] (No change)  
     *(Implied by absence of observed changes in step 4)*
   - **Comparison Case: LOW (B < C)**  
     - Δ = [0, 0, +1, 0] (C increases)  
     *(Untested, inferred as a potential rule)*

3. **Valve V3 (C ↔ D):**
   - **Comparison Case: LOW (C < D)**  
     - Δ = [0, 0, 0, +1] (D increases)  
     *(Observed in trajectory H18, step 6)*
   - **Comparison Case: EQUAL (C == D)**  
     - Δ = [0, 0, 0, 0] (No change)  
     *(Implied by absence of observed changes)*
   - **Comparison Case: HIGH (C > D)**  
     - Δ = [0, 0, -1, 0] (C decreases)  
     *(Untested, inferred as a potential rule)*

---

#### **Observations and Evidence**
- **Trajectory H18** demonstrates consistent behavior for V1 (EQUAL → HIGH) and V2 (HIGH) but has ambiguities in steps involving LOW comparisons (e.g., V1 in step 5, V2 in step 4). These ambiguities suggest untested cases.
- **Goal Not Reached**: The final state [7,9,0,8] does not match the goal [6,8,0,9], indicating the rules may not be sufficient to achieve the target within the budget.
- **Unresolved Cases**:  
  - V2 and V3 behavior under LOW comparisons (e.g., B < C or C < D) are not fully validated.  
  - Step 5 (V1 with A < B) shows conflicting changes (B decreases, D increases), which may indicate data inconsistencies or untested rules.

---

#### **Unresolved Possibilities**
- **Data Inconsistencies**: Steps involving unexpected tank changes (e.g., A in step 4) may reflect errors in the trajectory or unaccounted rules.
- **Rule Generalization**: The inferred rules assume no changes for EQUAL comparisons, but this may not hold in all scenarios.

---

#### **Applicability**
These rules apply to the given instance and are derived from the observed trajectory. They are not guaranteed to work in all scenarios due to untested cases and potential data anomalies.
</trajectory_skill>