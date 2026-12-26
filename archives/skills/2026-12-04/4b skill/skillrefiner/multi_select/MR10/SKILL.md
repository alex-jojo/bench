## Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Device states are determined by evaluating all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) against explicit mappings. Devices are:
- Always on if required by any attribute
- Always off if explicitly not required by any attribute
- Toggled only if directly linked to an attribute via policy rule

## Device mappings
- Device a: remote_attendees or presentation
- Device b: training and breakout_groups
- Device c: large_meeting and not breakout_groups
- Device d: large_meeting and breakout_groups
- Device x: remote_attendees and large_meeting
- Device y: presentation and remote_attendees

## Procedure
1. Evaluate all devices against attribute mappings
2. Turn on devices required by any attribute
3. Turn off devices explicitly not required by any attribute
4. Call ready() only when all required devices are on and all others are off