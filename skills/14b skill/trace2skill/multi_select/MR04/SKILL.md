# Complete skill directory

## File SKILL.md

---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence and these rules:
- **Training=true**: Always enable a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), e (Lectern amplification)
- **Breakout_groups=true**: Enable f (Shared whiteboard link). If training=true, also enable d (Video conferencing terminal)
- **Large_meeting=true**: Enable a (Main lighting), b (Door occupancy sign). If presentation=true, also enable c (Projector)
- **Remote_attendees=true**: Enable d (Video conferencing terminal)
- **Presentation=true**: Enable c (Projector), e (Lectern amplification). If breakout_groups=true, also enable f (Shared whiteboard link)
- **Large_meeting=false**: Enable b (Door occupancy sign); exclude x (Background music), y (Decorative lights)
- **b (Door occupancy sign), x (Background music), y (Decorative lights)**: Never required unless explicitly stated in the request

See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed policy validation rules.

## Procedure

1. Check attributes in this priority: training, breakout_groups, large_meeting, remote_attendees, presentation
2. Enable devices per applicability rules:
   - Training=true: a, b, d, e
   - Breakout_groups=true: f (and d if training=true)
   - Large_meeting=true: a, b (and c if presentation=true)
   - Remote_attendees=true: d
   - Presentation=true: c, e (and f if breakout_groups=true)
   - Large_meeting=false: b (exclude x/y)
3. Verify no extra devices are enabled (e.g., x/y for small groups)
4. Confirm on-list matches required devices before calling ready()
5. Consult [references/applicability-evidence.md](references/applicability-evidence.md) for detailed policy validation


## File references/applicability-evidence.md

# Device Policy Evidence

**Key Rules**:
- Video conferencing (d) is strictly for `remote_attendees`
- Shared whiteboard (f) is for `breakout_groups` or training
- Projector (c) and lectern amplification (e) are for `presentation` or `training`
- Main lighting (a) is for `large_meeting` or `training`
- Door occupancy (b) is for `large_meeting` or `training` or `large_meeting=false`
- Background music (x), decorative lights (y): Never required

**Validation Logic**:
- Projector (c) requires both `presentation`=true and `breakout_groups`=true (R12 evidence)
- Shared whiteboard (f) requires `breakout_groups`=true (R12 reward)
- Main lighting (a) requires `large_meeting`=true or `training`=true
- Door occupancy (b) is required for `large_meeting`=true, `training`=true, or `large_meeting`=false
- Video conferencing (d) requires `remote_attendees`=true
- Lectern amplification (e) requires `training`=true
- Training sessions always require a, b, d, e
- Avoid enabling x/y unless explicitly stated in the request

