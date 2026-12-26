---
name: enable-devices-a-b-breakout-groups
description: |
  Ensures devices a and b are explicitly turned on when breakout_groups is true
---

# Enable Devices A and B for Breakout Groups

## Purpose
Activates devices **a** and **b** when breakout groups are required, ensuring they are in the `on` state.

## When to Use
- When `breakout_groups` is explicitly set to `true` in the booking attributes.

## Inputs / Expected Context
- Booking attributes must include `breakout_groups: true`.
- Initial device states for **a** and **b** may vary.

## Workflow
1. Verify `breakout_groups` is `true` in the booking attributes.
2. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures a and b are on]
3. Explicitly set device **a** to `on` if it is not already.
4. Explicitly set device **b** to `on` if it is not already.

## Verification
- Confirm devices **a** and **b** are in the `on` state after execution.
- No other devices should be altered unless required by separate rules.

## Constraints / Guardrails
- This skill is **narrower** than broader skills and does not override their additional requirements.
- Does not handle device states for other attributes like `training`, `large_meeting`, or `remote_attendees`.
- Assumes the presence of devices **a** and **b** in the device catalog.

## Output
- Devices **a** and **b** are guaranteed to be `on` when `breakout_groups` is `true`.
