---
name: multi-select-mr11-r04
description: |
  Room setup with breakout group delegation and training correlation
---

# Room Setup with Breakout Group Delegation

## Purpose
Configure room devices for breakout groups and correlate training status with specific device states

## When to Use
Triggered when booking includes breakout groups (breakout_groups = true) or training (training = true)

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: breakout_groups, training, large_meeting, remote_attendees

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups = true | provides: configure devices for breakout groups]
2. If training = true:
   - Ensure devices a and b are on (may require additional verification)
3. If large_meeting = true:
   - Verify devices a, b, and f remain on (may require additional checks)
4. Confirm no conflicts with remote_attendees attribute

## Verification
- Breakout group devices (a, b, f) must be on and d, x, y off (handled by shared skill)
- Training correlation: a and b must be on when training = true
- Large meeting: a, b, f must remain on if large_meeting = true

## Constraints / Guardrails
- Breakout group configuration is strictly delegated to shared skill
- Training correlation checks may require additional validation beyond shared skill
- Large meeting verification may need to override other attributes

## Output
- Final on-list containing a, b, f (from shared skill) with additional verification for training/large_meeting states
