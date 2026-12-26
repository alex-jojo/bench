---
name: multi-select-mr05-r20
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When `breakout_groups` is true, devices **x** and **y** should be **off**. This is established by the trajectory **R20**, where `breakout_groups: true` and the devices **x** and **y** were explicitly turned off during setup (steps 4–5). The task succeeded after this configuration, indicating alignment with the policy.

**Applicability:**  
This rule applies to the `breakout_groups` attribute. The observation directly links the presence of breakout groups to the deactivation of **x** and **y**. No other attributes (e.g., `presentation`, `training`) are shown to influence **x** or **y** in this case.

**Unresolved Alternatives:**  
- **Untested Possibilities:** Other attributes (e.g., `remote_attendees`, `training`) might also affect **x** or **y**, but no evidence is provided here.  
- **Excluded Possibilities:** The evidence rules out leaving **x** and **y** on when `breakout_groups` is true, as this configuration failed in the given episode.  

**Caveats:**  
A single example cannot confirm an "always" or "never" rule. Further testing is needed to validate this pattern across different bookings. Other devices (**a**, **c**, **e**) being turned on may relate to other attributes (e.g., `training: true`), but this remains unresolved.  

**Trajectory Reference:**  
- **R20** (task_success: true): `breakout_groups: true` → **x** and **y** off.
