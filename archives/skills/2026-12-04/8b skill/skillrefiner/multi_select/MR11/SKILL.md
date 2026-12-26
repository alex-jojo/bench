name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. **Large Meeting Requirements**: If large_meeting is true, devices a and b must be on. If presentation is true and large_meeting is true, device c must be on. If remote_attendees is true and large_meeting is true, device d must be on. If large_meeting is true, device e must be on.
2. **Training Requirements**: If training is true, device c must be on.
3. **Breakout Groups Requirements**: If breakout_groups is true, devices d and x must be off and device f must be on.
4. **Presentation Requirements**: If presentation is true, device a must be on.
5. **Remote Attendees Requirements**: If remote_attendees is true, device x must be off.

### Guardrails
- Verify all devices against policy rules before finalizing.
- Do not turn off devices unless explicitly required by policy rules or confirmed as incorrect in the initial state.
- Ensure all attribute combinations are validated before adjusting device states.

### Execution
Set devices one at a time, confirming each change. Call ready only when all required devices are on and others are off.