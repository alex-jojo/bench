---
name: multi-select-mr09-r17
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Configure room devices for presentations with remote attendees and large meetings, delegating breakout group setup to a shared capability.

## When to Use
Triggered when `presentation=true`, `remote_attendees=true`, and `large_meeting=true` in booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`

## Workflow
1. Check if `breakout_groups` is true in the booking.
2. If true:  
   [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout groups device setup]  
3. If false:  
   - Set devices a, b, c, d to **on**  
   - Set device e to **off**  
4. Verify all required devices are on/off according to the configuration.  
5. Call `ready()` to finalize the setup.

## Verification
- When `breakout_groups=true`: Confirm devices a and b are on, d and x are off (via reuse skill).  
- When `breakout_groups=false`: Confirm devices a, b, c, d are on, and e is off.  
- Use `ready()` to confirm the room is set up correctly.

## Constraints / Guardrails
- This skill applies only when `presentation=true`, `remote_attendees=true`, and `large_meeting=true`.  
- Breakout group delegation is handled by the `breakout-groups-configuration` skill.  
- Does not account for `training` or other attributes beyond the specified conditions.

## Output
Devices a, b, c, d are on and e is off (when breakout_groups is false), or devices a and b are on, d and x are off (when breakout_groups is true), with the room marked as ready.
