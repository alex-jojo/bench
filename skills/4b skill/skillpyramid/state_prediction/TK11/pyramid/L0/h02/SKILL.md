---
name: state-prediction-tk11-h02
description: |
  Supported Rules:
---

The skill is derived from the trajectory's steps, inferring rules for valves V2 and V3 based on observed comparisons and delta changes. Key rules and unresolved cases are as follows:

### Supported Rules:
- **V3 (C & D):**
  - **EQUAL** (C = D): Delta `[0, 0, +1, -1]` (e.g., step 1: [4,6,4,4] → [4,5,5,3]).
  - **HIGH** (C > D): Delta `[0, 0, -1, 0]` (e.g., step 2: [4,5,5,3] → [4,4,4,3]).
  - **LOW** (C < D): Delta `[0, 0, 0, 0]` (step 6: [5,1,3,5] → [5,2,3,5] conflicts here, as B increases, which is unexplained by V3's rules).

- **V2 (B & C):**
  - **EQUAL** (B = C): Delta `[0, -1, 0, 0]` (e.g., step 4: [4,3,3,3] → [5,2,3,4]).
  - **LOW** (B < C): Delta `[0, -1, 0, 0]` (e.g., step 5: [5,2,3,4] → [5,1,3,5]).

### Unresolved Cases:
- **V3 LOW (C < D):** Step 6 shows B increasing by 1, which contradicts V3's assigned tanks (C & D). This suggests either an error in the trajectory or an unobserved rule (e.g., V3 might also affect B in LOW cases, but this is untested).
- **V2 HIGH (B > C):** No observed case in the trajectory to determine this rule.

### Evidence:
- **Trajectory ID H02** confirms rules for V2 (EQUAL/LOW) and V3 (EQUAL/HIGH). The inconsistency in step 6 highlights an untested possibility for V3's LOW case. 

### Conclusion:
Rules for V2 and V3 are supported by the trajectory, but V3's LOW case remains ambiguous due to step 6's unexplained B change. No rules for V1 or V2's HIGH case are established.
