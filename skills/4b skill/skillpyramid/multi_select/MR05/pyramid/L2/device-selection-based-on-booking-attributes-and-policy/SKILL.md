---
name: device-selection-based-on-booking-attributes-and-policy
description: |
  A high-level skill for determining required devices using booking attributes and venue-specific policies.
---

# Device Selection Based on Booking Attributes and Venue Policies

## Purpose
This skill abstracts the process of selecting required devices for a booking by evaluating attributes and applying venue-specific policies, reusing a narrower skill for attribute-based logic.

## When to Use
When booking a room and determining which devices (e.g., lighting, projectors, whiteboards) are needed based on attributes like presentation, remote attendees, training, large_meeting, and breakout_groups, while adhering to venue policies.

## Inputs / Expected Context
- `presentation` (boolean)
- `remote_attendees` (boolean)
- `training` (boolean)
- `large_meeting` (boolean)
- `breakout_groups` (boolean)
- Device catalog (ID to name mapping)
- Venue-specific policy rules

## Workflow
1. Evaluate booking attributes to identify required devices.
2. [reuse skill: device-selection-based-on-booking-attributes | when: applying venue-specific policies | provides: device enablement based on attributes]
3. Enable devices based on attribute-value combinations.
4. Confirm readiness by validating the final on-list contains exactly the required devices.  

## Verification
Check that the final on-list includes all required devices and excludes unnecessary ones, ensuring compliance with policy and attribute-based requirements.

## Constraints / Guardrails
- Adhere to venue-specific fixed setup policies.  
- Avoid enabling devices not explicitly required by attributes or policy.  
- Ensure no extra devices are included beyond those necessary for the booking.  
- Reuse the narrower skill's framework for attribute-based logic, with venue-specific policies applied as a layer.

## Output
A list of enabled device IDs (e.g., ["a", "c", "f"]) that meet the booking's attribute-based requirements and policy guidelines.
