---
name: device-setup-for-training-and-breakout-groups
description: |
  Unified device configuration rules for training sessions and breakout groups, incorporating conditions for large meetings, remote attendees, and other attributes.
---

# Device Setup for Training and Breakout Groups

## Purpose
Configures room devices based on booking attributes, ensuring proper states for training sessions, breakout groups, and related scenarios.

## When to Use
- When `training` is true and/or `breakout_groups` is true.
- When `large_meeting` or `remote_attendees` are true, affecting device states.

## Inputs / Expected Context
- Booking attributes: `training`, `breakout_groups`, `large_meeting`, `remote_attendees`, and `presentation`.
- Initial device states from the booking observation.

## Workflow
1. **Training (training = true):**
   - Turn **a** and **c** on.
   - If `breakout_groups` is also true, turn **b**, **e**, and **f** on.
   - If `large_meeting` is true, ensure **e** and **f** remain on.
   - If `remote_attendees` is true, turn **y** off.

2. **Breakout Groups (breakout_groups = true):**
   - Turn **b**, **e**, and **f** on.
   - Turn **y** off (regardless of `remote_attendees`).
   - If `large_meeting` is true, ensure **e** and **f** remain on.

3. **Large Meetings (large_meeting = true):**
   - Ensure **e** and **f** are on.
   - If `remote_attendees` is true, turn **d** on and **x** on.
   - If `breakout_groups` is true, ensure **b**, **e**, and **f** are on.

4. **Remote Attendees (remote_attendees = true):**
   - Turn **y** off.
   - If `large_meeting` is true, turn **d** and **x** on.

5. **General Off States:**
   - Turn **d**, **f**, **x** off unless explicitly required by `large_meeting` or `remote_attendees`.

## Verification
- Confirm devices match the final on-list after applying all rules.
- Ensure no device is left in an incorrect state based on attribute combinations.

## Constraints / Guardrails
- This skill assumes `training` and `breakout_groups` are the primary drivers for device states.
- Conflicts between attributes (e.g., `large_meeting` overriding `breakout_groups`) are resolved by prioritizing explicit requirements.
- Untested combinations (e.g., `presentation` = true) are excluded unless evidence supports them.

## Output
- A finalized device state where all required devices are on, and all others are off, based on the booking attributes.
