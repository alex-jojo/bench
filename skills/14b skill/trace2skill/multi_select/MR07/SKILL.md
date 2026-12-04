# Complete skill directory

## File SKILL.md

---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Apply these rules:
- **Presentation + Remote Attendance**: When presentation=true AND remote_attendees=true, activate devices a (projector), b (screen), d (auxiliary screen), and e (video conferencing). Deactivate x, y (large displays).
- **Breakout Groups**: When breakout_groups=true, activate d (auxiliary screen), e (group tools), f (whiteboard), and g (extra screens). Deactivate c (central display), x, y (large displays).
- **Training Mode**: When training=true, activate a (projector), c (screen), e (audio systems), and i (interactive whiteboard). Set lighting to dim.
- **Remote Attendance**: When remote_attendees=true, activate a (projector), c (screen), e (video conferencing). Deactivate x, y (non-essential large displays).
- **Large Meetings**: When large_meeting=true, activate b (sound system), d (auxiliary screen), f (lighting). Deactivate g, h (non-essential screens).
- **State Preservation**: Leave initial_on devices unchanged if they match target states (e.g., c, e).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

5. **Final Validation**: Confirm all required devices are on and others are off. Cross-reference with [applicability-evidence](references/applicability-evidence.md).### Step-by-Step Workflow
1. **Initial Compliance Check**: Compare the initial on-list with policy requirements. If matching, call `ready()` immediately.
2. **Attribute Evaluation**: Check booking attributes (presentation, remote_attendees, breakout_groups, training, large_meeting). Prioritize presentation > breakout_groups > large_meeting.
3. **Device Adjustments**: Adjust one device at a time using `set_device()`, ensuring each change aligns with booking attributes (e.g., activate d, e, f for breakout_groups; deactivate x, y for hybrid meetings).
4. **Verification**: After each change, verify the on-list matches expected states. For combined attributes (e.g., large_meeting + breakout_groups), ensure d, e, f are active and c, g are inactive.
5. **Final Validation**: Confirm all required devices are on and others are off. Cross-reference with applicability-evidence.md.
6. **Budget Allocation**: Use first 5-6 calls for adjustments, last for `ready()` confirmation.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed device configuration rules based on booking attributes.
---
# Applicability Evidence Examples

## Combined Attributes
- **Presentation + Remote Attendance**: Activate a, b, d, e; deactivate x, y
- **Breakout Groups**: Activate d, e, f, g; deactivate c, x, y
- **Training + Remote Attendance**: Activate a, c, e, i; deactivate x, y

## Priority Conflicts
If multiple attributes apply, prioritize:
1. Presentation requirements
2. Breakout group requirements
3. Large meeting requirements

## Validation
- **Initial State Check**: Compare initial_on list with policy requirements (e.g., R05 success pattern: deactivate c, g for breakout_groups)
- **Example**: In R04, device y was initially on but required off for breakout groups.

