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

<trajectory_skill id="H10">


```markdown
### Skill: Valve Action Patterns from Trajectory H10

**Observed Rules:**
1. **V3 (C-D) EQUAL → [A+1, B+1, C0, D-1]**  
   - Confirmed in step 1: C=4, D=4 (EQUAL) → [3→4, 8→9, 4→4, 4→3].

2. **V3 (C-D) HIGH → [A0, B+1, C-1, D0]**  
   - Confirmed in step 3: C=4, D=2 (HIGH) → [5→5, 4→5, 4→3, 2→2].

3. **V2 (B-C) HIGH → [A+1, B-1, C0, D-1]**  
   - Confirmed in step 2: B=9, C=4 (HIGH) → [4→5, 9→8, 4→4, 3→2].

4. **V1 (A-B) LOW → [A0, B-1, C0, D+1]**  
   - Confirmed in step 4: A=5, B=9 (LOW) → [5→5, 9→8, 3→3, 2→3].

**Unresolved Cases:**  
- No evidence for V1 (EQUAL or HIGH), V2 (EQUAL or LOW), or V3 (LOW) scenarios.  
- Cannot confirm if these rules apply universally; further testing required.

**Applicability:**  
- These rules apply to the observed conditions in trajectory H10.  
- Other possibilities remain untested and cannot be ruled out.
```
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