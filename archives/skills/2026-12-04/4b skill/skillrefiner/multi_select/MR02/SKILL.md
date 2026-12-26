## Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
This venue uses one fixed setup policy. Decide whether each device should be on when the room is ready. Each candidate may be always required, never required, or required according to at most two of the five attributes.

#### Explicit Device Rules
- training → ['a']
- breakout_groups → ['c', 'd', 'f']
- presentation → ['b']
- remote_attendees → ['d', 'e', 'f']
- large_meeting → ['d', 'y']

#### Guardrails
- If 'large_meeting' is true, device 'c' must be on.
- If 'training' is true, device 'e' must be on.
- Each device must be required by at most two of the five attributes.
- When multiple attributes are true, all mandated devices must be turned on.
- Only turn devices on if explicitly required by at least two attributes.
- All other devices must be off unless explicitly required by the policy.