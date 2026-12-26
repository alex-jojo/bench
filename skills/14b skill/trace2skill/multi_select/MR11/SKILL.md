# Complete skill directory

## File SKILL.md

---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Apply these rules based on attributes:
1. **Universal requirements**: Enable Main lighting (a) and Door occupancy sign (b) for all bookings.
2. **Presentation + remote attendees**: Enable Projector (c) and Video conferencing terminal (d) when presentation=true and remote_attendees=true.
3. **Breakout groups**: Enable Shared whiteboard link (f) when breakout_groups=true.
4. **Training sessions**: Follow the same rules as regular meetings but require Lectern amplification (e) if large_meeting=true.
5. **Exceptions**: Large meetings (large_meeting=true) do not require additional devices beyond core rules. Decorative lights (y) and background music (x) are never required.

## Procedure

1. Always enable devices a (Main lighting) and b (Door occupancy sign) first.
2. Check if presentation=true and remote_attendees=true: if both true, enable c (Projector) and d (Video conferencing terminal).
3. Verify breakout_groups=true: if true, enable f (Shared whiteboard link).
4. For training sessions, enable e (Lectern amplification) only if large_meeting=true.
5. Cross-reference enabled devices with [applicability evidence](references/applicability-evidence.md) and reward signals (1 = required, 0 = unnecessary).
6. Confirm the on-list matches required devices before calling ready().


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed device requirements by attribute
---
# Applicability Evidence Reference

## Core Rules

| Attribute Condition                     | Required Device IDs |
|----------------------------------------|---------------------|
| Always                                 | a, b                |
| presentation=true + remote_attendees=true | c, d               |
| breakout_groups=true                   | f                  |
| training=true + large_meeting=true     | e                  |

## Exceptions
- Large meetings (large_meeting=true) do not require additional devices beyond core rules.
- Decorative lights (y) and background music (x) are never required.
- Lectern amplification (e) requires both training=true and large_meeting=true.

