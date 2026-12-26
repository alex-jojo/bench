---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
# Skill: Valve Effects Based on Tank Comparisons

## Established Rules
- **V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B remains unchanged.
  - **EQUAL (A == B):** A increases by 1, B remains unchanged.
  - **LOW (A < B):** B increases by 1, A remains unchanged.

- **V2 (B and C):**
  - **EQUAL (B == C):** C increases by 1, B remains unchanged.
  - **LOW (B < C):** C decreases by 1, B remains unchanged.
  - **HIGH (B > C):** B decreases by 1, C remains unchanged.

- **V3 (C and D):**
  - **LOW (C < D):** C decreases by 1, D remains unchanged.
  - **HIGH (C > D):** D increases by 1, C remains unchanged.
  - **EQUAL (C == D):** D increases by 1, C remains unchanged.

## Unresolved Cases
- **V2 (B > C):** Step 5 shows B remains unchanged after opening V2 (before [7,6,5,9] → after [6,6,5,9]). This contradicts the rule of decreasing B by 1, suggesting an untested possibility where B remains unchanged for HIGH comparisons.

## Evidence
- **Trajectory H13:** Steps 1–6 demonstrate the effects of V1, V2, and V3 under various comparisons. The inconsistency in step 5 (V2 with HIGH) indicates a potential exception not yet confirmed.

## Notes
- The rules are derived from observed changes in tank levels during valve operations. Unresolved cases require further data to validate.
- The final state [5,6,4,9] (goal) is not achieved, indicating the episode failed despite correct individual valve operations.
```
