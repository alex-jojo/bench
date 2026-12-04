---
name: multi-select-mr03-r07
description: |
  Provisional Skill
---

### Provisional Skill

**When presentation is true and training is true, devices a, b, and c must be turned on, and all other devices (d, e, f, y) must be off.**

#### Observations from Trajectory R07:
- **Booking attributes**: `presentation: true`, `training: true`, `breakout_groups: false`.
- **Initial state**: Devices `d`, `e`, and `f` were on.
- **User actions**: 
  - Turned on `a`, `b`, `c` (earned rewards).
  - Turned off `f` (earned a reward).
  - Turned on `y` (no reward).
- **Final state**: Devices `a`, `b`, `c`, `d`, `e`, and `y` were on. Task failed (`task_success: false`).

#### Evidence for Inclusion:
- **Devices a, b, c**: Activated and rewarded, aligning with the presence of `presentation: true` and `training: true`.
- **Device f**: Turned off (rewarded), consistent with `breakout_groups: false` (no breakout needs).
- **Device y**: Turned on but not rewarded, suggesting it is not required under these conditions.

#### Evidence for Exclusion:
- **Devices d, e**: Left on in the final state despite being part of the initial on-list. Their presence in the final state likely caused the task failure, as they were not rewarded or required by the policy.
- **Device y**: Explicitly not rewarded, indicating it is not required for this setup.

#### Unresolved Alternatives:
- **Devices d and e**: Their status (required/optional) is unresolved. While the initial state included them, the task failure implies they were not part of the correct target state. Further data would be needed to confirm if they are ever required under other conditions (e.g., `large_meeting: true`).

#### Applicability:
This rule applies to scenarios where `presentation: true` and `training: true` are both active. It does not address `large_meeting` or `remote_attendees` directly, which may influence other device requirements in different contexts.
