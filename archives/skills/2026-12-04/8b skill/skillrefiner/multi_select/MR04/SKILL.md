name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence and evaluate device requirements based on up to two attribute combinations.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. If training is true, require devices 'b' and 'd' to be on; if breakout_groups is true, require device 'f' to be on and device 'y' to be off.
2. If remote_attendees is true, turn on devices a and b; if large_meeting is true, turn on device d; if breakout_groups is true, turn on devices e and f and turn off device c.
3. When large_meeting=true, require devices 'a' and 'e' to be on, and devices 'd' and 'x' to be off.
4. Always prioritize devices a and b as always-on, and maintain default states for devices c and y unless overridden by attributes.

### Guardrail
Explicitly check all attribute combinations (up to two) for device requirements, not relying on single-attribute analysis.