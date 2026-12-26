---
name: state-prediction-tk10-h08
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules from Trajectory H08:**
1. **V2 (B-C) EQUAL**: When B = C, opening V2 applies `[0, -1, 0, +1]` (e.g., step 1 and 3).
2. **V2 (B-C) LOW**: When B < C, opening V2 applies `[0, 0, 0, +1]` (e.g., step 7).
3. **V1 (A-B) HIGH**: When A > B, opening V1 applies `[1, 0, -1, +1]` (e.g., steps 2 and 5).
4. **V3 (C-D) LOW**: When C < D, opening V3 applies `[0, 0, 0, -1]` (e.g., step 4).

**Applicability:**
- These rules are confirmed by the observed changes in trajectory H08. For example, V2's EQUAL and LOW cases align with the recorded deltas, and V1's HIGH case matches the trajectory's steps.

**Unresolved Cases:**
- **V1 (A-B) EQUAL/LOW**: No data in the trajectory tests these cases.
- **V2 (B-C) HIGH**: No instance where B > C was observed during V2 activation.
- **V3 (C-D) EQUAL/HIGH**: Only the LOW case was tested; others remain unverified.

**Conclusion:**  
Apply the confirmed deltas for observed comparison cases (EQUAL/LOW for V2, HIGH for V1, LOW for V3). Avoid assuming rules for untested scenarios (e.g., V2 HIGH, V1 EQUAL/LOW, V3 EQUAL/HIGH). Trajectory H08 supports these specific changes but does not generalize to all possible states.
