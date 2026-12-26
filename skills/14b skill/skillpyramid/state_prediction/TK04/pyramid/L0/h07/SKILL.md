---
name: state-prediction-tk04-h07
description: |
  Skill: Valve Action Delta Rules from Trajectory H07
---

### Skill: Valve Action Delta Rules from Trajectory H07

**Supported Rules:**
- **V2 (B-C) HIGH (B > C):** `[+1, -1, +1, 0]`  
  Observed in step H07-1 (before: [9,8,6,4] → after: [10,7,7,4]) and step H07-4 (before: [11,8,7,5] → after: [12,7,8,5]).
- **V2 (B-C) EQUAL (B = C):** `[0, +1, +1, 0]`  
  Observed in step H07-2 (before: [10,7,7,4] → after: [10,8,8,4]).
- **V1 (A-B) HIGH (A > B):** `[+1, 0, -1, +1]`  
  Observed in step H07-3 (before: [10,8,8,4] → after: [11,8,7,5]) and step H07-6 (before: [12,6,8,6] → after: [13,6,7,7]).
- **V3 (C-D) HIGH (C > D):** `[0, -1, 0, +1]`  
  Observed in step H07-5 (before: [12,7,8,5] → after: [12,6,8,6]).

**Applicability:**
- These rules apply when the specified valve is opened **exactly once** and the comparison between its assigned tanks matches the observed case (HIGH, EQUAL).
- Trajectory H07 confirms that these deltas, when applied simultaneously and clamped to ≥0, achieve the goal state.

**Unresolved Cases:**
- **V1 (A-B) LOW (A < B):** Not tested in this trajectory. No evidence supports or rules out a specific delta.
- **V3 (C-D) EQUAL (C = D) or LOW (C < D):** Not tested. No evidence for these cases.
- **V2 (B-C) LOW (B < C):** Not tested. No evidence for this case.

**Conclusion:**  
Use the observed delta vectors for V1, V2, and V3 in their respective HIGH/EQUAL comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 LOW, V3 EQUAL/LOW, V2 LOW). Trajectory H07 validates these specific rules but does not generalize to all possible comparison states.
