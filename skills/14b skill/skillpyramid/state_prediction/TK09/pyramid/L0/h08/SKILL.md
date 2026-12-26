---
name: state-prediction-tk09-h08
description: |
  Skill: Valve Action Effects from Trajectory H08
---

### Skill: Valve Action Effects from Trajectory H08

**Supported Rules:**
- **V1 (A-B)**: When A > B (HIGH), opening V1 decreases B by 1, increases C and D by 1.  
  - Observed in steps: [7,5,5,2] → [7,4,6,3]; [7,4,7,3] → [7,3,8,4]; [7,3,8,5] → [7,2,9,6].  
- **V2 (B-C)**: When B < C (LOW), opening V2 increases D by 1.  
  - Observed in steps: [7,4,7,3] → [7,4,7,3] (no change in B/C); [7,3,8,5] → [7,3,8,5] (no change in B/C); [7,2,9,7] → [7,2,9,8].  
- **V3 (C-D)**: When C > D (HIGH), opening V3 increases C by 1, leaves D unchanged.  
  - Observed in step: [7,4,6,3] → [7,4,7,3].  

**Unresolved Cases:**  
- Effects of V1 when A = B (EQUAL) or A < B (LOW).  
- Effects of V2 when B = C (EQUAL) or B > C (HIGH).  
- Effects of V3 when C = D (EQUAL) or C < D (LOW).  

**Evidence:**  
- Trajectory H08 confirms the above rules for the tested comparison cases.  
- No evidence rules out alternative explanations for untested cases.  

**Applicability:**  
- Use the supported rules for the observed comparison cases.  
- Avoid assuming effects for untested scenarios without further data.
