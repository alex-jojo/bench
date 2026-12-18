---
name: multi-select-mr11-r06
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups using shared device enablement
---

### Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Supported Rule:**  
When `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`, activate the device-enablement-by-attribute skill with these parameters:  
- `remote_attendees = true`  
- `large_meeting = true`  
- `breakout_groups = true`  

**Applicability:**  
This rule applies to the instance where the request explicitly states:  
- "We're a large group" (`large_meeting = true`)  
- "Some people will join remotely" (`remote_attendees = true`)  
- "We'll split into breakout groups" (`breakout_groups = true`)  
- No presentation (`presentation = false`) and no training (`training = false`).  

**Evidence from Trajectory (R06):**  
- Enabled devices **d, b, a, f** were confirmed as required by the successful final `ready()` call.  
- Rewards for enabling these devices (steps 1–4) align with the policy of rewarding correct device activation.  

**Unresolved Alternatives:**  
1. **Door occupancy sign (b):** While linked to `large_meeting`, its necessity could depend on venue-specific policies not explicitly stated in the task.  
2. **Main lighting (a):** May be required for all large meetings, but could also be context-dependent (e.g., time of day, room layout).  
3. **Shared whiteboard link (f):** Directly tied to `breakout_groups`, but could also be used for collaboration in other scenarios.  

**Excluded Possibilities:**  
- **Lectern amplification (e):** Not enabled, consistent with `training = false` (no training session).  
- **Background music (x):** Not required, as no attribute (e.g., `presentation`, `large_meeting`) explicitly demands it.  

**Limitation:**  
This rule is provisional and applies only to the specific combination of attributes in this instance. Other scenarios (e.g., with `presentation = true`) may require additional devices.

## Workflow
[reuse skill: device-enablement-by-attribute | when: remote_attendees = true and large_meeting = true and breakout_groups = true | provides: d, b, a, f]

## Verification
- Confirm devices `d`, `b`, `a`, and `f` are enabled exactly when `remote_attendees`, `large_meeting`, and `breakout_groups` are true.  
- Ensure no extraneous devices are activated.  

## Constraints / Guardrails
- Relies on device-enablement-by-attribute for precise device activation.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.
