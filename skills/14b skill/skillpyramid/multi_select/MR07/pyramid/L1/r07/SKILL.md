---
name: multi-select-mr07-r07
description: |
  Provisional Skill for Instance R07 with lighting delegation
---

### Provisional Skill for Instance R07

**Supported Rules (Established by Observations):**  
1. **`presentation = true`** → Enable **`c` (Projector)** and **`e` (Lectern amplification)**.  
   - Observed in R07: The request included a presentation, and both devices were enabled.  
2. **`remote_attendees = true`** → Enable **`d` (Video conferencing terminal)**.  
   - Observed in R07: Remote attendees were noted, and the terminal was enabled.  
3. **`breakout_groups = true`** → Enable **`f` (Shared whiteboard link)**.  
   - Observed in R07: Breakout groups were planned, and the whiteboard link was enabled.  
4. **`large_meeting = true`** → Enable **`b` (Door occupancy sign)**.  
   - Observed in R07: The group was described as large, and the sign was enabled.  

**Unresolved Alternatives (Not Ruled Out by Evidence):**  
- **`x` (Background music)** and **`y` (Decorative lights)** were not enabled, but this does not rule out their use in other scenarios (e.g., non-large meetings or non-presentation events).  

**Excluded Possibilities (Ruled Out by Evidence):**  
- **`training = false`** → No devices specific to training (none exist in the catalog) were enabled.  
- **`training`** is not a factor in this instance, so no training-related devices were required.  

**Limitations:**  
This instance does not establish **always/never** rules for **`b`** or **`f`**. For example, **`b`** might not be needed for small meetings, and **`f`** might not be required without breakout groups. Further data is needed to confirm these patterns.  

**Actionable Guidance:**  
For similar requests with `presentation`, `remote_attendees`, `breakout_groups`, and `large_meeting` attributes, enable **`b, c, d, e, f`**. Verify **`a`** is already enabled via the shared lighting setup skill before proceeding.

## Workflow
[reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]
1. Confirm device "a" (Main lighting) is enabled via the shared lighting setup skill.
2. Enable device "b" (Door occupancy sign) if `large_meeting = true`.
3. Enable devices "c" (Projector) and "e" (Lectern amplification) if `presentation = true`.
4. Enable device "d" (Video conferencing terminal) if `remote_attendees = true`.
5. Enable device "f" (Shared whiteboard link) if `breakout_groups = true`.
6. Ensure the on-list contains "b, c, d, e, f" before calling ready().

## Verification
- Confirm device "a" is enabled via the shared lighting setup skill.
- The on-list must contain "b, c, d, e, f" after enabling devices.
- Device status shows "a" as enabled (delegated to shared skill).

## Constraints / Guardrails
- Only applicable during initial room setup for non-training meetings.
- Cannot be used to disable main lighting once enabled.
- Must be executed before any other device-specific configurations.
- Device "a" must be enabled via the shared skill before proceeding with other configurations.
