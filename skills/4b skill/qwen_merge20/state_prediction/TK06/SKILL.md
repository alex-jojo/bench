

# Valve Delta Rules for TK06 Instance

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) based on the task.
2. **Compare the assigned tanks** before opening the valve using:
   - `HIGH` if left tank > right tank
   - `EQUAL` if tanks match
   - `LOW` if left tank < right tank
3. **Determine the delta vector** for the valve and comparison case using the derived rules.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`

---

## Supported Rules

### **Valve V1 (A & B)**
- **LOW (A < B)**:  
  - **Delta**: `[1, 0, 0, 0]` (A increases by 1, others unchanged)  
  - **Evidence**: H03, H05, H07, H13 (step 1: A=2→3; step 3: A=3→2)  
  - **Conflict**: H01 (step 1: A=2→1), H02 (step 6: A=7→6)  
  - **Note**: Inconsistent deltas suggest potential data errors or untested conditions.

- **EQUAL (A = B)**:  
  - **Delta**: `[0, -1, -1, 0]` (B and C decrease by 1)  
  - **Evidence**: H02 (step 6), H07 (step 2), H19 (step 7)  
  - **Note**: Confirmed by multiple steps, but not universally consistent.

- **HIGH (A > B)**:  
  - **Delta**: `[+1, 0, -1, +1]` (A +1, C -1, D +1)  
  - **Evidence**: H06, H13, H19 (step 1: A=8→9, C=4→3, D=2→3)  
  - **Conflict**: H01 (step 3: A=3→2)  
  - **Note**: Inconsistent behavior across steps.

---

### **Valve V2 (B & C)**
- **HIGH (B > C)**:  
  - **Delta**: `[0, 0, +1, -1]` (C +1, D -1)  
  - **Evidence**: H04, H05, H07, H13 (step 5: C=7→8, D=6→5)  
  - **Note**: Consistent across multiple steps.

- **EQUAL (B = C)**:  
  - **Delta**: `[1, 0, 0, 0]` (A +1)  
  - **Evidence**: H02 (step 2), H07 (step 2), H13 (step 3)  
  - **Conflict**: H05 (step 4: A=10→10)  
  - **Note**: Discrepancy in H05 suggests possible rule exceptions.

- **LOW (B < C)**:  
  - **Delta**: `[1, 0, -1, -1]` (A +1, C -1, D -1)  
  - **Evidence**: H05 (step 1: B=5→6, C=8→7, D=7→6)  
  - **Note**: Only confirmed in H05; other steps lack data.

---

### **Valve V3 (C & D)**
- **LOW (C < D)**:  
  - **Delta**: `[0, +1, 0, -1]` (B +1, D -1)  
  - **Evidence**: H05 (step 3: B=6→7, D=7→6), H07 (step 4), H09, H13, H19  
  - **Note**: Consistent across multiple steps.

- **EQUAL (C = D)**:  
  - **Delta**: `[0, 0, 0, 0]` (No change)  
  - **Evidence**: H02 (steps 2, 5), H05 (step 4), H19 (step 7)  
  - **Note**: Confirmed by multiple steps.

- **HIGH (C > D)**:  
  - **Delta**: `[0, +1, -1, +1]` (B +1, C -1, D +1)  
  - **Evidence**: H05 (step 2: B=10→11, C=7→6, D=6→7), H09 (step 1)  
  - **Conflict**: H19 (step 4: D=6→5, C=8→7)  
  - **Note**: Discrepancy in H19 suggests possible rule exceptions.

---

## Unresolved Cases

| Valve | Comparison Case | Conflicting Evidence | Notes |
|-------|------------------|-----------------------|-------|
| V1    | LOW              | [-1,0,0,0] vs [1,0,0,0] | Inconsistent deltas in H01, H02, H03 |
| V1    | HIGH             | [1,0,-1,1] vs [1,0,0,0] | Discrepancy in H01, H13 |
| V2    | EQUAL            | [1,0,0,0] vs [0,0,0,0] | Conflicting in H02, H05 |
| V3    | HIGH             | [0,+1,-1,+1] vs [0,0,-1,+1] | Discrepancy in H05, H19 |
| V2    | LOW              | [1,0,-1,-1] vs [0,0,0,0] | Only confirmed in H05 |
| V3    | LOW              | [0,+1,0,-1] vs [0,0,0,0] | Conflicting in H05, H19 |

---

## Key Observations
- **Delta vectors apply to all four tanks** even if the valve affects only two tanks (e.g., V2's HIGH delta affects A and D).
- **Conflicts in rules** suggest either data inconsistencies or untested scenarios.
- **Unverified cases** require further trajectories for validation.

This skill synthesizes the most supported rules while noting unresolved ambiguities. Use the derived rules for consistent outcomes, and prioritize evidence from multiple sources to resolve conflicts.