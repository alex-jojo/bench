## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Devices are set based on attribute truth values. Explicit mappings:
- breakout_groups: [y] (turn off)
- training: [a, b] (turn on)
- large_meeting: [d, f] (turn on)
- presentation: [a, c, e] (turn on)
- remote_attendees: [d] (turn on)

Guardrails:
1. Never turn off devices required to be on by any attribute
2. Only turn on devices explicitly linked to attributes in the mappings
3. Resolve conflicts by prioritizing attributes listed in the mappings over inferred combinations