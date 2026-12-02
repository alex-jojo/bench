name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. **Breakout Groups Priority**: When breakout_groups is true:
   - Require device 'f' to be on
   - Require devices 'd' and 'x' to be off
   - Maintain devices 'a' and 'b' in on state unless explicitly overridden

2. **Training Requirements**: When training is true:
   - Ensure devices a, c, e are on
   - If breakout_groups is also true, prioritize breakout-specific overrides

3. **Large Meeting Requirements**: When large_meeting is true:
   - Require devices b (speakers) and c (monitors) to be on
   - If breakout_groups is true, ensure device b remains on

4. **Presentation Requirements**: When presentation is true:
   - Require devices a (projector) and e (audio) to be on

5. **Remote Attendees Requirements**: When remote_attendees is true:
   - Require device b (speakers) to be on
   - Ensure devices x and y are off

6. **Default Off State**: All devices not explicitly required by above rules must be off

### Guardrails
- Only modify devices with explicit policy requirements
- Verify all devices against policy rules after each adjustment
- Do not turn off devices initially on unless explicitly mandated by policy
- Resolve conflicts by prioritizing breakout_groups overrides over other attributes