---
name: multi-select-mr07-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `breakout_groups` is true and `large_meeting` is true, devices **a** and **b** should be turned **on**, while devices **e** and **y** should be turned **off**. Device **f** remains **on** if initially active.  

**Observations from Trajectory R03:**  
- The booking had `breakout_groups: true` and `large_meeting: true`.  
- The initial state included devices **e**, **f**, and **y** as on.  
- The steps turned on **a** and **b** (earning rewards), turned off **e** and **y** (with **e** earning no reward for toggling), and left **f** on.  
- The final state `["a", "b", "f"]` triggered `ready()`, but `task_success` was **false**, indicating the target state was not fully met.  

**Inclusion (Supported by Evidence):**  
- Devices **a** and **b** are required for breakout groups in large meetings (confirmed by successful toggles and rewards).  
- Devices **e** and **y** are excluded (turned off) in this scenario.  

**Exclusion (Evidence Rules Out):**  
- The initial presence of **f** in `initial_on` does not require it to be turned off, as it remained on in the final state.  

**Unresolved Alternatives:**  
- The failure of `task_success` suggests an untested possibility: **another device** (e.g., **c**, **d**, or **g**) may be required for this configuration, or **f** may need to be toggled differently.  
- The policy might depend on additional attributes (e.g., `training` or `remote_attendees`) not tested here, though they were false in this case.  

**Applicability:**  
This rule applies to bookings with `breakout_groups: true` and `large_meeting: true`. Other attributes (e.g., `presentation`, `training`, `remote_attendees`) are not directly tied to this configuration in the observed data.  

**Caveat:**  
A single episode cannot confirm an "always" or "never" rule. Further testing is needed to validate whether **f** should remain on or if other devices are required.
