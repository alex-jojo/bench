---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence. All devices start off. Enable one device at a time. The on-list shows every enabled ID. Repeating an ID or sending an invalid call consumes a turn and leaves the list unchanged. Confirm when the on-list contains exactly the required devices. Missing or extra devices cause failure.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device conditions

## Required devices
- **Main lighting (a)** is always required. (Confirmed in MR05/R02, R05, R07, R14, R15, R17, R19)
- **Door occupancy sign (b)** is required for in-person attendance (remote_attendees=false). (Confirmed in MR05/R02, R05, R07, R14, R15, R17, R19)
- **Video conferencing terminal (d)** is required if remote_attendees is true. (Confirmed in MR05/R05, R07, R12, R15, R17, R18)
- **Projector (c)** is required if presentation is true or training is true. (Confirmed in MR05/R02, R04, R07, R08, R12, R17, R20)
- **Lectern amplification (e)** is required if both presentation and training are true. (Confirmed in MR05/R08, R16, R17, R20)
- **Shared whiteboard link (f)** is required if breakout_groups and training are both true. (Confirmed in MR05/R17, R20)

## Excluded devices
- **Background music (x)** and **decorative lights (y)** are excluded unless explicitly required by additional attributes not observed in successful traces. (MR05/R01, R11, R12, R18)

## Overlapping conditions
- **Main lighting (a)** and **door occupancy sign (b)** are required whenever any other device is enabled. (MR05/R07, R08, R17)
- **Shared whiteboard link (f)** is required only for training sessions with breakout groups. (MR05/R17, R20)

# Conflict resolutions
- **MR05/R01** contradicts claims that main lighting (a) is always required, but the reward for enabling 'a' confirms its necessity. (Key observation: MR05/R01)
- **MR05/R16** confirms that lectern amplification (e) is unnecessary when training is true but presentation is false. (Key observation: MR05/R16)
- **MR05/R18** shows that video conferencing terminal (d) is not required when remote_attendees is false. (Key observation: MR05/R18)

# Implementation
1. Enable **a** (Main lighting) first as it is always required.
2. Enable **b** (Door occupancy sign) if remote_attendees is false.
3. Enable **d** (Video conferencing terminal) if remote_attendees is true.
4. Enable **c** (Projector) if presentation or training is true.
5. Enable **e** (Lectern amplification) if both presentation and training are true.
6. Enable **f** (Shared whiteboard link) if breakout_groups and training are both true.

