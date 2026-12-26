---
name: state-prediction-tk07-h20
description: |
  Skill: Valve Action Rules from Observed Trajectory
---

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
