---
name: multi-select-mr05-r04
description: |
  Provisional Skill for Instance R04
---

### Provisional Skill for Instance R04

**Supported Rules:**  
- **When `training` is true and `breakout_groups` is true**, devices **a**, **b**, and **e** should be **on**.  
- **When `remote_attendees` is false**, devices **f** and **y** should be **off**.  

**Observations from R04:**  
- The booking had `training=true`, `breakout_groups=true`, and `remote_attendees=false`.  
- Final on-list: **a, b, e** (on); **f, y** (off).  
- Initial on-list included **e, f, y**, but **f** and **y** were turned off during the episode.  

**Inclusion Evidence:**  
- Turning **a** and **b** on (initially off) and **f, y** off (initially on) earned rewards, suggesting these changes aligned with the target state.  
- The final `ready()` call succeeded, confirming the target state was achieved.  

**Exclusion of Alternatives:**  
- **Remote_attendees=false** rules out devices for remote participation (e.g., **y**).  
- **Training=true** likely requires **a** and **b** (e.g., training-specific tools).  

**Unresolved Cases:**  
- **Large_meeting=true** and **presentation=false** were not directly tested as triggers for device states.  
- Device **e**’s role is ambiguous (could be tied to `large_meeting` or `breakout_groups`).  
- No evidence links **e** to `remote_attendees` or `presentation`.  

**Alternative Explanations:**  
- **e** might be required for `large_meeting=true` regardless of other attributes.  
- **f** and **y** might be disabled by `presentation=false` (not `remote_attendees=false`).  

This skill applies to bookings with `training=true`, `breakout_groups=true`, and `remote_attendees=false`. Further data is needed to confirm attribute-device mappings for **e**, **f**, and **y**.
