---
name: multi-select-mr02-r01
description: |
  Skill: Device Configuration for Breakout Groups
---

### Skill: Device Configuration for Breakout Groups  
**Rule:** When `breakout_groups` is true, **device 'a' must be on**, and **devices 'd' and 'x' must be off**. Device 'b' remains on if initially on.  

**Applicability:**  
- **Supported by R01:** The trajectory shows that turning on 'a' and turning off 'd' and 'x' (while keeping 'b' on) achieved a successful setup for `breakout_groups: true`.  
- **Attributes:** The rule applies specifically to `breakout_groups: true`, as other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) were false in this case.  

**Unresolved Alternatives:**  
- **Device 'b' status:** The initial state had 'b' on, and it remained on. While this could imply a general rule (e.g., "always on"), the evidence does not confirm whether 'b' is required by default or tied to another attribute.  
- **Other attributes:** If `breakout_groups` were false, the policy might require different devices (e.g., 'd' or 'x' could be on), but this case does not provide data to test such scenarios.  

**Excluded Possibilities:**  
- **Device 'a' not required:** The task success in R01 depends on 'a' being on, so the evidence rules out 'a' being optional for breakout groups.  
- **'d' and 'x' always on:** Their explicit shutdown in R01 contradicts this.  

**Caveat:** This rule applies to the observed conditions in R01. Other bookings with different attributes (e.g., `large_meeting: true`) may require different configurations.
