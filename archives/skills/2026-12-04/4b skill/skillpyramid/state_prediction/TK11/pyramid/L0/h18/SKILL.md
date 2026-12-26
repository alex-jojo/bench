---
name: state-prediction-tk11-h18
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
# Skill: Valve Effects Based on Tank Comparisons

## Supported Rules
1. **V1 (A and B):**
   - **HIGH (A > B):** Both A and B decrease by 1.
   - **EQUAL (A = B):** Both A and B decrease by 1.
   - **LOW (A < B):** A increases by 1, B decreases by 1.

2. **V2 (B and C):**
   - **HIGH (B > C):** B and C remain unchanged; D decreases by 1.
   - **EQUAL (B = C):** Both B and C decrease by 1.
   - **LOW (B < C):** B increases by 1, C decreases by 1.

3. **V3 (C and D):**
   - **HIGH (C > D):** C decreases by 1; D remains unchanged.
   - **EQUAL (C = D):** Both C and D decrease by 1.
   - **LOW (C < D):** C increases by 1, D decreases by 1.

## Applicability
- **V2** consistently decreases **D** by 1 when **B > C** (HIGH), as seen in steps 1 and 3.
- **V3** decreases **C** by 1 when **C > D** (HIGH), as seen in step 2.
- **V1** effects align with the comparison logic in the trajectory, though no explicit **LOW** case is shown.

## Unresolved Cases
- **V3** in step 4 (C=3, D=0, HIGH) results in no change, which could imply a cap at 0 or an exception not covered by the rules. This suggests **V3** might not always decrease **C** by 1 when **C > D**.

## Cited Trajectory
- **Trajectory ID:** H18
- **Observations:** V2 and V3 effects align with the derived rules, while V1's behavior is inferred from the comparison logic.
```
