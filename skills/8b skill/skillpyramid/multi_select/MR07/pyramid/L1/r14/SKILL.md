---
name: multi-select-mr07-r14
description: |
  Enables video conferencing terminal when remote attendance is required, reusing attribute-to-device mappings
---

### Skill:  
**When `remote_attendees` is true, enable the Video Conferencing Terminal (`d`) via attribute-to-device mappings.**  

### Applicability:  
- **Required by**: `remote_attendees = true` (explicitly stated in the request).  
- **Supported by**: The trajectory enabled `d` (rewarded with 1 point), aligning with the policy that `remote_attendees` triggers the need for video conferencing.  

### Exclusions:  
- **`b` (Door occupancy sign)**: Enabled but not explicitly required by any attribute. The evidence does not confirm its necessity, and its inclusion may be coincidental or based on untested assumptions.  
- **`e` (Lectern amplification)**: Enabled but not directly tied to any attribute. The failure suggests it may be unnecessary, though the policy allows for up to two attributes to govern a device.  

### Unresolved Alternatives:  
- **Missing devices**: The task failed, implying additional devices (e.g., `c` for visual aids, `f` for collaboration) might be required, but the request does not specify attributes to justify them.  
- **`large_meeting`**: While true, no device in the on-list (`b`, `d`, `e`) is explicitly tied to this attribute, leaving ambiguity about whether `b` or `e` are required for large groups.  

### Evidence:  
- **Trajectory R14**: Enabled `d` (rewarded), but the final setup failed, indicating insufficient devices.  
- **Policy**: Devices are required based on attributes, not names. `d` is the only device directly linked to `remote_attendees`.  

### Workflow  
[reuse skill: attribute-to-device-mappings | when: remote_attendees = true | provides: d]  
Confirm `d` is enabled based on attribute-to-device mappings.  

### Verification  
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.  

### Constraints / Guardrails  
- Devices are required based on attribute values, not names.  
- No device is tied to more than two attributes.  
- Training requires `e` and `c` for audio/visual support, even without explicit presentation.
