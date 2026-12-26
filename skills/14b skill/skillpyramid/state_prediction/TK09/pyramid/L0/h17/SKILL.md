---
name: state-prediction-tk09-h17
description: |
  Provisional Skill: Valve Action Effects from H17 Trajectory
---

```markdown
# Provisional Skill: Valve Action Effects from H17 Trajectory

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - *When A < B (LOW):*  
     Apply `[0, -1, -1, 0]` (B decreases, C decreases).  
     *Evidence:* Step 1 (before: [4,8,4,2] → after: [4,7,3,2]), Step 3 (before: [4,8,2,3] → after: [4,7,1,3]), Step 5 (before: [3,7,1,4] → after: [3,6,0,4]).

2. **V2 (B-C Valve):**  
   - *When B > C (HIGH):*  
     Apply `[0, +1, -1, +1]` (B increases, C decreases, D increases).  
     *Evidence:* Step 2 (before: [4,7,3,2] → after: [4,8,2,3]).

3. **V3 (C-D Valve):**  
   - *When C < D (LOW):*  
     Apply `[-1, 0, 0, +1]` (A decreases, D increases).  
     *Evidence:* Step 4 (before: [4,7,1,3] → after: [3,7,1,4]).

**Unresolved Cases:**  
- V1: Effects for EQUAL (A=B) or HIGH (A>B) are untested.  
- V2: Effects for EQUAL (B=C) or LOW (B<C) are untested.  
- V3: Effects for EQUAL (C=D) or HIGH (C>D) are untested.  

**Note:** These rules are derived from observed transitions in trajectory H17. Other scenarios remain plausible but unconfirmed.
```
