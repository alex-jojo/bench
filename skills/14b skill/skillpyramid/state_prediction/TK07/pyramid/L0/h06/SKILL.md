---
name: state-prediction-tk07-h06
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V2 (B-C) with EQUAL**: When B equals C, opening V2 decreases A by 1 and increases D by 1 (delta: [-1, 0, 0, +1]).  
  *Evidence: Trajectory H06, step 1 (before: [10,5,5,7] → after: [9,5,5,8]).*

- **V1 (A-B) with HIGH**: When A > B, opening V1 decreases B by 1 and increases C by 1 (delta: [0, -1, +1, 0]).  
  *Evidence: Trajectory H06, steps 2–3 (before: [9,5,5,8] → after: [9,4,6,8] and [9,3,7,8]).*

- **V3 (C-D) with LOW**: When C < D, opening V3 decreases B by 1 (delta: [0, -1, 0, 0]).  
  *Evidence: Trajectory H06, steps 4–5 (before: [9,3,7,8] → after: [9,2,7,8] and [9,1,7,8]).*

**Unresolved Cases:**
- Other comparison cases (e.g., V1 with EQUAL/LOW, V2 with HIGH/LOW, V3 with HIGH/EQUAL) are untested in this trajectory and cannot be ruled out.  
- No evidence exists for valve behavior outside the observed cases.  

**Applicability:**  
Apply the observed deltas only when the specific comparison case (HIGH, EQUAL, LOW) matches the pre-action state of the valve's connected tanks. All changes are applied simultaneously, and negative levels are clamped to zero.  

**Caveat:**  
A single trajectory cannot confirm universal rules. For example, V2's behavior during HIGH/LOW cases or V1's behavior during EQUAL/LOW cases remains unknown.
