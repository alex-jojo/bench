---
name: multi-select-mr11-r08
description: |
  Room Setup for Training, Large Meetings, and Remote Attendees with Breakout Reuse
---

# Room Setup for Training, Large Meetings, and Remote Attendees with Breakout Reuse

## Purpose
Configure room devices for training sessions with large groups and remote attendees, while delegating breakout group device configuration to a shared skill.

## When to Use
Triggered when **training = true**, **large_meeting = true**, and **remote_attendees = true**. Also delegates to breakout group logic if **breakout_groups = true**.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `training`, `large_meeting`, `remote_attendees`, and `breakout_groups`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups = true | provides: breakout group device states]
2. When **training = true**, **large_meeting = true**, and **remote_attendees = true**:
   - Ensure devices **a** and **b** are **on**
   - Ensure device **f** is **off**
3. Devices **d** and **e** remain **on** unless overridden by other rules.

## Verification
- Devices **a** and **b** must be on.
- Device **f** must be off.
- Devices **d** and **e** must remain on.
- Breakout group device states are validated through the reuse reference.

## Constraints / Guardrails
- This rule applies **only** when **training**, **large_meeting**, and **remote_attendees** are all true.
- Breakout group configuration is handled via reuse reference when applicable.
- No conflicts expected between this rule and breakout group logic.

## Output
- Final on-list containing **a**, **b**, and **d**, **e** (if not overridden), with **f** off.
