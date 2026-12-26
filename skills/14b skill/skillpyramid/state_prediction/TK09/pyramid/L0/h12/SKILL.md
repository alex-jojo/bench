---
name: state-prediction-tk09-h12
description: |
  Skill: Valve Action Rules from Trajectory H12
---

### Skill: Valve Action Rules from Trajectory H12

**Supported Rules:**  
1. **V1 (A-B)**: When A < B (LOW), apply delta `[0, -1, -1, 0]` (decrease B and C by 1).  
   - Confirmed in steps 1 and 5 of H12.  

2. **V2 (B-C)**: When B > C (HIGH), apply delta `[0, +1, -1, 0]` (increase B by 1, decrease C by 1).  
   - Confirmed in step 3 of H12.  

**Unresolved Cases:**  
- **V3 (C-D)**:  
  - When C > D (HIGH), apply delta `[0, 0, +1, 0]` (increase C by 1). Confirmed in step 2 of H12.  
  - When C = D (EQUAL), no consistent rule is established. Step 4 of H12 shows an unexplained delta `[-1, -1, +1, 0]`, which affects A, B, and C. This case remains untested and requires further validation.  

**Observations:**  
- Trajectory H12 confirms rules for V1 (LOW) and V2 (HIGH) but does not provide sufficient evidence for V3 (EQUAL). The observed delta in step 4 for V3 (EQUAL) conflicts with the valve’s expected connection to C and D, suggesting either an untested rule or an anomaly in the trajectory.  

**Conclusion:**  
Apply the confirmed rules for V1 (LOW) and V2 (HIGH), but avoid assuming a rule for V3 (EQUAL) until additional evidence is available.
