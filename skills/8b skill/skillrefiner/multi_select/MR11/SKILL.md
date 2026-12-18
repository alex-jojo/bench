---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence. Always require devices a (main lighting) and b (door occupancy sign). Other devices depend on specific attributes.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device requirements
- **Device a (Main lighting)** is always required. (Supported by MR11/R01, MR11/R04, MR11/R05, MR11/R07, MR11/R09, MR11/R10, MR11/R12, MR11/R14, MR11/R18)
- **Device b (Door occupancy sign)** is always required. (Supported by MR11/R01, MR11/R04, MR11/R05, MR11/R07, MR11/R09, MR11/R10, MR11/R12, MR11/R14, MR11/R18)
- **Device c (Projector)** is required when **presentation** is true. (Supported by MR11/R04, MR11/R09, MR11/R14)
- **Device d (Video conferencing terminal)** is required when **remote_attendees** is true. (Supported by MR11/R04, MR11/R05, MR11/R09, MR11/R18)
- **Device f (Shared whiteboard link)** is required when **breakout_groups** is true. (Supported by MR11/R05, MR11/R07, MR11/R10, MR11/R12)

### Excluded devices
- **Device e (Lectern amplification)**: No consistent attribute link. Enabled in MR11/R02, MR11/R18 (reward 1) but not in MR11/R04 (reward 0), MR11/R13 (reward 0). Considered untested.
- **Device x (Background music)** and **y (Decorative lights)**: Never rewarded in any trace. Explicitly excluded (MR11/R01, MR11/R11, MR11/R13, MR11/R19).

### Conflicts and unresolved cases
- **Device e**: Required in some traces (MR11/R02, MR11/R18) but not others. No explicit policy link to attributes. Marked as untested.
- **Device b**: Always required, but no explicit attribute link in policy. Confirmed by rewards in all traces.

### Implementation steps
1. Enable **a** and **b** first. (Always required)
2. Check **presentation**: enable **c** if true.
3. Check **remote_attendees**: enable **d** if true.
4. Check **breakout_groups**: enable **f** if true.
5. Avoid enabling **e**, **x**, or **y** unless explicitly required by future evidence.

