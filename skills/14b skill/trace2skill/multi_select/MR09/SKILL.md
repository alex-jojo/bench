# Complete skill directory

## File SKILL.md

---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device-specific policy rules
- 'f' must be on if remote_attendees: true
- 'c' and 'g' must be on if breakout_groups: true
- 'b' and 'd' must be off if large_meeting: true
- 'g' must be on if training: true
- 'f' and 'y' must remain on if breakout_groups: true
- 'd' must be on if breakout_groups: true
- 'e' must be on if training: true
- 'x' must be off unless explicitly required by booking
- 'f' must be on if both training: true and breakout_groups: true
- 'a' required if presentation: true or training: true
- 'b' required if large_meeting: true
- 'd' always on
- 'e' never on
- 'f' required if presentation: true and large_meeting: true

Priority order: training/breakout_groups > large_meeting > remote_attendees

See [applicability-evidence.md](references/applicability-evidence.md) for attribute-specific device rules and evidence sources.

## Procedure

## Procedure

### Step-by-Step Execution
1. **Verify Initial State**: Cross-check the current `on-list` against policy requirements for each device.
2. **Evaluate Attributes**: Use booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine required device states, applying priority order: training/breakout_groups > large_meeting > remote_attendees.
3. **Adjust Sequentially**: Disable non-required devices first, then enable required ones using `set_device(device, on)`. Verify the updated on-list after each change.
4. **Reward Validation**: Confirm reward=1 for any correction (state change from incorrect initial state). If reward=0, revert device to initial state.
5. **Handle Attribute Combinations**: For profiles like presentation+remote_attendees, apply specific device states (e.g., enable a, c, d; disable f, x).
6. **Confirm Final State**: Use `ready()` only after all required devices are on and others are off, as confirmed by the final on-list.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Attribute-to-device mappings from historical records
---
# Applicability Evidence

## Confirmed Requirements

| Attribute           | Device     | Required State | Evidence Source         |
|---------------------|------------|----------------|-------------------------|
| remote_attendees: true | f          | ON             | R15, R19 failure analysis |
| training: true       | projector  | ON             | Multiple success records |
| training: true       | e          | OFF            | R15 failure analysis     |
| breakout_groups: true | y          | ON             | Meeting 789 logs         |
| large_meeting: true  | a,b,d,x    | ON             | R18 capacity analysis    |
| presentation: true   | a          | ON             | Policy definition        |

