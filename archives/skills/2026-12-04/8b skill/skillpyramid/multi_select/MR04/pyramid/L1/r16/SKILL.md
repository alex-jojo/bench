---
name: multi-select-mr04-r16
description: |
  Configure devices for presentation with remote attendees using attribute-based rules
---

### Skill: Device Configuration for Presentation with Remote Attendees

**Rules:**  
1. **When `presentation` is true and `remote_attendees` is true**:  
   [reuse skill: set-device-states-by-attributes | when: presentation=true and remote_attendees=true | provides: attribute-based device state determination]  
   - This skill delegates device state configuration to the general attribute-based rule set.  

**Applicability:**  
- This rule set applies to the booking attributes in this instance:  
  - `presentation`: true  
  - `remote_attendees`: true  
  - `training`: false  
  - `large_meeting`: false  
  - `breakout_groups`: false  

**Evidence from Trajectory R16:**  
- Devices `a`, `b`, and `c` were initially off and were explicitly turned on (steps 1–3).  
- Devices `f` and `x` were initially on but were turned off (steps 4–5).  
- Device `d` was already on and remained on, aligning with the final on-list.  
- The final `ready()` call succeeded, confirming the target state.  

**Unresolved Alternatives:**  
- **Device `d`'s state**: The policy does not explicitly tie `d` to any attribute in this case. Its initial state was correct, so no action was needed.  
- **Impact of `large_meeting`/`breakout_groups`**: These attributes were false, but their absence does not rule out potential rules for other devices.  

**Excluded Possibilities:**  
- The evidence rules out the need to adjust `d` or other devices beyond the specified rules.  
- The success of the trajectory confirms that the applied rules (for `a`, `b`, `c`, `f`, `x`) are sufficient for the given attributes.  

**Limitation:**  
This skill is specific to the observed attributes and does not generalize to all combinations of `presentation`, `remote_attendees`, and `training`.
