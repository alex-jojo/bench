name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.

# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. **Large Meeting**: If large_meeting is true, turn on devices 'd' and 'e'; turn off devices 'x' and 'y'.
2. **Training**: If training is true, turn on devices 'a' and 'b'; turn off devices 'x' and 'y'.
3. **Breakout Groups**: If breakout_groups is true, turn on devices 'a' and 'b'; turn off devices 'd' and 'x'.
4. **Remote Attendees**: If remote_attendees is true, turn on devices 'd' and 'f'; turn off devices 'x' and 'y'.
5. **Presentation**: If presentation is true, turn on devices 'a', 'b', and 'c'; turn off devices 'x' and 'y'.
6. **Default**: For all other devices, leave them in their initial state unless explicitly required by an active attribute.

### Enforcement
- Only modify devices listed in the policy rules.
- Verify all active attributes before finalizing device states.
- If multiple attributes apply, prioritize rules based on attribute priority: large_meeting > training > breakout_groups > remote_attendees > presentation.