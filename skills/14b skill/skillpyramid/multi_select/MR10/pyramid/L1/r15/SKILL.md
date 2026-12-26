---
name: multi-select-mr10-r15
description: |
  Provisional Skill for Device Setup in Training Sessions with Remote Attendees (with reuse)
---

### Provisional Skill for Device Setup in Training Sessions with Remote Attendees

**Observed Conditions**  
In trajectory **R15**, the following attributes were present:  
- `training = true` (a training session)  
- `remote_attendees = true` (some participants joined remotely)  
- `presentation = false` (no presentation planned)  
- `large_meeting = false` (small group)  
- `breakout_groups = false` (group remained unified)  

**Required Devices Confirmed**  
The successful final on-list included devices:  
- **a (Main lighting)**  
- **b (Door occupancy sign)**  
- **d (Video conferencing terminal)**  
- **e (Lectern amplification)**  

**Evidence-Based Rules**  
1. **Video conferencing terminal (d)** is required when `remote_attendees = true` [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: device d enabled]  
2. **Lectern amplification (e)** is likely required for `training = true` (observed in R15).  
3. **Main lighting (a)** and **door occupancy sign (b)** may be standard for all bookings (enabled in R15 but not explicitly tied to attributes).  

**Unresolved Alternatives**  
- **Shared whiteboard link (f)** and **projector (c)** were not enabled, but their exclusion cannot be ruled out for this case (e.g., `presentation = false` might exclude the projector, but this is not explicitly confirmed).  
- **Background music (x)** and **decorative lights (y)** were not enabled, but their irrelevance is not proven (e.g., they might be optional for training sessions).  

**Untested Possibilities**  
- Whether `large_meeting = true` would add or remove devices (not tested here).  
- Whether `breakout_groups = true` would require additional devices (not applicable in this case).  

**Conclusion**  
For training sessions with `remote_attendees = true`, enable **a, b, d, e**. However, this does not establish universal rules; further data is needed to confirm dependencies on attributes like `presentation` or `large_meeting`.

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: device d enabled]  
2. Enable device `a` (Main lighting) using `enable_device("a")`  
3. Enable device `b` (Door occupancy sign) using `enable_device("b")`  
4. Enable device `e` (Lectern amplification) using `enable_device("e")`  

## Verification
- Confirm device `d` appears in the final on-list via reuse reference  
- Confirm devices `a`, `b`, and `e` are enabled manually  
- Ensure no other devices are enabled for this condition  

## Constraints / Guardrails
- Reuse reference for device `d` is only applicable when `remote_attendees = true`  
- Manual enablement of `a`, `b`, and `e` remains unchanged  
- Does not consider other attributes like `presentation`, `breakout_groups`, or `large_meeting` for this specific configuration  
- Must not be combined with other device rules in this atomic skill
