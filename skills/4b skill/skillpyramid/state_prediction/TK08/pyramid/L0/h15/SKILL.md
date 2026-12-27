---
name: state-prediction-tk08-h15
description: |
  Skill: Valve Rules and Delta Vectors
---

```markdown
### Skill: Valve Rules and Delta Vectors

**Supported Rules:**
- **V3 (C, D)**:  
  - **LOW** (C < D): Delta `[ -1, 0, -1, +1 ]`  
- **V2 (B, C)**:  
  - **HIGH** (B > C): Delta `[ -1, +1, -1, 0 ]`  
- **V1 (A, B)**:  
  - **HIGH** (A > B): Delta `[ 0, +1, 0, 0 ]`  
  - **LOW** (A < B): Delta `[ 0, -1, 0, +1 ]`  

**Applicability:**
- All rules are validated by trajectory steps (e.g., V3 LOW in steps 1–3, V2 HIGH in step 6, V1 HIGH/LOW in steps 4 and 7).  
- No conflicting deltas observed for the same valve/comparison case.  

**Unresolved Cases:**
- **V1 (A, B)**:  
  - **EQUAL** (A = B): No evidence. Delta could be `[ 0, 0, 0, 0 ]` (zero change) or other values.  
- **V2 (B, C)**:  
  - **EQUAL** (B = C): No evidence. Delta could be `[ 0, 0, 0, 0 ]` or other values.  
- **V3 (C, D)**:  
  - **EQUAL** (C = D): No evidence. Delta could be `[ 0, 0, 0, 0 ]` or other values.  

**Evidence-Based Rules:**
- The delta vectors for V3 LOW, V2 HIGH, and V1 HIGH/LOW are fixed and consistent with the trajectory.  
- No other rules are supported by the provided data.  

**Untested Possibilities:**
- Rules for **EQUAL** comparisons (e.g., V1 EQUAL, V2 EQUAL, V3 EQUAL) remain unverified.  
- The delta for V1 HIGH/LOW could vary if the comparison is based on different tank pairs (e.g., B > A instead of A > B).  

**Conclusion:**
The trajectory confirms the delta vectors for specific valves and comparison cases. However, **EQUAL** comparisons and other untested scenarios require further evidence.  
```
