---
name: multi-select-mr06-r15
description: |
  Provisional Skill for Instance R15 with Reuse
---

# Provisional Skill for Instance R15

## Purpose
Delegate device enablement to a shared atomic skill based on booking attributes, while retaining task-specific logic for this instance.

## When to Use
Triggered when booking attributes require device enablement via [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device configuration].

## Inputs / Expected Context
- Booking attributes (`remote_attendees`, `training`, `breakout_groups`) observed in R15
- Task state: `remote_attendees` true, `training` true, `breakout_groups` true

## Workflow
1. [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device configuration]
2. Confirm the on-list contains `d`, `e`, and `f` based on attribute triggers (remote_attendees → d, training → e, breakout_groups → f).

## Verification
- Ensure devices `d`, `e`, and `f` are enabled via the shared skill's rules.
- Confirm no other devices are enabled unless explicitly required by the shared skill (e.g., `a`, `b` are not enabled in this instance).

## Constraints / Guardrails
- This skill does not handle untested scenarios (e.g., `a`/`b` for large meetings) as they are managed by the shared skill.
- Device enablement is strictly governed by the shared skill's attribute-based rules.

## Output
A complete on-list of enabled device IDs (`d`, `e`, `f`) derived from attribute triggers, ready for final confirmation.
