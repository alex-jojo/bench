---
name: state-prediction-tk07-h15
description: |
  Skill: Valve Delta Rules Inferred from Trajectory
---

```markdown
# Skill: Valve Delta Rules Inferred from Trajectory

## Supported Rules
1. **V1 (A/B)**:  
   - **LOW (A < B)**: Delta `[0, -1, 0, 0]` (B decreases by 1).  
   - **EQUAL (A = B)**: Not observed in this trajectory.  
   - **HIGH (A > B)**: Not observed in this trajectory.  

2. **V2 (B/C)**:  
   - **LOW (B < C)**: Delta `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
   - **EQUAL (B = C)**: Delta `[0, -1, 0, 0]` (B decreases by 1).  
   - **HIGH (B > C)**: Not observed in this trajectory.  

3. **V3 (C/D)**:  
   - **HIGH (C > D)**: Delta `[0, 0, +1, 0]` (C increases by 1).  
   - **LOW (C < D)**: Not observed in this trajectory.  
   - **EQUAL (C = D)**: Not observed in this trajectory.  

## Unresolved Cases
- **V1 in HIGH or EQUAL**: No evidence from the trajectory.  
- **V2 in HIGH**: No evidence.  
- **V3 in LOW or EQUAL**: No evidence.  
- **Fourth Step (V3 in HIGH)**: The after-state shows A increases by 1, conflicting with the delta `[0, 0, +1, 0]`. This suggests a possible error in the step or an untested rule where V3 affects A in HIGH cases.  

## Evidence-Based Applicability
- **V1 in LOW**: Confirmed in steps 1–2 and 7.  
- **V2 in LOW**: Confirmed in steps 3 and 5.  
- **V2 in EQUAL**: Confirmed in step 6.  
- **V3 in HIGH**: Confirmed in steps 8 and (possibly) 4 (with an inconsistency).  

## Untested Possibilities
- **V1 in HIGH or EQUAL**: No observations.  
- **V2 in HIGH**: No observations.  
- **V3 in LOW or EQUAL**: No observations.  
- **V3 in HIGH affecting A**: The fourth step's after-state suggests this, but it contradicts the assigned valve logic.  

## Notes
The fourth step's after-state for V3 in HIGH case is inconsistent with the assigned valve logic, indicating a potential error in the trajectory or an unaccounted rule. The derived rules are based on the majority of observed steps, but untested cases remain unresolved.  
```
