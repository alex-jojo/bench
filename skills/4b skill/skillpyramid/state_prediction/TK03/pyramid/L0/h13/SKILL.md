---
name: state-prediction-tk03-h13
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
# Skill: Valve Effects Based on Tank Comparisons

## Supported Rules
- **V1 (A, B)**:  
  - **EQUAL**: A+1, B-1  
  - **HIGH (A > B)**: A+1, B same  
  - **LOW (A < B)**: B-1, A same  

- **V2 (B, C)**:  
  - **LOW (B < C)**: B-1, C+1  
  - **HIGH (B > C)**: B+1, C-1  
  - **EQUAL**: B+1, C-1  

- **V3 (C, D)**:  
  - **EQUAL**: C-1, D same  
  - **LOW (C < D)**: C+1, D same  
  - **HIGH (C > D)**: C-1, D+1  

## Applicability
- **Trajectory H13** confirms these rules for V1 (steps 4, 6), V2 (step 5), and V3 (steps 1–3).  
- **Unverified Cases**:  
  - **V2 HIGH (B > C)**: No data to confirm.  
  - **V3 HIGH (C > D)**: No data to confirm.  

## Unresolved Cases
- The **step 2 after state** ([5,4,7,7]) shows changes to A and B despite V3 affecting only C and D. This contradicts the problem's setup, suggesting a data inconsistency or misinterpretation.  
- **V2 HIGH (B > C)** and **V3 HIGH (C > D)** cases remain untested and cannot be ruled out.  

## Conclusion
The rules derived from H13 are consistent with the observed steps, but untested scenarios (e.g., B > C, C > D) require further evidence. The step 2 anomaly highlights a potential data issue but does not invalidate the derived rules for the tested cases.
```
