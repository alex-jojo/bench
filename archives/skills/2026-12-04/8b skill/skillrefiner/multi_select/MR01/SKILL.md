name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

1. **Attribute-based enforcement**: For each of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups), apply explicit rules:
   - If breakout_groups is true: device 'a' must be on; devices 'd', 'x' must be off
   - If training is true: device 'a' must be on; devices 'f', 'y' must be off
   - If large_meeting is true: device 'b' must be on; devices 'f', 'x' must be off
   - If remote_attendees is true AND large_meeting is true: devices 'd', 'e', 'f' must be on
   - If presentation is true: device 'c' must be on

2. **State verification**: After applying rules, verify all devices against policy requirements. Power off any device not explicitly required by current attributes.

3. **Conflict resolution**: If multiple rules apply, prioritize device states based on attribute-specific guardrails. Confirm final state matches policy for all attribute combinations.

4. **Final check**: Call ready() only when all required devices are on and others are off. Ensure no device state conflicts with policy rules.