---
name: multi-select-mr10-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
For a booking with `breakout_groups: true`, **device "e" must be on** to accommodate group splitting. The evidence from the trajectory shows that turning "e" off (as in the steps) led to a failed task (`task_success: false`), confirming that "e" should remain on.  

**Rules Established:**  
- **`breakout_groups: true`** → **"e" is on** (supported by the final on-list after the failed attempt, where "e" was turned off and the task failed).  
- **`large_meeting: true`** → **"d" is on** (confirmed by the successful toggle of "d" to on, which earned a reward).  

**Unresolved Alternatives:**  
- **"c"** may be conditionally required by other attributes (e.g., `presentation` or `training`), but the booking has `presentation: false` and `training: false`, so its initial on-state is untested.  
- **"a" and "b"** are consistently on in the final state, but their requirement is unverified by the policy rules.  

**Evidence for Exclusion:**  
- **"e" is not off** in the target state (trajectory steps turned it off, leading to task failure).  
- **"c" is not required** for the current booking attributes, as it was turned off without reward.  

**Untested Possibility:**  
A device like "f" (not in the initial on-list) might be required by `large_meeting` and `breakout_groups`, but this is unconfirmed by the trajectory.  

**Final Note:**  
The policy must prioritize `breakout_groups` and `large_meeting` attributes to determine device states, but the mapping of specific devices to attributes requires further validation.
