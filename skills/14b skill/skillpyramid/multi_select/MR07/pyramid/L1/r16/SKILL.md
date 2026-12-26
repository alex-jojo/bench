---
name: multi-select-mr07-r16
description: |
  Provisional Skill for Instance R16 with lighting reuse
---

### Provisional Skill for Instance R16

**Supported Rules:**
- **Door occupancy sign (b)** is required when `large_meeting = true`.
- **Projector (c)** is required when `presentation = true`.
- **Lectern amplification (e)** is required when `presentation = true`.

**Observations:**
- Enabled devices: `a, b, c, d, e, f` (final on-list).
- Task failed (`task_success = false`), indicating at least one incorrect device was enabled.
- Rewards: `c, b, a, e` earned points (1 each), suggesting these were correct. `d` (video conferencing) and `f` (shared whiteboard) likely caused failure due to being unnecessary for `remote_attendees = false` and no explicit need for collaboration.

**Unresolved Alternatives:**
- **Video conferencing terminal (d)**: Not required when `remote_attendees = false` (evidence rules this out).
- **Shared whiteboard link (f)**: No explicit attribute (e.g., breakout groups or training) justifies its inclusion here (untested possibility, but excluded by failure).

**Applicability:**
- This rule applies to scenarios with `large_meeting = true`, `presentation = true`, `remote_attendees = false`, `training = false`, and `breakout_groups = false`.
- **No absolute "always/never" claims** are made; this is based on this single example. Alternative explanations (e.g., `f` being required for a different attribute not observed here) remain possible.

**Workflow:**
1. [reuse skill: enable-main-lighting-on-room-ready | when: room is being configured | provides: main lighting enabled]
2. Enable device "b" (Door occupancy sign) using enable_device("b") when `large_meeting = true`
3. Enable device "c" (Projector) using enable_device("c") when `presentation = true`
4. Enable device "e" (Lectern amplification) using enable_device("e") when `presentation = true`
5. Confirm room readiness using ready()

**Constraints / Guardrails:**
- Delegates main lighting activation to `enable-main-lighting-on-room-ready` (cannot be modified or disabled during setup)
- Cannot be used to disable main lighting once enabled by the shared skill
- Only applicable during initial room setup, not for dynamic adjustments during meetings
