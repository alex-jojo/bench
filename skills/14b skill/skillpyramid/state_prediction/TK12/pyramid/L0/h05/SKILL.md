---
name: state-prediction-tk12-h05
description: |
  Skill: Valve Action Effects from Trajectory H05
---

### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Increases C by +1 (e.g., step 1: [5,3,4,4] → [5,3,5,4]).
   - **HIGH (C > D):** Increases B by +1, decreases C by -1 (e.g., step 2: [5,3,5,4] → [5,4,4,4]).

2. **V1 (A-B Valve):**
   - **HIGH (A > B):** Decreases A by -1, increases C by +1, decreases D by -1 (e.g., step 3: [5,4,4,4] → [4,4,5,3]).
   - **EQUAL (A = B):** Decreases A by -1 (e.g., step 4: [4,4,5,3] → [3,4,5,3]).

**Unresolved Cases:**
- **V1 (LOW, A < B):** No observed examples in trajectory H05.
- **V2 (B-C Valve):** No steps involving V2 in this trajectory.
- **V3 (LOW, C < D):** No observed examples in trajectory H05.

**Observations:**
- Trajectory H05 confirms specific delta patterns for V1 (HIGH/EQUAL) and V3 (EQUAL/HIGH).
- Alternative explanations for untested cases (e.g., V1 LOW, V2) remain possible due to insufficient data.

**Applicability:**
- Rules derived from H05 apply to the observed comparison cases but cannot generalize to untested scenarios.
