---
name: attribute-based-device-activation
description: |
  Determine required devices based on meeting attributes using a unified policy.
---

# Attribute-Based Device Activation

## Purpose
Map meeting attributes to required devices using a policy-driven rule set that activates devices conditionally based on specific attributes like `presentation`, `remote_attendees`, and `training`.

## When to Use
When configuring room devices for a meeting based on organizer-provided attributes such as group size, remote attendance, presentation needs, training sessions, or breakout groups.

## Inputs / Expected Context
- Meeting attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`
- Device catalog: {"a":"Main lighting","b":"Door occupancy sign","c":"Projector","d":"Video conferencing terminal","e":"Lectern amplification","f":"Shared whiteboard link","x":"Background music","y":"Decorative lights"}

## Workflow
1. **Main lighting (a)**: Enable if `large_meeting=true` or as a default.
2. **Door occupancy sign (b)**: Enable if `large_meeting=true` or `remote_attendees=true`.
3. **Projector (c)**: Enable if `presentation=true`.
4. **Video conferencing terminal (d)**: Enable if `remote_attendees=true`.
5. **Lectern amplification (e)**: Enable if `presentation=true` or `training=true`.
6. **Shared whiteboard link (f)**: Enable if `breakout_groups=true` or `training=true`.
7. **Background music (x)** and **Decorative lights (y)**: Excluded by default unless explicitly required by untested attributes.

## Verification
Confirm the on-list contains exactly the devices enabled by the above rules for the given attributes. No extra or missing devices should be present.

## Constraints / Guardrails
- Devices are evaluated strictly by attribute, not by name or contextual assumptions.
- `x` and `y` are excluded unless explicitly required by untested scenarios.
- Rules are applied in isolation; no overlaps or dependencies between attributes are assumed.

## Output
A complete set of required device IDs based on the meeting's attributes, following the unified policy.
