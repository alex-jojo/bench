---
name: multi-select-mr12-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `breakout_groups` is true and `large_meeting` is true, devices **a**, **b**, and **c** must be turned on. Device **e** should remain on if initially active, but **f** and **y** should be turned off.  

**Observations:**  
- In trajectory **R03**, the booking had `breakout_groups: true` and `large_meeting: true`. The steps turned on **a**, **b**, and **c**, and turned off **f** and **y**, leaving **e** on. However, the final `task_success` was **false**, suggesting the setup still did not meet the target state.  
- The initial state included **e**, **f**, and **y** on, but **f** and **y** were explicitly turned off during the steps. This implies they are not required for breakout groups or large meetings.  

**Untested Possibilities vs. Excluded Cases:**  
- **Excluded:** Devices **f** and **y** are not required when `breakout_groups` and `large_meeting` are both true (evidenced by their being turned off and rewarded).  
- **Untested:** Whether **e** should remain on or be turned off in this configuration (the final on-list included **e**, but task failure suggests this might still be incorrect).  

**Alternative Explanations:**  
- The failure could stem from an untested requirement (e.g., **e** should be off, or another device like **d** should be on). This single example cannot confirm or rule out all possibilities.  

**Applicability:**  
This rule applies to bookings with `breakout_groups: true` and `large_meeting: true`. Other attributes (e.g., `presentation`, `training`, `remote_attendees`) are not directly addressed here.
