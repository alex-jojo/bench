---
name: state-prediction-tk07-h16
description: |
  Skill: Valve Action Effects from Trajectory H16
---

### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
1. **V1 (A-B):**  
   - When **A < B** (LOW), opening V1 decreases **B by 1** (delta: `[0, -1, 0, 0]`).  
   - *Untested:* Effects when A > B (HIGH) or A = B (EQUAL).  

2. **V2 (B-C):**  
   - When **B > C** (HIGH), opening V2 decreases **C by 1** (delta: `[0, 0, -1, 0]`).  
   - When **B = C** (EQUAL), opening V2 decreases **A by 1** and increases **D by 1** (delta: `[-1, 0, 0, +1]`).  
   - *Untested:* Effects when B < C (LOW).  

**Evidence:**  
- Trajectory H16 confirms these rules for V1 (LOW) and V2 (HIGH, EQUAL).  
- No evidence rules out alternative explanations for untested cases (e.g., V1 in HIGH/EQUAL or V2 in LOW).  

**Unresolved Cases:**  
- V1's behavior in HIGH/EQUAL comparisons.  
- V2's behavior in LOW comparisons.  

**Applicability:**  
Use the observed rules for the tested scenarios. For untested cases, avoid assumptions and treat as unknown.
