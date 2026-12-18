---
name: device-enablement-by-attribute
description: |
  Enables specific devices based on meeting attributes using a shared atomic logic
---

### Device Enablement Based on Meeting Attributes

**Purpose**  
Activates devices according to predefined attributes: `presentation`, `remote_attendees`, `large_meeting`, `training`, and `breakout_groups`.

**When to Use**  
- When configuring rooms based on explicit attribute values in the request.  
- For scenarios requiring precise device activation tied to specific meeting characteristics.  

**Inputs / Expected Context**  
- Boolean attributes: `presentation`, `remote_attendees`, `large_meeting`, `training`, `breakout_groups`.  
- No additional context required beyond attribute values.  

**Workflow**  
1. **Projector (c)**: Enable if `presentation = true`.  
2. **Video conferencing terminal (d)**: Enable if `remote_attendees = true`.  
3. **Main lighting (a)**: Enable if `large_meeting = true`.  
4. **Lectern amplification (e)**: Enable if `training = true`.  
5. **Shared whiteboard link (f)**: Enable if `breakout_groups = true`.  
6. **Door occupancy sign (b)**: Enable if `large_meeting = true`.  

**Verification**  
- Confirm devices `c`, `d`, `a`, `e`, `f`, and `b` are enabled exactly when their corresponding attributes are true.  
- Ensure no extraneous devices are activated.  

**Constraints / Guardrails**  
- Each device is tied to a single attribute; no combinations or overrides.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

**Output**  
- A list of enabled devices matching the required attribute conditions.

[reuse skill: device-enablement-by-attribute | when: attributes defined | provides: atomic device activation]
