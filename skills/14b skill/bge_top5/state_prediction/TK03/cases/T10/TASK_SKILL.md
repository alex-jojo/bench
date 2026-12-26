<trajectory_skill id="H02">


### Skill: Valve Action and Level Change Rules from Trajectory H02

**Observed Rules:**
- **V1 (A-B)**:
  - **EQUAL (A = B)**: Increases A by 1, decreases B by 1.  
    *Evidence: Step 4 of H02: [5,3,4,4] after V1 opens when A=4, B=4.*
  - **HIGH (A > B)**: Increases A by 1, leaves B unchanged.  
    *Evidence: Step 6 of H02: [5,2,5,4] after V1 opens when A=4, B=2.*

- **V2 (B-C)**:
  - **LOW (B < C)**: Decreases B by 1, increases C by 1.  
    *Evidence: Step 5 of H02: [4,2,5,4] after V2 opens when B=3, C=4.*

- **V3 (C-D)**:
  - **HIGH (C > D)**: Decreases C by 1, leaves D unchanged.  
    *Evidence: Steps 1–3 of H02: C decreases from 8 → 7 → 6 → 5 while D remains 4.*

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **LOW (A < B)**. Could involve other changes (e.g., B increases, A unchanged).
- **V2 (B-C)**: No evidence for **HIGH (B > C)** or **EQUAL (B = C)**. Possible alternate rules exist.
- **V3 (C-D)**: No evidence for **EQUAL (C = D)** or **LOW (C < D)**. Behavior in these cases is unknown.

**Applicability:**  
These rules apply only to the observed comparison cases in H02. Future tasks should verify assumptions about untested scenarios (e.g., V1 in LOW, V2 in HIGH, V3 in EQUAL/LOW).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B):** When A > B (HIGH), opening V1 increases A by 1.  
   - *Evidence:* Trajectory H07 steps 1 and 5 ([9,8,8,2] → [10,8,8,2] and [9,8,6,3] → [10,8,6,3]).

2. **V2 (B-C):**  
   - **EQUAL (B = C):** Decreases A by 1, B and C by 1 each.  
     - *Evidence:* H07 step 2 ([10,8,8,2] → [9,8,7,2]).  
   - **HIGH (B > C):** Increases D by 1.  
     - *Evidence:* H07 steps 3 ([9,8,7,2] → [9,8,7,3]) and 6 ([10,8,6,3] → [10,8,6,4]).

3. **V3 (C-D):** When C > D (HIGH), decreases C by 1.  
   - *Evidence:* H07 step 4 ([9,8,7,3] → [9,8,6,3]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or LOW (A < B) cases.  
- V2 in LOW (B < C) case.  
- V3 in EQUAL (C = D) or LOW (C < D) cases.  

**Observations:**  
- The rules above are derived from H07’s steps where the valve action and tank comparisons directly matched the observed level changes.  
- Other scenarios (e.g., V2 in LOW) remain untested and cannot be ruled out based on this trajectory.  

**Application:**  
Use these rules to predict tank changes when the specified valve opens, ensuring all updates are applied simultaneously and clamped at zero if negative.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Valve Action Rules from Observed Trajectory H09

**Supported Rules:**
- **V1 (A-B)**:
  - **HIGH (A > B)**: Increases A by 1, others unchanged.  
    *Observed in steps 5,6 (e.g., [8,6,4,6] → [9,6,4,6]).*
  - **EQUAL (A = B)**: Increases A by 1, decreases B and C by 1.  
    *Observed in steps 2,4 (e.g., [7,7,5,6] → [8,6,4,6]).*

- **V3 (C-D)**:
  - **EQUAL (C = D)**: Decreases A and C by 1.  
    *Observed in step 1 (e.g., [8,7,6,6] → [7,7,5,6]).*
  - **LOW (C < D)**: Decreases A and D by 1, increases B and C by 1.  
    *Observed in steps 3,7,8 (e.g., [8,6,4,6] → [7,7,5,6]).*

**Unresolved Cases:**
- **V1 (A-B)**: **LOW (A < B)** is untested in this trajectory.  
- **V3 (C-D)**: **HIGH (C > D)** is untested in this trajectory.  
- **V2 (B-C)**: No observations for any comparison case.  

**Applicability:**  
The rules above apply to the observed cases in trajectory H09. Unresolved cases (e.g., V1 LOW, V3 HIGH, V2) remain unconfirmed and require further testing.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V3 (C-D) EQUAL**:  
   - When C and D are equal, opening V3 decreases A and C by 1, leaves B and D unchanged.  
   - *Evidence*: Trajectory H13 steps 1 and 3 (`[7,3,7,7]` → `[6,3,6,7]` and `[5,4,7,7]` → `[4,4,6,7]`).

2. **V3 (C-D) LOW**:  
   - When C < D, opening V3 decreases A by 1, increases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 2 (`[6,3,6,7]` → `[5,4,7,7]`).

3. **V1 (A-B) EQUAL**:  
   - When A and B are equal, opening V1 increases A by 1, decreases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 4 (`[4,4,6,7]` → `[5,3,5,7]`).

4. **V1 (A-B) HIGH**:  
   - When A > B, opening V1 increases A by 1, leaves B, C, D unchanged.  
   - *Evidence*: Trajectory H13 step 6 (`[4,2,6,7]` → `[5,2,6,7]`).

5. **V2 (B-C) LOW**:  
   - When B < C, opening V2 decreases A and B by 1, increases C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 5 (`[5,3,5,7]` → `[4,2,6,7]`).

**Unresolved Cases:**  
- V1 (A-B) LOW (A < B) and V3 (C-D) HIGH (C > D) are untested in this trajectory.  
- No evidence rules out alternative change vectors for these cases.  

**Applicability:**  
These rules apply to the observed comparison cases in H13. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When **V1** is opened and **A > B** (HIGH), **A increases by 1**. When **V2** is opened and **B < C** (LOW), **B decreases by 1** and **C increases by 1**. When **V3** is opened and **C > D** (HIGH), **C decreases by 1**.  

**Evidence:**  
- Trajectory **H15** confirms these rules:  
  - **V1** (A > B) → [9,8,9,7] → [10,8,9,7] (A+1).  
  - **V2** (B < C) → [13,8,9,7] → [12,7,10,7] (B-1, C+1).  
  - **V3** (C > D) → [9,8,10,7] → [9,8,9,7] (C-1).  

**Unresolved Cases:**  
- Rules for **V1** when A == B or A < B, **V2** when B == C or B > C, and **V3** when C == D or C < D are not tested here.  

**Note:** This skill applies to the observed conditions in H15 but does not generalize to untested scenarios.
</trajectory_skill>