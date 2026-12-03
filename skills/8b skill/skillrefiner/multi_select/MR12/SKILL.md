name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.

# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device Configuration Rules
1. **Breakout Groups Priority**: If breakout_groups is true, set devices a, b, f to on; devices d, e, c, y to off (overrides other rules).
2. **Attribute Combinations**: 
   - If (presentation AND remote_attendees) is true, require devices a/b on; f/x/y off.
   - If large_meeting is true, require device d on; e/c/y off.
   - If training is true, require device y on; f/x/c off.
3. **Presentation Specific**: If presentation is true, devices a/b/c must be on; f/x/y off.
4. **Guardrail**: Only toggle devices explicitly listed in rules (a, b, c, d, e, f, x, y). Do not adjust other devices.

### Execution
Set switches one at a time, verify on-list updates. Call ready() only when all required devices match target states.