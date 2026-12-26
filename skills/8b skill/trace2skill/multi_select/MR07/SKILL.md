---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a (Main lighting)**: Required when `presentation = true` or `(training = true AND large_meeting = true)`
- **b (Door occupancy sign)**: Required when `remote_attendees = true` or `(training = true AND breakout_groups = false)`
- **c (Projector)**: Required when `presentation = true` (regardless of other attributes)
- **d (Video conferencing terminal)**: Required when `remote_attendees = true`
- **e (Lectern amplification)**: Required when `training = true` and `breakout_groups = false`
- **f (Shared whiteboard link)**: Required when `training = true` or `breakout_groups = true`
- **x (Background music)**: Required only if `large_meeting = true` and `presentation = false`
- **y (Decorative lights)**: Required if `(presentation = true AND remote_attendees = true) OR (training = true AND large_meeting = true)`

### Policy Logic
Enable devices based on attribute combinations. Always verify `training`, `large_meeting`, `presentation`, `remote_attendees`, and `breakout_groups` before selecting devices.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Parse request attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Enable devices per applicability rules in this order: projector (c) → video conferencing terminal (d) → main lighting (a) → door occupancy sign (b) → lectern amplification (e) → shared whiteboard link (f)
3. Call `ready()` only after all required devices are enabled and the final on-list matches the expected configuration

### Success Patterns
- Training sessions require lectern amplification (rewarded step 1)
- Large meetings with remote attendees need video conferencing (rewarded step 2)
- Large meetings require door occupancy sign (rewarded step 3)
