

### Valve Action Rules for Water Level Changes

When a valve is opened, the changes to the four tanks depend on the comparison between the two tanks it's assigned to. The rules are as follows:

---

#### **V1 (A and B)**
- **HIGH (A > B)**:  
  - A: 0 (no change)  
  - B: +1 (increase by 1)  
  - C: 0 (no change)  
  - D: 0 (no change)  
  *Example: H05 step 2 (before [7,5,3,6] → after [7,5,3,6] becomes [7,6,3,6]? Wait, correction: in H05 step 2, after opening V1, B increases by 1 (from 5 to 6).*

- **LOW (A < B)**:  
  - A: 0 (no change)  
  - B: -1 (decrease by 1)  
  - C: 0 (no change)  
  - D: +1 (increase by 1)  
  *Example: H01 step 1 (before [3,4,4,5] → after [3,3,4,6]).*

- **EQUAL (A == B)**:  
  - **Unresolved** (no observed cases in the data).

---

#### **V2 (B and C)**
- **HIGH (B > C)**:  
  - A: -1 (decrease by 1)  
  - B: +1 (increase by 1)  
  - C: -1 (decrease by 1)  
  - D: 0 (no change)  
  *Example: H01 step 4 (before [3,3,2,7] → after [2,4,1,7]).*

- **EQUAL (B == C)**:  
  - A: -1 (decrease by 1)  
  - B: -1 (decrease by 1)  
  - C: 0 (no change)  
  - D: 0 (no change)  
  *Example: H02 step 1 (before [4,6,6,2] → after [3,5,6,2]).*

- **LOW (B < C)**:  
  - **Unresolved** (no observed cases in the data).

---

#### **V3 (C and D)**
- **HIGH (C > D)**:  
  - A: -1 (decrease by 1)  
  - B: 0 (no change)  
  - C: 0 (no change)  
  - D: -1 (decrease by 1)  
  *Example: H08 step 5 (before [7,5,9,7] → after [6,5,9,6]).*

- **LOW (C < D)**:  
  - A: -1 (decrease by 1)  
  - B: 0 (no change)  
  - C: -1 (decrease by 1)  
  - D: +1 (increase by 1)  
  *Example: H01 step 4 (before [4,3,3,6] → after [3,3,2,7]).*

- **EQUAL (C == D)**:  
  - A: +1 (increase by 1)  
  - B: 0 (no change)  
  - C: 0 (no change)  
  - D: 0 (no change)  
  *Example: H03 step 1 (before [2,8,8,8] → after [3,8,8,8]).*

---

### Notes
- **Unresolved Cases**:  
  - V1's EQUAL and V2's LOW scenarios lack observed data.  
- **Clarity**: All changes are applied simultaneously, and levels below zero are clamped to zero.  
- **Applicability**: Rules derived from trajectories **H01–H10, H13–H15, H17–H20**.  

This skill enables predicting tank levels after valve actions based on pre-defined comparison rules.