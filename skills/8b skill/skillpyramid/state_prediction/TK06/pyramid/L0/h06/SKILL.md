---
name: state-prediction-tk06-h06
description: |
  Valve Operation Skill for Trajectory H06
---

```markdown
# Valve Operation Skill for Trajectory H06

## Supported Rules
- **Valve V1 (A-B)**:
  - **EQUAL (A == B)**: B decreases by 1, C decreases by 1.
  - **HIGH (A > B)**: A increases by 1, B decreases by 1, C decreases by 1.
  - **LOW (A < B)**: Unresolved (no observed cases).

- **Valve V2 (B-C)**:
  - **HIGH (B > C)**: C increases by 1, D decreases by 1.
  - **EQUAL (B == C)**: A increases by 1.
  - **LOW (B < C)**: Unresolved (no observed cases).

## Applicability
- Rules derived from trajectory H06's observed steps. 
- All changes occur simultaneously and are constrained to ±1, with levels clamped to ≥0.

## Unresolved Cases
- **LOW comparisons for V1 and V2** remain untested. 
- No evidence rules out other potential changes for these cases. 

## Observations
- Trajectory H06 successfully reached the goal via 5 steps, validating the observed rules. 
- The skill assumes valve effects are deterministic and consistent across all comparisons.
```
