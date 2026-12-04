---
name: multi-select-mr07-r10
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When `remote_attendees` is **true** and `large_meeting` is **true**, device **x** must be **on** to satisfy the room setup policy. This is inferred from the failure of the episode where `x` was turned off during this condition, despite other devices (`a`, `b`, `d`) being activated.

**Applicability:**  
This rule applies to the combination of `remote_attendees = true` and `large_meeting = true` in the booking attributes. It suggests that device `x` is required under these conditions, possibly to support remote participants in a large meeting (e.g., enabling video conferencing or additional screens).

**Unresolved Cases:**  
- The exact role of device `x` is unclear without the device catalog. Alternative explanations (e.g., `x` being unrelated to remote attendance) cannot be ruled out.  
- The failure of this episode does not confirm whether other devices (e.g., `a`, `b`, `d`) were correctly configured, as their inclusion in the final `on` list may or may not align with the policy.  
- No evidence links `breakout_groups` or `training` to device states in this case.

**Evidence Cited:**  
- Trajectory R10: `remote_attendees = true`, `large_meeting = true`, and turning `x` off led to `task_success = false`.  
- The initial state had `x` on, but it was explicitly turned off during the steps, which may have violated the policy.  

**Untested Possibilities:**  
- Device `x` might also depend on other attributes (e.g., `presentation`).  
- The failure could stem from missing devices (e.g., `c` not being activated).  

This rule is provisional and requires further validation across similar booking conditions.
