## Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
This venue uses one fixed setup policy. Decide whether each device should be on when the room is ready. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

#### Policy Rules
1. For each device, if any of the attributes (training, breakout_groups, presentation, remote_attendees, large_meeting) are true, the device should be on if it is required by at most two of these attributes.
2. Devices not covered by any of the five attributes should be off.
3. Always verify device states match the target configuration using ready() after all required changes.