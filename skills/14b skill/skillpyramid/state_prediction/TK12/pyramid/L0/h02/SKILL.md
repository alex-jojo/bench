---
name: state-prediction-tk12-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

### Skill: Valve Action Rules from Trajectory H02

**Observed Rules:**
1. **V1 (A-B):**  
   - **EQUAL** (A = B): Apply `[-1, 0, 0, 0]` (decrease A by 1).  
   - **HIGH** (A > B): Apply `[-1, 0, +1, -1]` (decrease A by 1, increase C by 1, decrease D by 1).  

2. **V2 (B-C):**  
   - **HIGH** (B > C): Apply `[+1, -1, 0, -1]` (increase A by 1, decrease B by 1, decrease D by 1).  

3. **V3 (C-D):**  
   - **LOW** (C < D): Apply `[+1, +1, -1, 0]` (increase A and B by 1, decrease C by 1).  
   - **EQUAL** (C = D): Apply `[0, 0, +1, 0]` (increase C by 1).  

**Unresolved Cases:**  
- **V2** (B-C): No evidence for **EQUAL** or **LOW** cases.  
- **V3** (C-D): No evidence for **HIGH** case.  

**Trajectory Support:**  
- Rules for V1 (EQUAL/HIGH), V2 (HIGH), and V3 (LOW/EQUAL) are confirmed by trajectory H02.  
- Other cases remain untested and require further validation.
