---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence to determine device requirements.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

- **Device a (Main lighting)** is always required regardless of other attributes.
- **Device b (Door occupancy sign)** is always required regardless of other attributes.
- **Device c (Projector)** is required when **presentation=true**.
- **Device d (Video conferencing terminal)** is required when **remote_attendees=true**.
- **Device e (Lectern amplification)** is required when **presentation=true** or **training=true**.
- **Device f (Shared whiteboard link)** is required when **breakout_groups=true**.
- **Devices x (Background music) and y (Decorative lights)** are never required unless explicitly stated in the request.

## Key Observations

- **Device a** is required in all observed episodes (R01, R02, R03, R04, R07, R08, R10, R11, R18, R20).
- **Device b** is required in all observed episodes (R01, R02, R03, R04, R07, R08, R10, R11, R18, R20), contradicting earlier cluster claims about remote_attendees dependency.
- **Device c** is consistently required when **presentation=true** (R01, R02, R03, R07, R20) and excluded otherwise (R04, R08, R11, R14, R16).
- **Device d** is required when **remote_attendees=true** (R01, R03, R07, R11, R20) and excluded otherwise (R02, R04, R08, R09, R13, R16, R19).
- **Device e** is required when **presentation=true** (R01, R02, R03, R07, R08, R13, R15) or **training=true** (R01, R03, R08, R11, R18), and excluded otherwise (R04, R09, R14, R16, R19).
- **Device f** is required when **breakout_groups=true** (R07, R10, R18) and excluded otherwise (R01, R02, R03, R04, R08, R11, R13, R14, R16, R19).
- **Devices x and y** are never required in any observed episode (R01-R20) and are explicitly excluded in negative cases (R05, R06, R09, R12, R13, R14, R15, R16, R17, R19).

## Conflicts Resolved

- **Device b** is required regardless of **remote_attendees** (contradicts Cluster 0 and 100, supported by R01-R20 data).
- **Device f** is required only when **breakout_groups=true** (contradicts Cluster 2, supported by R07, R10, R18 data).
- **Device e** is required when **presentation=true** or **training=true** (contradicts Cluster 3, supported by R01, R02, R03, R08, R11, R13, R15, R18 data).
