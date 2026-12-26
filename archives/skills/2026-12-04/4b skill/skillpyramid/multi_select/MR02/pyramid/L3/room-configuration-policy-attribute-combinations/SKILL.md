---
name: room-configuration-policy-attribute-combinations
description: |
  High-level skill for abstracting room device setup based on attribute combinations, enabling reusable policy logic across lower-level skills.
---

# Room Configuration Policy Based on Attribute Combinations

## Purpose
A high-level skill that abstracts the common task schema of configuring room devices based on combinations of booking attributes (e.g., training + breakout_groups, presentation + large_meeting), ensuring devices are on/off according to a fixed policy tied to at most two attributes.

## When to Use
When setting up a room for a booking with attributes like training, breakout_groups, remote_attendees, large_meeting, and presentation, and when devices must be configured according to a fixed policy that maps at most two attributes to device states.

## Inputs / Expected Context
- Booking attributes (training, breakout_groups, remote_attendees, large_meeting, presentation)
- Initial device states
- Device catalog mapping
- Policy rules defining device states for attribute combinations

## Workflow
1. Identify attribute combinations that determine device states (e.g., training + breakout_groups, presentation + large_meeting).
2. Apply the fixed policy: devices are on if required by at most two attributes, off otherwise.
3. For each attribute combination, activate devices based on the policy (e.g., training → device a, breakout_groups → device b).
4. Deactivate devices not required by any attribute combination.
5. Confirm all required devices are on and others are off via `ready()`.

## Verification
- All devices required by attribute combinations are on.
- All devices not required by any combination are off.
- The final state matches the target configuration defined by the policy.

## Constraints / Guardrails
- Devices are determined by at most two attributes.
- The policy overrides initial device states if they conflict with attribute requirements.
- No device is always on or always off unless explicitly required by the policy.
- The fixed policy must be applied consistently across all attribute combinations.

## Output
A room configuration where devices are on/off based on the booking attributes, following a fixed policy that maps at most two attributes to device states.
