---
name: state-prediction-tk01-h17
description: |
  Skill: Valve Effect Inference from Trajectory H17
---

```markdown
# Skill: Valve Effect Inference from Trajectory H17

**Observed Rules:**
- **V1 (A-B comparison):** When A is HIGH (A > B), opening V1 increases A and C by 1, leaving B and D unchanged.  
  *Evidence:* Steps 2–4 (before [6,2,7,3] → after [7,2,8,3], etc.).

- **V2 (B-C comparison):** When B is LOW (B < C), opening V2 decreases B by 1, increases C by 1, and decreases D by 1.  
  *Evidence:* Steps 1 and 5 (before [6,3,6,4] → after [6,2,7,3], and before [9,2,10,3] → after [9,1,11,2]).

**Unresolved Cases:**
- Effects of V1 when A is EQUAL or LOW relative to B.
- Effects of V2 when B is HIGH or EQUAL to C.
- Effects of V3 (C-D comparison) are untested in this trajectory.

**Note:** The observed rules are specific to the comparison states and valves in this trajectory. Other scenarios (e.g., V3 actions, different comparison outcomes) remain untested and require further data.
```
