---
name: state-prediction-tk10-h12
description: |
  Skill: Valve Effect Determination Based on Tank Comparisons
---

```markdown
# Skill: Valve Effect Determination Based on Tank Comparisons

## Supported Rules
1. **V1 (A and B)**:
   - **HIGH (B > A)**: B decreases by 1, A remains unchanged.
   - **EQUAL (B = A)**: B increases by 1, A remains unchanged.
   - **LOW (B < A)**: A increases by 1, B remains unchanged.

2. **V2 (B and C)**:
   - **HIGH (B > C)**: B decreases by 1, C increases by 1.
   - **EQUAL (B = C)**: B decreases by 1, C remains unchanged.
   - **LOW (B < C)**: C increases by 1, B remains unchanged.

3. **V3 (C and D)**:
   - **HIGH (C > D)**: C decreases by 1, D increases by 1.
   - **EQUAL (C = D)**: C remains unchanged, D decreases by 1.
   - **LOW (C < D)**: D increases by 1, C remains unchanged.

## Applicability
- **V1** is applied when the comparison between A and B determines the change.
- **V2** is applied when the comparison between B and C determines the change.
- **V3** is applied when the comparison between C and D determines the change.

## Unresolved Case
- **Trajectory H12, Step 2**: Valve V2 opened when B=5 and C=6 (B < C, LOW). According to rules, C should increase by 1 (from 6 to 7), but the after state shows C=6 (no change). This contradicts the derived rule, suggesting an inconsistency in the data or an untested possibility.

## Untested Possibility
- The rule for V2 when B < C may not be as defined, or the after state in Step 2 may contain an error. Further data is needed to validate the rule for LOW comparisons in V2.

## Notes
- The rules are derived from clear steps (H12, Steps 1, 3, 4, 5) and assume consistent behavior for other cases.
- The contradiction in Step 2 highlights the need for additional evidence to resolve discrepancies.
```
