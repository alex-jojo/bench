<trajectory_skill id="H04">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A & B):**
  - *LOW (A < B):* `[0, -1, 0, +1]` (e.g., step 2: A=4, B=6 → A < B → B decreases, D increases).
  - *HIGH (A > B):* `[+1, 0, -1, +1]` (e.g., steps 4–6: A=6, B=4 → A > B → A increases, C decreases, D increases).

- **V2 (B & C):**
  - *HIGH (B > C):* `[+1, -1, 0, -1]` (e.g., steps 3, 7–8: B=5, C=3 → B > C → A increases, B decreases, D decreases).

- **V3 (C & D):**
  - *EQUAL (C = D):* `[+1, +1, 0, -1]` (e.g., step 1: C=3, D=3 → C = D → A/B increase, D decreases).

**Unresolved Cases:**
- V1 when A == B (no observed steps).
- V2 when B < C (no observed steps).
- V3 when C ≠ D (no observed steps).

**Evidence:**
- Trajectory **H04** confirms the above rules via consistent delta vectors across steps.
- Unobserved scenarios (e.g., V1 in EQUAL case) remain untested but not ruled out. 

**Application:** Use these rules for future valve actions, but avoid assuming effects for unobserved comparison cases.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
In trajectory **H05**, the following valve behaviors are supported:  
- **V2 (B > C, HIGH):** Apply delta `[1, -1, 0, -1]`. Observed in steps 2 and 4 (before: [8,10,6,9] → after: [9,9,6,8]; before: [9,10,6,8] → after: [10,9,6,7]).  
- **V1 (A = B, EQUAL):** Apply delta `[0, +1, 0, 0]`. Observed in step 3 (before: [9,9,6,8] → after: [9,10,6,8]).  
- **V3 (C < D, LOW):** Apply delta `[0, 0, 0, -1]`. Observed in step 1 (before: [8,10,6,10] → after: [8,10,6,9]).  

Unresolved cases include other comparison cases for these valves (e.g., V1 for HIGH/LOW, V2 for EQUAL/LOW, V3 for HIGH/EQUAL). No evidence rules these out yet.  

This skill is derived from the observed transitions in **H05** and applies to the same instance.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H08:**
1. **V2 (B-C) EQUAL**: When B = C, opening V2 applies `[0, -1, 0, +1]` (e.g., step 1 and 3).
2. **V2 (B-C) LOW**: When B < C, opening V2 applies `[0, 0, 0, +1]` (e.g., step 7).
3. **V1 (A-B) HIGH**: When A > B, opening V1 applies `[1, 0, -1, +1]` (e.g., steps 2 and 5).
4. **V3 (C-D) LOW**: When C < D, opening V3 applies `[0, 0, 0, -1]` (e.g., step 4).

**Applicability:**
- These rules are confirmed by the observed changes in trajectory H08. For example, V2's EQUAL and LOW cases align with the recorded deltas, and V1's HIGH case matches the trajectory's steps.

**Unresolved Cases:**
- **V1 (A-B) EQUAL/LOW**: No data in the trajectory tests these cases.
- **V2 (B-C) HIGH**: No instance where B > C was observed during V2 activation.
- **V3 (C-D) EQUAL/HIGH**: Only the LOW case was tested; others remain unverified.

**Conclusion:**  
Apply the confirmed deltas for observed comparison cases (EQUAL/LOW for V2, HIGH for V1, LOW for V3). Avoid assuming rules for untested scenarios (e.g., V2 HIGH, V1 EQUAL/LOW, V3 EQUAL/HIGH). Trajectory H08 supports these specific changes but does not generalize to all possible states.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):** Increases A by 1, decreases C by 1.  
     *Evidence:* Steps 6–8 (trajectory H09).  

2. **V2 (B-C):**  
   - **HIGH (B > C):** Increases A by 1, decreases B by 1, decreases D by 1.  
     *Evidence:* Step 2 (trajectory H09).  
   - **EQUAL (B = C):** Decreases B by 1, increases D by 1.  
     *Evidence:* Step 4 (trajectory H09).  
   - **LOW (B < C):** Increases D by 1.  
     *Evidence:* Step 5 (trajectory H09).  

3. **V3 (C-D):**  
   - **LOW (C < D):** Decreases D by 1.  
     *Evidence:* Steps 1 and 3 (trajectory H09).  

**Unresolved Cases:**  
- **V1 (A-B):** Effects for EQUAL (A = B) or LOW (A < B) are untested.  
- **V3 (C-D):** Effects for HIGH (C > D) or EQUAL (C = D) are untested.  

**Application:** Use the observed rules for the tested comparison cases. Avoid assuming effects for untested scenarios (e.g., V3 in HIGH).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill: Valve Actions and Their Effects Based on Comparison Cases**

From trajectory **H14**, the following rules are supported:

- **V1 (A-B):**  
  - *When A is LOW (A < B):*  
    - **Delta:** `[0, -1, 0, +1]` (A unchanged, B -1, C unchanged, D +1).  
    - *Observed in step 1*: `[8,10,6,3]` → `[8,9,6,4]`.

- **V2 (B-C):**  
  - *When B is HIGH (B > C):*  
    - **Delta:** `[+1, -1, 0, -1]` (A +1, B -1, C unchanged, D -1).  
    - *Observed in step 4*: `[8,10,4,3]` → `[9,10,4,3]`.

- **V3 (C-D):**  
  - *When C is HIGH (C > D):*  
    - **Delta:** `[0, +1, -1, 0]` (A unchanged, B +1, C -1, D unchanged).  
    - *Observed in steps 2, 3, 6, 7*: e.g., `[8,9,6,4]` → `[8,10,5,4]`.  
  - *When C is EQUAL (C = D):*  
    - **Delta:** `[+1, +1, 0, -1]` (A +1, B +1, C unchanged, D -1).  
    - *Observed in step 5*: `[9,11,3,3]` → `[10,12,3,2]`.

**Untested Cases:**  
- V1’s effects when A is EQUAL or HIGH relative to B.  
- V2’s effects when B is EQUAL or LOW relative to C.  
- V3’s effects when C is LOW relative to D.  

These rules are derived from **H14**'s observed transitions. Other scenarios remain untested and may differ.
</trajectory_skill>