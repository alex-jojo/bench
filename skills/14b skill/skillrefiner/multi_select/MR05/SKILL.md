---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence to determine device requirements.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Devices

- **a (Main lighting)**: Always required regardless of other attributes. Confirmed in all positive episodes (e.g., MR05/R02, R04, R05, R08, R09, R15, R17) and supported by Cluster 1 and 100.
- **b (Door occupancy sign)**: Always required regardless of other attributes. Confirmed in all positive episodes (e.g., MR05/R02, R04, R05, R08, R09, R15, R17) and supported by Cluster 1. Contradictory evidence in MR05/R12 (task failure with b enabled) is resolved by noting that b was part of a valid configuration but other devices were missing.
- **c (Projector)**: Required if **presentation=true**. Confirmed in MR05/R02, R04, R05, R07, R08, R09, R15, R17 (Cluster 2, 0).
- **d (Video conferencing terminal)**: Required if **remote_attendees=true**. Confirmed in MR05/R05, R07, R08, R09, R15, R17 (Cluster 2, 0).
- **e (Lectern amplification)**: Required if **training=true**. Confirmed in MR05/R08, R14, R15, R17 (Cluster 0, 102). Excluded when training=false (e.g., MR05/R16).
- **f (Shared whiteboard link)**: Required if **breakout_groups=true**. Supported in MR05/R17 but contradicted in MR05/R16 (breakout_groups=true, f not required). Resolved as **untested** due to conflicting evidence.

### Excluded Devices

- **x (Background music)**: Never required. No reward in any episode where it was enabled (e.g., MR05/R01, R13).
- **y (Decorative lights)**: Never required. Not enabled in any successful episode.

### Unresolved Cases

- **b (Door occupancy sign)**: While always required in positive episodes, its inclusion in MR05/R12 (task failure) suggests potential dependencies on **large_meeting** or **breakout_groups**. However, no definitive rule is supported by evidence.
- **f (Shared whiteboard link)**: Required in MR05/R17 (breakout_groups=true, training=true) but not in MR05/R16 (breakout_groups=true, training=false). No conclusive condition derived.

## Action Rules

1. Enable **a** and **b** unconditionally.
2. Enable **c** if **presentation=true**.
3. Enable **d** if **remote_attendees=true**.
4. Enable **e** if **training=true**.
5. Do not enable **x** or **y**.
6. **f** is excluded unless further evidence confirms **breakout_groups=true** and **training=true**.

## Conflict Resolution

- **Overlapping conditions**: If **presentation=true** and **remote_attendees=true**, enable **c** and **d** (no conflict).
- **Training vs. non-training**: **e** is required for training sessions, excluded otherwise.
- **Breakout groups**: **f** is untested; no action taken unless explicitly confirmed.
