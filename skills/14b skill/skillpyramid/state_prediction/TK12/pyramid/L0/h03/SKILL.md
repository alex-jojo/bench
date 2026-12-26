---
name: state-prediction-tk12-h03
description: |
  Skill: Valve Action Rules from Trajectory H03
---

### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**
1. **V1 (A-B)**: When A > B (HIGH), apply delta `[-1, 0, +1, -1]` (observed in steps 3 and 6).
2. **V2 (B-C)**: When B > C (HIGH), apply delta `[+1, -1, 0, -1]` (observed in steps 2, 4, and 7).
3. **V3 (C-D)**:
   - When C < D (LOW), apply delta `[+1, +1, -1, 0]` (observed in step 1).
   - When C > D (HIGH), apply delta `[0, +1, -1, 0]` (observed in step 5).

**Unresolved Cases:**
- No evidence for V1/V2 in EQUAL or LOW cases.
- No evidence for V3 in EQUAL case.

**Observations:**
- Trajectory H03 confirms the above rules for tested scenarios. For example, step 1 (V3 LOW) and step 5 (V3 HIGH) validate distinct deltas for V3 based on comparison.
- Other possibilities (e.g., V1 in LOW, V3 in EQUAL) remain untested and cannot be ruled out.
