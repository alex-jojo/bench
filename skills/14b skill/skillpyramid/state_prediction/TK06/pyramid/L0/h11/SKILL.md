---
name: state-prediction-tk06-h11
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H11:**
- **V1 (A-B):**  
  - If A > B (HIGH): A increases by +1, B remains.  
  - If A = B (EQUAL): B decreases by -1, A remains.  
- **V2 (B-C):**  
  - If B > C (HIGH): C increases by +1, B remains.  
- **V3 (C-D):**  
  - If C > D (HIGH): C decreases by -1, D increases by +1.  

**Applicability:**  
These rules apply to the observed comparisons in trajectory H11. For example:  
- V1's EQUAL case (A=8, B=8 → B-1) and HIGH case (A=8, B=7 → A+1).  
- V2's HIGH case (B=7, C=4 → C+1).  
- V3's HIGH case (C=5, D=1 → C-1, D+1).  

**Unresolved Cases:**  
- **V1:** Effects for A < B (LOW) or other scenarios are untested.  
- **V2:** Effects for B < C (LOW) or EQUAL are untested.  
- **V3:** Effects for C < D (LOW) or EQUAL are untested.  

**Conclusion:**  
The observed rules are consistent with the trajectory's transitions but do not generalize beyond the tested comparison states. Future actions must verify untested cases.  

**Trajectory ID:** H11  
**Evidence:** Steps 1–4 show the above changes.
