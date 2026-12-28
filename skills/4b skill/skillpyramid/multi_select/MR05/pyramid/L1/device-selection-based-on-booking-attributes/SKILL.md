---
name: device-selection-based-on-booking-attributes
description: |
  A high-level skill for determining required devices using booking attributes and policy rules.
---

# Device Selection Based on Booking Attributes

## Purpose
This skill abstracts the process of selecting required devices for a booking by evaluating attributes and applying venue-specific policies.

## When to Use
When booking a room and determining which devices (e.g., lighting, projectors, whiteboards) are needed based on attributes like presentation, remote attendees, training, large_meeting, and breakout_groups.

## Inputs / Expected Context
- `presentation` (boolean)
- `remote_attendees` (boolean)
- `training` (boolean)
- `large_meeting` (boolean)
- `breakout_groups` (boolean)
- Device catalog (ID to name mapping)

## Workflow
1. Evaluate the booking attributes to identify required devices.
2. Apply venue-specific policy rules to determine device enablement.
3. Enable devices based on attribute-value combinations.
4. Confirm readiness by validating the final on-list contains exactly the required devices.

## Verification
Check that the final on-list includes all required devices and excludes unnecessary ones, ensuring compliance with policy and attribute-based requirements.

## Constraints / Guardrails
- Adhere to venue-specific fixed setup policies.
- Avoid enabling devices not explicitly required by attributes or policy.
- Ensure no extra devices are included beyond those necessary for the booking.

## Output
A list of enabled device IDs (e.g., ["a", "c", "f"]) that meet the booking's attribute-based requirements and policy guidelines.
