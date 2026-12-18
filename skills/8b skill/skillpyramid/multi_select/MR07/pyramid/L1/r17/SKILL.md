---
name: multi-select-mr07-r17
description: |
  Provisional Skill: Device Requirements for Meeting Configurations (reused from attribute-to-device-mappings)
---

### Provisional Skill: Device Requirements for Meeting Configurations

**Supported Rules:**
[reuse skill: attribute-to-device-mappings | when: meeting attributes are defined | provides: standardized device mapping]

**Conclusion:**  
Device requirements are now delegated to the canonical `attribute-to-device-mappings` skill, which handles all attribute-to-device relationships. This maintains the original evidence-based rules for `d` and `f` while eliminating redundancy.

## When to Use
When configuring devices for a meeting based on attributes like `remote_attendees`, `breakout_groups`, `presentation`, `large_meeting`, and `training`.

## Inputs / Expected Context
- `remote_attendees`: Boolean indicating remote attendance
- `breakout_groups`: Boolean indicating group splitting
- `presentation`: Boolean indicating presentation needs
- `large_meeting`: Boolean indicating group size
- `training`: Boolean indicating training session

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Devices are required based on attribute values, not names.
- No device is tied to more than two attributes.
- Training requires `e` and `c` for audio/visual support, even without explicit presentation.

## Output
Mapped device IDs (`a`, `b`, `c`, `d`, `e`, `f`) based on attribute values.
