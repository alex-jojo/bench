

# Valve Delta Rules for Tank Level Changes (TK06)

## Application Procedure
1. **Identify the Valve**: Determine which valve (V1, V2, V3) is specified in the action.
2. **Compare Tanks**: Evaluate the initial levels of the tanks connected to the valve:
   - **V1 (A ↔ B)**: Compare A and B.
   - **V2 (B ↔ C)**: Compare B and C.
   - **V3 (C ↔ D)**: Compare C and D.
   - Use **HIGH** if left > right, **EQUAL** if equal, **LOW** if left < right.
3. **Apply Delta Vector**: Use the delta vector for the identified valve and comparison case. All four tanks are updated simultaneously with the same delta vector.
4. **Clamp Levels**: If any resulting level is negative, set it to zero.

---

## Supported Rules

### **Valve V1 (A ↔ B)**
- **HIGH (A > B)**:  
  **Delta**: `[+1, 0, -1, +1]`  
  *Example: A=11, B=5 → A↑1, C↓1, D↑1 (H01 Step 5).*
- **EQUAL (A = B)**:  
  **Delta**: `[0, -1, +1, 0]`  
  *Example: A=4, B=4 → B↓1, C↑1 (H02 Step 6).*
- **LOW (A < B)**:  
  **Delta**: `[-1, 0, 0, 0]`  
  *Example: A=3, B=4 → A↓1 (H02 Step 1).*

### **Valve V2 (B ↔ C)**
- **HIGH (B > C)**:  
  **Delta**: `[0, 0, +1, -1]`  
  *Example: B=7, C=6 → C↑1, D↓1 (H04 Step 3).*
- **EQUAL (B = C)**:  
  **Delta**: `[+1, 0, 0, 0]`  
  *Example: B=3, C=3 → A↑1 (H01 Step 1).*
- **LOW (B < C)**:  
  **Delta**: `[+1, 0, -1, -1]`  
  *Example: B=2, C=3 → A↑1, C↓1, D↓1 (H05 Step 1).*

### **Valve V3 (C ↔ D)**
- **HIGH (C > D)**:  
  **Delta**: `[0, +1, -1, +1]`  
  *Example: C=7, D=6 → B↑1, C↓1, D↑1 (H04 Step 7).*
- **EQUAL (C = D)**:  
  **Delta**: `[1, 0, 0, 0]`  
  *Example: C=2, D=2 → A↑1 (H03 Step 1).*
- **LOW (C < D)**:  
  **Delta**: `[0, +1, 0, -1]`  
  *Example: C=2, D=3 → B↑1, D↓1 (H02 Step 3).*

---

## Unresolved Cases
- **V1 (EQUAL, LOW)**:  
  - **EQUAL**: Conflicting deltas in H01 ([1,0,0,0]) vs. H02 ([0,-1,+1,0]).  
  - **LOW**: Unobserved in H01, H02, H03.
- **V2 (EQUAL, LOW)**:  
  - **EQUAL**: H01 ([1,0,0,0]) vs. H02 ([0,0,0,0]).  
  - **LOW**: Unobserved in H01, H02, H03.
- **V3 (EQUAL, HIGH)**:  
  - **EQUAL**: H03 ([1,0,0,0]) vs. H02 (no change).  
  - **HIGH**: Unobserved in H01, H02, H03.

---

## Observations
- **Consistency**: Rules for **V2 HIGH**, **V3 HIGH/LOW**, and **V1 HIGH** are validated across multiple sources (H01, H02, H04, H05).
- **Clamping**: Negative levels are clamped to zero (e.g., D=1 → D=1 after delta -1).
- **Indirect Effects**: Valves affect all four tanks simultaneously, even if not directly connected (e.g., V3 affects B in H04).
- **Conflicts**:  
  - **V2 EQUAL**: H01 ([1,0,0,0]) vs. H02 ([0,0,0,0]).  
  - **V1 EQUAL**: H01 ([1,0,0,0]) vs. H02 ([0,-1,+1,0]).

---

## Notes
- **Unresolved Cases**: Rules for **EQUAL** and **LOW** comparisons for all valves remain untested.  
- **Edge Cases**: Ensure clamping to zero after applying deltas.  
- **Limitations**: Rules apply only to observed cases. Untested scenarios may yield different outcomes.  

This skill synthesizes all provided rules and unresolved cases, prioritizing consistent patterns while acknowledging conflicts and gaps in evidence.