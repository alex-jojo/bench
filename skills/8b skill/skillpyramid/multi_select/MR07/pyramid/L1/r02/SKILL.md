---
name: multi-select-mr07-r02
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees and Presentations using shared attribute-to-device mappings
---

# Device Enablement for Large Meetings with Remote Attendees and Presentations  
## Purpose
Enables devices based on meeting attributes using shared attribute-to-device mappings to ensure proper room setup for large meetings with remote attendees and presentations.

## When to Use
When configuring devices for meetings with `remote_attendees=true`, `large_meeting=true`, and `presentation=true`.

## Inputs / Expected Context
- `remote_attendees`: Boolean indicating remote attendance
- `large_meeting`: Boolean indicating group size
- `presentation`: Boolean indicating presentation needs

## Workflow
[reuse skill: attribute-to-device-mappings | when: meeting attributes are evaluated | provides: device enablement based on attributes]  
- Trigger the shared attribute-to-device mappings skill to determine required devices based on `remote_attendees`, `large_meeting`, and `presentation` attributes.  
- Final `ready()` confirms the complete set of enabled devices as required.

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Relies on the shared attribute-to-device mappings skill for device logic.  
- Excludes non-relevant devices like `f` (Shared whiteboard link) and `x` (Background music) as they are not required for this scenario.  
- Does not enforce universal rules for devices like `b` (Door occupancy sign) due to limited testing.

## Output
Mapped device IDs (`a`, `b`, `c`, `d`, `e`) based on attribute values for large meetings with remote attendees and presentations.
