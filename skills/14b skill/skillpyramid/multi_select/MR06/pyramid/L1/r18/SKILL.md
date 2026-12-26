---
name: multi-select-mr06-r18
description: |
  Provisional Skill for Device Setup in Training Sessions (Delegated to Atomic Rule)
---

# Provisional Skill for Device Setup in Training Sessions (Delegated to Atomic Rule)

## Purpose
Delegate device enablement for training sessions to the atomic rule `device-enablement-attributes`, which handles device activation based on booking attributes.

## When to Use
Triggered when `training` is true (training session), and optionally when `presentation`, `breakout_groups`, or `large_meeting` are also true.

## Inputs / Expected Context
- Booking attributes (`training`, `presentation`, `breakout_groups`, `large_meeting`, `remote_attendees`)
- Current device state (all devices start off)

## Workflow
1. [reuse skill: device-enablement-attributes | when: training=true | provides: device enablement based on booking attributes]
2. Confirm the on-list contains only devices enabled by the atomic rule (e.g., `a`, `b`, `c`, `e`, `f` if attributes match).

## Verification
- Ensure devices are enabled **only** when their corresponding attribute is true (e.g., `d` is not enabled if `remote_attendees=false`).
- Confirm the on-list matches the exact set of enabled devices derived from the attributes.

## Constraints / Guardrails
- This skill does not handle device disablement or interactions beyond the atomic rule's scope.
- Device enablement is strictly governed by `device-enablement-attributes`; this skill does not override or extend its rules.

## Output
A complete on-list of enabled device IDs (`a`, `b`, `c`, `e`, `f`, etc.) matching the attributes, ready for final confirmation.
