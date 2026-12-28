---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Delta Rules Inferred from Trajectory H13
---

```markdown
# Skill: Valve Delta Rules Inferred from Trajectory H13

## Supported Rules
1. **V1 (A, B)**:
   - **HIGH**: [-1, 0, -1, +1] (when A > B)
   - **EQUAL**: [+1, 0, 0, -1] (when A = B)

2. **V2 (B, C)**:
   - **EQUAL**: [0, 0, +1, 0] (when B = C)
   - **HIGH**: [-1, 0, 0, 0] (when B > C, observed in step 5)
   - **HIGH**: [-1, -1, 0, 0] (when B > C, observed in step 6)

3. **V3 (C, D)**:
   - **LOW**: [-1, 0, -1, 0] (when C < D)

## Applicability
- **V1** rules apply when the comparison is between A and B.
- **V2** rules apply when the comparison is between B and C.
- **V3** rules apply when the comparison is between C and D.

## Unresolved Cases
- **V2 HIGH**: Two different delta vectors ([-1, 0, 0, 0] and [-1, -1, 0, 0]) are observed, contradicting the problem's assertion of fixed rules. This inconsistency suggests a possible error in the trajectory or an untested edge case.

## Evidence
- **Step 1**: V2 (EQUAL) → [0, 0, +1, 0]
- **Step 2**: V3 (LOW) → [-1, 0, -1, 0]
- **Step 3**: V1 (HIGH) → [-1, 0, -1, +1]
- **Step 4**: V1 (EQUAL) → [+1, 0, 0, -1]
- **Step 5**: V2 (HIGH) → [-1, 0, 0, 0]
- **Step 6**: V2 (HIGH) → [-1, -1, 0, 0]

## Untested Possibility
- **V2 HIGH** may have a fixed delta vector, but the trajectory shows conflicting results. This suggests the need for further testing to resolve the inconsistency.
```
