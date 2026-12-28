---
name: device-selection-abstract
description: |
  Device Selection Based on Booking Attributes
---

# Device Selection Based on Booking Attributes

## Purpose
A high-level skill that determines required devices for bookings by evaluating attributes like presentation, remote attendees, training, large meeting, and breakout groups, while respecting fixed venue policies.

## When to Use
- When booking a meeting with specific attributes requiring device setup
- When venue policies mandate certain devices regardless of attributes
- When attributes conflict with intuitive expectations

## Inputs / Expected Context
- Booking attributes: presentation (boolean), remote_attendees (boolean), training (boolean), large_meeting (boolean), breakout_groups (boolean)
- Venue fixed policies: always-on devices (e.g., main lighting, door sign)
- Device catalog: a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), e (Lectern amplification), f (Shared whiteboard link), x (Background music), y (Decorative lights)

## Workflow
1. Evaluate booking attributes to identify required devices:
   - Presentation → Projector (c)
   - Remote attendees → Video conferencing terminal (d)
   - Training → Projector (c), Lectern amplification (e)
   - Breakout groups → Shared whiteboard link (f)
   - Large meeting → Main lighting (a)
2. Apply fixed venue policies to always-enable devices: Main lighting (a), Door occupancy sign (b)
3. Exclude devices not explicitly required by attributes or policies (e.g., background music x, decorative lights y)
4. Confirm final on-list matches required devices through `ready()` call

## Verification
- Check that all required devices are enabled based on attributes and policies
- Ensure no unnecessary devices are included (e.g., door sign b when not required)
- Validate that the on-list passes the final `ready()` confirmation

## Constraints / Guardrails
- Prioritize explicit attribute-based requirements over intuitive expectations
- Respect venue-fixed policies for always-on devices
- Avoid enabling devices not directly tied to the booking attributes
- Handle attribute conflicts by following the most specific rule (e.g., training overrides presentation for projector)

## Output
A complete list of enabled devices matching the booking attributes and venue policies, confirmed via `ready()` call.
