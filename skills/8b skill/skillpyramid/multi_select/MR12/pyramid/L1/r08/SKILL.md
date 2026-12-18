---
name: device-enablement-for-large-meetings-with-breakout-groups
description: |
  Enables essential devices for large meetings with breakout groups
---

### Device Enablement for Large Meetings with Breakout Groups

**Purpose**  
Activate main lighting, door occupancy sign, and shared whiteboard link for large meetings requiring breakout groups.

**When to Use**  
When `large_meeting = true` and `breakout_groups = true`, with no remote attendees and no training session.

**Inputs / Expected Context**  
- `large_meeting` = true  
- `breakout_groups` = true  
- `remote_attendees` = false  
- `training` = false  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  
2. Enable "a" (Main lighting)  
3. Enable "b" (Door occupancy sign)  
4. Call `ready()` to confirm device configuration  

**Verification**  
Check that "a", "b", and "f" are in the `on` array after `ready()` is called.  

**Constraints / Guardrails**  
- Does not activate for small meetings or non-breakout scenarios.  
- Excludes video conferencing terminals, projectors, and background music based on reward feedback.  
- Requires explicit confirmation via `ready()` to finalize setup.  

**Output**  
Confirmed device setup with main lighting, occupancy sign, and shared whiteboard link for large breakout meetings.
