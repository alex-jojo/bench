---
name: state-prediction-tk07-h03
description: |
  Observed Valve Behavior Rules (Trajectory H03)
---

```markdown
### Observed Valve Behavior Rules (Trajectory H03)

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - If A < B (LOW), B decreases by 1.  
   - *Observed in step 7*: A=2, B=9 → B becomes 8.  

2. **V2 (B-C comparison):**  
   - If B > C (HIGH), C decreases by 1.  
   - *Observed in steps 2–4*: B=10, C=9 → C decreases to 8, then 7, then 6.  

3. **V3 (C-D comparison):**  
   - If C == D (EQUAL), B increases by 1 and C increases by 1.  
     - *Observed in step 1*: C=8, D=8 → B=9→10, C=8→9.  
   - If C < D (LOW), B decreases by 1.  
     - *Observed in step 5*: C=6, D=8 → B=10→9.  

**Unresolved Cases:**  
- V2 behavior when B == C (EQUAL) or B < C (LOW).  
- V3 behavior when C > D (HIGH).  

**Evidence:**  
- All observed changes align with the rules above.  
- No conflicting data in this trajectory.  
```
