---
name: state-prediction-tk04-h16
description: |
  Skill: Valve Operation Rules from Trajectory H16
---

### Skill: Valve Operation Rules from Trajectory H16

**Supported Rules:**  
- **V1 (A-B)**: When **HIGH** (A > B), apply delta `[+1, 0, -1, +1]`.  
- **V2 (B-C)**: When **HIGH** (B > C), apply delta `[+1, -1, +1, 0]`.  
- **V3 (C-D)**: When **HIGH** (C > D), apply delta `[0, -1, 0, +1]`.  

**Applicability:**  
These rules are derived from the observed steps in trajectory **H16**, where each valve was opened in the **HIGH** comparison case. The changes in levels strictly followed the above delta vectors.  

**Unresolved Cases:**  
- **EQUAL** or **LOW** comparison cases for any valve are **untested** in this trajectory. No evidence rules them out, but they cannot be generalized from this data.  

**Observations:**  
- Trajectory H16 used the above rules correctly in all steps, but failed to reach the goal. The steps are consistent with the valve rules inferred.  

**Note:** A single trajectory cannot confirm or refute rules for untested comparison cases (e.g., EQUAL or LOW). Alternative explanations for those cases remain possible.
