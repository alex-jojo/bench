---
name: HT-ht11-h10
description: |
  Provisional Skill for Instance H10
---

### Provisional Skill for Instance H10

**Observation:**  
When the trip includes a 3-night stay (`c = true`) and the lead guest is visiting the city for the first time (`e = true`), the required hotel is **Hechuan Hotel**. This is confirmed by the correct submission in trajectory **H10**, where these conditions were met and the label matched.

**Untested Possibilities:**  
- The interplay of other conditions (e.g., `a`, `b`, `d`, `f`) with this pairing is untested in this case.  
- Alternative combinations (e.g., `c AND d`, `e AND f`) could map to different hotels in other scenarios.

**Unresolved Alternatives:**  
- The exact mapping of conditions to hotels for cases where `c` or `e` are false remains unspecified.  
- The role of `d` (arrival time relative to 22:00) and `f` (group size) in other scenarios is not clarified here.

**Instance-Specific Guidance:**  
Prioritize **Hechuan Hotel** when both **three consecutive nights** and **first-time visit** are confirmed. For other cases, evaluate conditions in order and apply the default if all three are false.
