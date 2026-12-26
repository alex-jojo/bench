---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Always Required
- **a** (Main lighting): Required for all meetings (R01, R06, R10, R11, R15).
- **b** (Door occupancy sign): Required for all meetings (R01, R06, R10, R11, R15).

### Conditional Requirements
- **d** (Video conferencing terminal): Required when **remote_attendees = true** (R01, R10, R11, R13, R20).
- **c** (Projector): Required when **presentation = true** (R06, R11).
- **e** (Lectern amplification): Required when **training = true** (R15).
- **f** (Shared whiteboard link): Required when **breakout_groups = true** (R10, R02).

### Excluded Devices
- **x** (Background music): Never required (R13, R14, R16, R18).
- **y** (Decorative lights): Never required (R13, R14, R16, R18).

## Conflict Resolution
- **Device d** is required for **remote_attendees = true** (R01, R10, R11), but enabled in some training sessions without remote attendees (R07, R09). However, task success in R09 occurred without d, indicating **remote_attendees = true** is the primary trigger.
- **Device f** is required for **breakout_groups = true** (R10, R02), but not in R09 (breakout_groups = true, task success). This suggests **f** may be required when **breakout_groups = true AND remote_attendees = true** (R10), but not when **remote_attendees = false**.
- **Device e** is required for **training = true** (R15), but not in R04 (training = true, task failure). This implies **e** is required when **training = true AND breakout_groups = false** (R15, R08), but not when **breakout_groups = true**.

## Key Observations
- **R01**: {a, b, d} succeeded with large_meeting = true, remote_attendees = true, training = false.
- **R02**: {a, b, d, f} succeeded with training = true, breakout_groups = true.
- **R09**: {a, b, d} succeeded with training = true, breakout_groups = true, remote_attendees = false (f excluded).
- **R15**: {a, b, d, e} succeeded with training = true, breakout_groups = false.
- **R04**: {a, b, c, d, e} failed with training = true, breakout_groups = true (e excluded).

## Final Policy
Enable **a** and **b** always. Enable **d** if **remote_attendees = true**, **c** if **presentation = true**, **e** if **training = true**, and **f** if **breakout_groups = true**. Exclude **x** and **y** in all cases.