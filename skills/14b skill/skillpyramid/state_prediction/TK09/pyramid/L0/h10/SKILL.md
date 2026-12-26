---
name: state-prediction-tk09-h10
description: |
  Skill: Valve Action Effects from Trajectory H10
---

### Skill: Valve Action Effects from Trajectory H10

**Observed Rules:**
1. **V1 (A-B valve)**: When **A > B** (HIGH), opening V1 causes **[A: 0, B: -1, C: +1, D: +1]**.  
   - *Evidence*: Steps 2–4 of H10, where V1 reduced B by 1 and increased C/D by 1 each time.  

2. **V3 (C-D valve)**: When **C < D** (LOW), opening V3 causes **[A: -1, B: 0, C: 0, D: +1]**.  
   - *Evidence*: Step 1 of H10, where V3 reduced A by 1 and increased D by 1.  

**Applicability**:  
- These rules apply to the specific comparison cases observed in H10.  
- Unresolved cases (e.g., V1 in EQUAL/LOW, V3 in HIGH/EQUAL) are untested here.  

**Unresolved Possibilities**:  
- No evidence rules out alternative delta vectors for untested valve/comparison cases.  
- The observed V3 effect (A-1, D+1) may not generalize to other scenarios.  

**Citations**:  
- Trajectory H10 steps 1–4 confirm the above patterns.
