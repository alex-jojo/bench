---
name: multi-select-mr12-r02
description: |
  Skill that enables core in-person setup with breakout group support via reusable whiteboard link
---

### Skill:  
**For a small group (large_meeting=false), all in-person attendance (remote_attendees=false), no training (training=false), no presentation (presentation=false), and breakout groups (breakout_groups=true), the required devices are "Main lighting" (a), "Door occupancy sign" (b), and "Shared whiteboard link" (f).**  

### Applicability:  
- **"Main lighting" (a)**: Enabled in the trajectory, likely required for general room use.  
- **"Door occupancy sign" (b)**: Enabled, possibly required for in-person attendance.  
- **"Shared whiteboard link" (f)**: Enabled, likely required for breakout group collaboration.  

### Evidence:  
- The trajectory successfully enabled **a, b, f** and called `ready()` with a positive outcome (task_success=true).  
- No other devices (e.g., projector, video conferencing terminal) were enabled, and the system accepted the final list.  

### Unresolved Alternatives:  
- **Alternative 1**: Could "Door occupancy sign" (b) be optional? The evidence does not rule this out, as the trajectory includes it but no explicit policy explains its necessity.  
- **Alternative 2**: Could "Shared whiteboard link" (f) be required only for breakout groups? The evidence supports this, but other scenarios (e.g., large meetings) might require different tools.  

### Exclusions:  
- **"Video conferencing terminal" (d)** and **"Projector" (c)** were not enabled, and the system did not flag them as required, indicating they are irrelevant for this configuration.  
- **"Lectern amplification" (e)** and **"Background music" (x)** are not tied to the observed conditions.  

### Notes:  
This rule applies to the specific instance in the trajectory and does not generalize to all scenarios. Other configurations (e.g., remote attendees) may require different devices.

## Workflow
1. **Enable "Main lighting" (a)** for basic room illumination.  
2. **Enable "Door occupancy sign" (b)** to indicate in-person attendance.  
3. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: collaborative whiteboard access]  
4. **Verify** all required devices are active in the final on-list.  

## Verification
Confirm "a", "b", and "f" are included in the `on` array after calling `ready()`.

## Constraints / Guardrails
- Only applies when `breakout_groups` is explicitly true.  
- Relies on the shared-whiteboard-link-for-breakout-groups skill to enable "Shared whiteboard link" (f).  
- Does not activate for non-breakout group configurations.  
- Requires "Main lighting" (a) and "Door occupancy sign" (b) to be enabled alongside.  
- No dependencies on other devices like projectors or video conferencing terminals.
