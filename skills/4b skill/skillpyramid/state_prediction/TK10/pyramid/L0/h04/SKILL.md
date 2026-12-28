---
name: state-prediction-tk10-h04
description: |
  Skill: Valve Delta Rules Inference
---

```markdown
# Skill: Valve Delta Rules Inference

## Supported Rules
1. **V3 (C, D)**:  
   - **EQUAL** (C = D): Delta `[1, 1, 0, -1]`  
     (Applies to trajectory step H04: [3,5,3,3] → [4,6,3,2]).

2. **V1 (A, B)**:  
   - **LOW** (A < B): Delta `[0, -1, 0, +1]`  
     (Applies to step H04: [4,6,3,2] → [4,5,3,3]).  
   - **HIGH** (A > B): Delta `[1, 0, -1, +1]`  
     (Applies to steps H04: [6,4,2,3] → [7,4,1,4] and [7,4,1,4] → [8,4,0,5]).  

3. **V2 (B, C)**:  
   - **HIGH** (B > C): Delta `[1, -1, 0, -1]`  
     (Applies to step H04: [4,5,3,3] → [5,4,3,2]).

## Unresolved Cases
- **V1 (HIGH)**:  
  In step H04: [8,4,0,5] → [9,4,0,5], the delta `[1, 0, 0, 0]` contradicts the inferred `[1, 0, -1, +1]` for HIGH. This suggests an inconsistency in the data or a special case not covered by the rules.  

## Applicability Notes
- Valves are applied based on their assigned tanks (A/B for V1, B/C for V2, C/D for V3).  
- Comparison cases are determined by the before-state values of the assigned tanks.  
- Delta vectors are applied simultaneously to all four tanks, even if only two are directly connected to the valve.  

## Evidence
- Trajectory H04: Initial [3,5,3,3] → Goal [10,2,0,3] (8 steps, 1 reward).  
- All rules align with steps except for the final V1 (HIGH) delta in step H04.  
```
