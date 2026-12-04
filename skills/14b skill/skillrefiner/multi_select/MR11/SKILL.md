name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup
## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Setup Policy
### Device Requirements by Attribute
1. **Breakout Groups (breakout_groups=true)**:
   - Activate device 'f'
   - Deactivate devices 'd', 'x', 'e', and 'y'
   - If training=true, also deactivate devices 'e' and 'y'

2. **Training (training=true)**:
   - Activate devices 'b' and 'c'
   - If breakout_groups=true, override and deactivate 'e' and 'y'

3. **Presentation (presentation=true)**:
   - Activate devices 'a', 'b', 'c', and 'd'
   - Deactivate devices 'f' and 'x'
   - If large_meeting=true, activate device 'e'

4. **Remote Attendees (remote_attendees=false)**:
   - Deactivate devices 'd' and 'y'

5. **Large Meeting (large_meeting=true)**:
   - If presentation=true, activate device 'e'

## Guardrails
- Verify all devices against all attributes explicitly, even if initial observations suggest correctness
- When multiple attributes apply (e.g., training=true AND breakout_groups=true), prioritize explicit override rules (e.g., deactivate 'e' and 'y')
- Confirm every device in the catalog matches the policy before calling ready()