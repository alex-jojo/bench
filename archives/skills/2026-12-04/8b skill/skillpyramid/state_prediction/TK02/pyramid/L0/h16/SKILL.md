---
name: state-prediction-tk02-h16
description: |
  Skill: Valve Impact Rules Based on Comparison
---

```markdown
## Skill: Valve Impact Rules Based on Comparison

### Supported Rules
1. **V1 (A & B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **EQUAL:** No change.

2. **V2 (B & C):**
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.
   - **LOW (B < C):** B increases by 1, C remains unchanged.
   - **EQUAL:** No change.

3. **V3 (C & D):**
   - **LOW (C < D):** C decreases by 1, D remains unchanged.
   - **HIGH (C > D):** C increases by 1, D remains unchanged.
   - **EQUAL:** No change.

### Observations from Trajectory H16
- **Step 1 (V3, C=7 < D=11):** C decreased by 1 (matches LOW rule).
- **Step 2 (V1, A=1 < B=8):** A increased by 1 (matches LOW rule).
- **Step 3 (V3, C=5 < D=11):** No change (contradicts expected C decrease by 1, suggesting untested case or data inconsistency).
- **Step 4 (V2, B=8 > C=5):** B decreased by 1 (matches HIGH rule).

### Unresolved Cases
- **V3's LOW Case (Step 3):** Observed no change despite expected C decrease. Possible reasons: 
  - Valve effect depends on additional factors (e.g., tank levels below 0).
  - Data inconsistency or unaccounted side effects.
  - Rule may require further testing with other scenarios.

### Applicability
- Rules apply to the given trajectory but may require refinement for edge cases (e.g., tank levels at 0).
- Untested scenarios (e.g., V3's LOW case with C=0) remain unresolved.
```
