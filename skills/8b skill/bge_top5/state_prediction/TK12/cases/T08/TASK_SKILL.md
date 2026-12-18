<trajectory_skill id="H01">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case LOW (A < B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 5 (A=5, B=7 → A decreases by 1).

2. **Valve V2 (B and C):**
   - **Comparison Case EQUAL or LOW (B ≤ C):**  
     Delta = [0, 0, +1, 0]  
     *Examples:* Steps 2 (B=6, C=6 → C increases by 1), Step 3 (B=6, C=7 → C increases by 1).

3. **Valve V3 (C and D):**
   - **Comparison Case EQUAL (C = D):**  
     Delta = [0, 0, +1, 0]  
     *Example:* Step 1 (C=5, D=5 → C increases by 1).  
   - **Comparison Case HIGH (C > D):**  
     Delta = [0, +1, -1, 0]  
     *Example:* Step 4 (C=8, D=4 → B increases by 1, C decreases by 1; note: this conflicts with V3's expected connection to C/D, suggesting potential data inconsistency).

**Unresolved Cases:**
- **Valve V3 in HIGH Case:** The observed delta in Step 4 affects B (not directly connected to V3), which contradicts the valve's assigned tanks (C/D). This may indicate a data error or an untested rule (e.g., indirect effects).  
- **Valve V3 in LOW Case (C < D):** No observed examples, so rules are untested.

**Observations:**
- The trajectory successfully reaches the goal with budget 5, validating the rules for V1, V2, and V3 in EQUAL/LOW cases.  
- Step 4's delta for V3 in HIGH case introduces ambiguity, requiring further validation.  

**Caveats:**
- The skill assumes the provided data is correct. If Step 4's delta for V3 in HIGH case is erroneous, the rule for V3 in HIGH should instead be [0, 0, -1, 0] (C decreases by 1).  
- The skill does not generalize to untested cases (e.g., V3 in LOW).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Valve Behavior Inference from Trajectory H05

#### **Supported Rules**
1. **Valve V1 (A & B):**
   - **Comparison Case HIGH (A > B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 3: A=5→4, B=4→4 (after opening V1).
   - **Comparison Case EQUAL (A = B):**  
     Delta = [-1, 0, 0, 0]  
     *Example:* Step 4: A=4→3, B=4→4 (after opening V1).

2. **Valve V3 (C & D):**
   - **Comparison Case EQUAL (C = D):**  
     Delta = [0, 0, +1, 0]  
     *Example:* Step 1: C=4→5, D=4→4 (after opening V3).
   - **Comparison Case HIGH (C > D):**  
     Delta = [0, 0, -1, 0]  
     *Example:* Step 2: C=5→4, D=4→4 (after opening V3).

#### **Unresolved Cases**
- **Valve V1 (A & B):**  
  - **Comparison Case LOW (A < B):**  
    *No observed data.*  
    *Possible delta: [0, 0, 0, 0] (no change), but unconfirmed.*

- **Valve V3 (C & D):**  
  - **Comparison Case LOW (C < D):**  
    *No observed data.*  
    *Possible delta: [0, 0, 0, +1] (increase D), but unconfirmed.*

- **Step 3 Inconsistency:**  
  - **Valve V1 opened with before [5,4,4,4], after [4,4,5,3].**  
    *Conflict:* V1 is assigned to A & B, but C & D changed.  
    *Assumption:* Typo in after state; actual delta for V1 is [-1, 0, 0, 0].  
    *Evidence:* Step 4 aligns with V1's delta.

#### **Key Observations**
- **Valve Actions are Tank-Specific:** Only the assigned tanks are modified.  
- **Simultaneous Updates:** Changes apply to all four tanks simultaneously.  
- **Budget Efficiency:** Steps 1–4 used 4 actions to reach the goal, suggesting optimal valve selection.

#### **Limitations**
- **Incomplete Data:** Missing cases for LOW comparisons for V1 and V3.  
- **Trajectory Anomaly:** Step 3's after state suggests unassigned tank changes, likely a typo.  

This skill applies to the given trajectory and rules out inconsistent scenarios, while acknowledging unresolved cases for future exploration.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** Δ = [-1, 0, +1, -1]  
    *Example:* Initial [10,6,9,8] → [9,6,10,7] (A↓1, B→, C↑1, D↓1).
  - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
    *Example:* [8,8,11,4] → [7,8,11,4] (A↓1, B→, C→, D→).
- **V2 (B-C):**
  - **LOW (B < C):** Δ = [0, 0, +1, -1]  
    *Example:* [9,6,10,7] → [9,6,11,6] (B→, C↑1, D↓1).
- **V3 (C-D):**
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Example:* [9,6,11,6] → [9,7,10,6] (B↑1, C↓1, D→).

**Unresolved Cases:**
- **V1 LOW (A < B):** No observed examples; rules could vary.
- **V2 HIGH (B > C) / EQUAL (B = C):** No observed examples; rules could vary.
- **V3 EQUAL (C = D) / LOW (C < D):** No observed examples; rules could vary.

**Observations:**
- The trajectory confirms that valve actions apply **fixed four-tank deltas** based on comparison cases, not just connected tanks. For example, opening V1 (A-B) with HIGH affects C and D.
- All changes are applied **simultaneously**, and levels are clamped to ≥0.
- The **EQUAL case** for V1 is explicitly tested and shows a distinct delta ([-1, 0, 0, 0]).

**Note:** This skill applies only to the observed cases in H08. Untested scenarios (e.g., V1 LOW) could have different deltas, as no evidence is provided.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Delta Rules for Comparison Cases  
**Applicability:** Based on the provided trajectory (H11), the following rules are derived for valves **V1** and **V3**. Other valves (V2) and untested comparison cases are unresolved.  

#### **Valve V1**  
- **Comparison Case: HIGH** (A > B):  
  Delta vector: **[-1, 0, +1, -1]**  
  *Example:* Opened at step 2 (A=6, B=5 → HIGH). Result: A↓1, B→, C↑1, D↓1.  
- **Comparison Case: EQUAL** (A = B):  
  Delta vector: **[-1, 0, 0, 0]**  
  *Example:* Opened at step 3 (A=5, B=5 → EQUAL). Result: A↓1, B→, C→, D→.  
- **Comparison Case: LOW** (A < B):  
  Delta vector: **[-1, 0, +1, 0]**  
  *Example:* Opened at step 4 (A=4, B=5 → LOW). Result: A↓1, B→, C↑1, D→.  

#### **Valve V3**  
- **Comparison Case: HIGH** (C > D):  
  Delta vector: **[0, +1, -1, 0]**  
  *Example:* Opened at step 1 (C=5, D=4 → HIGH). Result: B↑1, C↓1, D→.  
  *Note:* This rule affects **tank B** despite V3 being assigned to C and D.  

#### **Unresolved Cases**  
- **Valve V2**: No steps involving V2 in the trajectory.  
- **Valve V3**: Untested comparison cases (EQUAL, LOW).  
- **Valve V1**: Untested scenarios for C and D changes.  

**Observations:**  
- The delta vector applies to **all four tanks** regardless of the valve's assigned tanks.  
- The trajectory's reward of 0 indicates the budget was exhausted, but individual steps (e.g., step 1) show valid delta applications.  
- **No evidence** rules out the possibility of non-zero deltas for tanks not directly connected to the valve.  

**Caveats:**  
- Rules for V2 and other comparison cases remain untested.  
- The delta vector for V3 in HIGH case may have unintended effects on tank B.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules and Observations

**Supported Rules:**
1. **V2 in LOW (B < C):**  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Applicability:** Observed in steps 3 and 7. When B < C, opening V2 increases C by 1 and decreases D by 1.  
   - **Example:** Step 3: `[1,6,7,4]` → `[1,6,8,3]` (C+1, D-1).  

2. **V1 in LOW (A < B):**  
   - **Delta:** `[-1, 0, +1, 0]`  
   - **Applicability:** Observed in step 2. When A < B, opening V1 decreases A by 1 and increases C by 1.  
   - **Example:** Step 2: `[2,6,6,4]` → `[1,6,7,4]` (A-1, C+1).  

**Unresolved Cases:**
- **V3 in HIGH (C > D):**  
  - **Inconsistent Deltas:**  
    - Step 1: `[0, +1, -1, 0]` (B+1, C-1).  
    - Step 4: `[0, 0, 0, 0]` (no change).  
  - **Possibility:** The delta may depend on additional factors not captured by the comparison case alone (e.g., prior steps or tank values).  

**Key Observations:**  
- **V2's rule is consistent** in LOW cases, while **V1 and V3 show variability**.  
- **Untested Possibility:** V3's delta might depend on the tank values of A or B, but this is not specified in the problem.  
- **Terminal Outcome:** The trajectory ends with reward 0, indicating the goal `[0,7,10,3]` was not achieved, but this does not directly inform the delta rules.  

**Conclusion:**  
The rules for V2 in LOW cases are reliably supported. For V1 and V3, the deltas vary, suggesting further data is needed to confirm consistent patterns. Always verify the comparison case and apply the observed deltas where possible, but remain cautious of unresolved inconsistencies.
</trajectory_skill>