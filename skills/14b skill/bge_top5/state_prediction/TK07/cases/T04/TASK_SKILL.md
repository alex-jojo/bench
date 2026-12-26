<trajectory_skill id="H04">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H04:**
- **V1 (A-B):**  
  - *If A > B (HIGH):*  
    `delta = [0, -1, +1, 0]`  
    (B decreases by 1, C increases by 1; A and D unchanged).  
  - *If A < B (LOW):* Untested.  
  - *If A = B (EQUAL):* Untested.  

- **V2 (B-C):**  
  - *If B < C (LOW):*  
    `delta = [-1, +1, -1, 0]`  
    (A decreases by 1, B increases by 1, C decreases by 1; D unchanged).  
  - *If B > C (HIGH):*  
    `delta = [0, 0, -1, 0]`  
    (C decreases by 1; A, B, D unchanged).  
  - *If B = C (EQUAL):* Untested.  

- **V3 (C-D):**  
  - *If C > D (HIGH):*  
    `delta = [+1, -1, +1, 0]`  
    (A increases by 1, B decreases by 1, C increases by 1; D unchanged).  
  - *If C < D (LOW):* Untested.  
  - *If C = D (EQUAL):* Untested.  

**Unresolved Cases:**  
- All EQUAL comparison cases (A=B, B=C, C=D) are untested in this trajectory.  
- No evidence for V1 or V3 behavior when their respective comparisons are LOW or EQUAL.  

**Observations from H04:**  
- The trajectory confirms the delta rules for V1 (HIGH), V2 (LOW and HIGH), and V3 (HIGH).  
- These rules align with the observed transitions in steps 1, 2, 4, 5, 6, 7, and 8.  

**Application Note:**  
Use the supported rules for their respective comparison cases. Avoid assuming behavior for untested cases (e.g., EQUAL comparisons).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V2 (B-C) with EQUAL**: When B equals C, opening V2 decreases A by 1 and increases D by 1 (delta: [-1, 0, 0, +1]).  
  *Evidence: Trajectory H06, step 1 (before: [10,5,5,7] → after: [9,5,5,8]).*

- **V1 (A-B) with HIGH**: When A > B, opening V1 decreases B by 1 and increases C by 1 (delta: [0, -1, +1, 0]).  
  *Evidence: Trajectory H06, steps 2–3 (before: [9,5,5,8] → after: [9,4,6,8] and [9,3,7,8]).*

- **V3 (C-D) with LOW**: When C < D, opening V3 decreases B by 1 (delta: [0, -1, 0, 0]).  
  *Evidence: Trajectory H06, steps 4–5 (before: [9,3,7,8] → after: [9,2,7,8] and [9,1,7,8]).*

**Unresolved Cases:**
- Other comparison cases (e.g., V1 with EQUAL/LOW, V2 with HIGH/LOW, V3 with HIGH/EQUAL) are untested in this trajectory and cannot be ruled out.  
- No evidence exists for valve behavior outside the observed cases.  

**Applicability:**  
Apply the observed deltas only when the specific comparison case (HIGH, EQUAL, LOW) matches the pre-action state of the valve's connected tanks. All changes are applied simultaneously, and negative levels are clamped to zero.  

**Caveat:**  
A single trajectory cannot confirm universal rules. For example, V2's behavior during HIGH/LOW cases or V1's behavior during EQUAL/LOW cases remains unknown.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Action Effects from Trajectory H11

**Observed Rules:**
1. **V1 (A-B)**: When **A > B** (HIGH), the change vector is `[0, -1, +1, 0]`.  
   - *Evidence*: Step 1: `[10,6,3,3]` → `[10,5,4,3]`.

2. **V2 (B-C)**: When **B > C** (HIGH), the change vector is `[0, 0, -1, 0]`.  
   - *Evidence*: Step 2: `[10,5,4,3]` → `[10,5,3,3]`.

3. **V3 (C-D)**:  
   - When **C = D** (EQUAL), the change vector is `[0, +1, +1, 0]`.  
     - *Evidence*: Step 3: `[10,5,3,3]` → `[10,6,4,3]`.  
   - When **C > D** (HIGH), the change vector is `[+1, -1, +1, 0]`.  
     - *Evidence*: Step 4: `[10,6,4,3]` → `[11,5,5,3]`.

**Unresolved Cases:**  
- Other comparison cases (e.g., **V1 (A < B)**, **V2 (B < C)**, **V3 (C < D)**) are untested in this trajectory.  
- No evidence supports or rules out alternative change vectors for these cases.

**Outcome Note:**  
The trajectory did not reach the goal `[10,4,1,3]` (reward = 0), despite following the observed rules. This suggests the sequence of valve actions may not align with the goal, or additional steps are required.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Action Rules from Trajectory H17

**Supported Rules:**
- **V3 (C-D Valve):**
  - **EQUAL (C=D):** `[0, +1, +1, 0]` (e.g., step 1: B and C increase, A and D unchanged).
  - **HIGH (C>D):** `[1, -1, +1, 0]` (e.g., steps 2 and 4: A increases, B decreases, C increases, D unchanged).
- **V2 (B-C Valve):**
  - **HIGH (B>C):** `[0, 0, -1, 0]` (e.g., step 3: C decreases, others unchanged).
- **V1 (A-B Valve):**
  - **HIGH (A>B):** `[0, -1, +1, 0]` (e.g., step 5: B decreases, C increases, others unchanged).

**Applicability:**
- These rules apply when the specified valve's assigned tanks match the observed comparison (HIGH, EQUAL, or LOW) in the `before` state.
- Changes are applied simultaneously across all four tanks, with levels clamped to ≥0.

**Unresolved Cases:**
- **Untested Possibilities:** 
  - V3 with **LOW (C<D)** or **EQUAL** (if other scenarios exist).
  - V2 with **LOW (B<C)** or **EQUAL**.
  - V1 with **LOW (A<B)** or **EQUAL**.
- **No evidence** rules out these cases, but they remain unconfirmed due to lack of trajectory data.

**Observations from H17:**
- The trajectory consistently applied the above rules, but failed to reach the goal `[12,6,10,5]` within the budget. For example, step 5 (V1 action) increased C to 8, but B dropped to 7, diverging from the goal’s B=6. This suggests the rules are valid but insufficient for the goal under the given constraints.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
1. **V1 (A-B)**:  
   - **HIGH (A > B)**: Delta = `[0, -1, +1, 0]`  
     *Observed in steps 2 and 7 (e.g., [9,4,4,7] → [9,3,5,7]).*

2. **V2 (B-C)**:  
   - **EQUAL (B == C)**: Delta = `[-1, 0, 0, +1]`  
     *Observed in step 1 (e.g., [10,4,4,6] → [9,4,4,7]).*  
   - **LOW (B < C)**: Delta = `[-1, +1, -1, 0]`  
     *Observed in steps 3 and 6 (e.g., [9,3,5,7] → [8,4,4,7]).*

3. **V3 (C-D)**:  
   - **LOW (C < D)**: Delta = `[0, -1, 0, 0]`  
     *Observed in steps 4, 5, and 8 (e.g., [8,4,4,7] → [8,3,4,7]).*

**Unresolved Cases:**
- **V1**: No evidence for EQUAL (A == B) or LOW (A < B) scenarios.  
- **V2**: No evidence for HIGH (B > C) scenarios.  
- **V3**: No evidence for EQUAL (C == D) or HIGH (C > D) scenarios.  

**Trajectory ID**: `H20`  
**Observations**: Confirmed rules for V1 (HIGH), V2 (EQUAL/LOW), and V3 (LOW). Other cases remain untested.
</trajectory_skill>