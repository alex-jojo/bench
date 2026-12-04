---
name: multi-select-mr11-r17
description: |
  Configure devices for large remote presentations with reuse for breakout groups.
---

# Remote Presentation with Breakout Group Reuse

## Purpose
Ensure devices a, b, c, d, e are on when presentation, remote_attendees, and large_meeting are true, with conditional reuse of breakout group configuration.

## When to Use
Triggered when `presentation`, `remote_attendees`, and `large_meeting` are all true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `presentation`, `remote_attendees`, `large_meeting` all true
- Optional: `breakout_groups` status for conditional reuse

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: configure breakout group devices]
2. If breakout_groups is false (default for this scenario):
   a. Turn on devices **a**, **b**, **c**, **d**, and **e** if not already on.
3. Confirm all required devices are in their target states.

## Verification
- Devices **a**, **b**, **c**, **d**, and **e** must be on.
- If breakout_groups is true, devices **a**, **b**, **f** must be on and **d**, **x**, **y** off (via reuse).
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This configuration applies **only** when `presentation`, `remote_attendees`, and `large_meeting` are true.
- Breakout group configuration is conditionally applied via reuse reference.
- Other attributes (e.g., `training`) are not relevant to this specific rule.

## Output
- Final on-list containing **a**, **b**, **c**, **d**, **e** (or breakout group configuration if triggered).
