---
name: multi-select-mr03-r13
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
- When `presentation`, `training`, and `breakout_groups` are all **true**, devices **a, b, c, d, f** should be **on**, and device **y** should be **off**. This is inferred from the successful setup in trajectory **R13**, where these attributes were true, and the final on-list matched this configuration.  

**Applicability:**  
- This rule applies to bookings with the specific combination of `presentation=true`, `training=true`, and `breakout_groups=true`. It does not address other attribute combinations (e.g., `large_meeting` or `remote_attendees`), which may require different configurations.  

**Unresolved Alternatives:**  
- **Untested Possibilities:** Other attribute combinations (e.g., `presentation=true` alone) may require different device states. The role of `large_meeting` or `remote_attendees` in device control is not addressed here.  
- **Excluded Cases:** The evidence rules out device **y** being on in this scenario, as it was explicitly turned off during the successful setup.  

**Caveats:**  
- This rule is provisional and derived from a single example. It cannot establish "always" or "never" requirements without further data. Alternative explanations (e.g., device **y** being unrelated to `breakout_groups`) remain possible.  

**Reference:** Trajectory **R13** (task_success=true, final on-list: `["a","b","c","d","f"]`).
