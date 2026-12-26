---
name: multi-select-mr03-delegated
description: |
  Enable lighting, occupancy sign, and projector for training sessions with specific constraints
---

# Enable Lighting, Occupancy Sign, and Projector for Training Sessions

## Purpose
Enable Main lighting (a), Door occupancy sign (b), and Projector (c) for training sessions with presentations, in-person attendees, small groups, and no breakout groups.

## When to Use
When a training session has:
- `training` = true
- `presentation` = true
- `remote_attendees` = false
- `large_meeting` = false
- `breakout_groups` = false

## Inputs / Expected Context
- Task attributes: `training`, `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`
- No other context (e.g., room layout) is considered

## Workflow
1. Check if all conditions (`training`, `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`) are met
2. [reuse skill: enable-device-when-attribute | when: presentation=true | provides: enable projector (c)]
3. Enable Main lighting (a) and Door occupancy sign (b) directly based on the training session requirements

## Verification
- Confirm devices a, b, and c are enabled under the specified conditions
- Verify no other devices are enabled (d, e, f, x, y)

## Constraints / Guardrails
- This skill does not consider other attributes (e.g., `main lighting` needs) for device enablement
- Device enablement is strictly tied to the five listed attributes
- Cannot delegate Door occupancy sign (b) or Main lighting (a) to the shared skill due to conflicting conditions

## Output
A list containing devices a (Main lighting), b (Door occupancy sign), and c (Projector) enabled under the specified training session conditions
