---
name: multi-select-mr11-r12
description: |
  Device Requirements for Training with Large Groups and Breakout Groups using reusable device enablement
---

### Device Requirements for Training with Large Groups and Breakout Groups

**Purpose**  
Configures room devices for training sessions with large groups and breakout groups by reusing attribute-based device enablement logic.

**When to Use**  
- When **training = true**, **large_meeting = true**, and **breakout_groups = true**.  
- When **presentation = false** to override default lectern amplification behavior.  

**Inputs / Expected Context**  
- Boolean attributes: `presentation`, `remote_attendees`, `large_meeting`, `training`, `breakout_groups`.  
- No additional context required beyond attribute values.  

**Workflow**  
1. **[reuse skill: device-enablement-by-attribute | when: large_meeting = true and breakout_groups = true | provides: main lighting (a), shared whiteboard link (f), door occupancy sign (b)]**  
2. **Lectern amplification (e):** Enable if **training = true** and **presentation = false**.  

**Verification**  
- Confirm devices `a`, `b`, `f`, and `e` (if applicable) are enabled exactly when their corresponding attributes are true.  
- Ensure no extraneous devices are activated.  

**Constraints / Guardrails**  
- Relies on `device-enablement-by-attribute` for core attribute-to-device mapping.  
- Overrides default `lectern amplification (e)` behavior when `presentation = false`.  
- Does not handle venue-specific policies or unlisted devices.  

**Output**  
- A list of enabled devices matching the required attribute conditions, with `e` enabled only when `training = true` and `presentation = false`.
