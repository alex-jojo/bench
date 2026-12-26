---
name: multi-select-mr09-r03
description: |
  Provisional Skill for Instance R03 with video conferencing reuse
---

### Provisional Skill for Instance R03 with video conferencing reuse

**Supported Rules:**
- **Main lighting (a)** is required when `large_meeting` is true (observed in R03: reward=1 for enabling a).
- **Door occupancy sign (b)** is required when `large_meeting` is true (reward=1 for enabling b in R03).
- **Projector (c)** is required when `presentation` is true (reward=1 for enabling c in R03).
- **Shared whiteboard link (f)** is **not required** when `training` is false and `presentation` is true (reward=0 for enabling f in R03).

**Applicability:**
This rule applies to scenarios with:
- `large_meeting = true`
- `remote_attendees = false`
- `training = false`
- `presentation = true`
- `breakout_groups = false`

**Unresolved Alternatives:**
- The role of **background music (x)** or **decorative lights (y)** is not tested in this episode.
- Whether `door occupancy sign (b)` is strictly tied to `large_meeting` or other factors (e.g., safety protocols) remains unproven.

**Excluded Possibilities:**
- **Shared whiteboard link (f)** is ruled out when `training = false` (R03: reward=0 for f).

**Citations:**
- R03: `enable_device(c)` → reward=1 (confirms c).
- R03: `enable_device(b)` → reward=1 (confirms b).
- R03: `enable_device(a)` → reward=1 (confirms a).
- R03: `enable_device(f)` → reward=0 (excludes f).

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")` when `large_meeting` is true.
2. Enable device `b` (Door occupancy sign) using `enable_device("b")` when `large_meeting` is true.
3. Enable device `c` (Projector) using `enable_device("c")` when `presentation` is true.
4. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: video conferencing terminal (d) enabled]

## Verification
Confirm devices `a`, `b`, and `c` are enabled in the on-list when `large_meeting = true`, `presentation = true`, and `remote_attendees = false`. Device `d` is only enabled if `remote_attendees` is true (handled by the reused skill). No reward for enabling when `remote_attendees` is false.

## Constraints / Guardrails
- Only applicable when `remote_attendees` is explicitly false
- Does not apply to meetings with remote attendees
- Does not require additional devices beyond `a`, `b`, and `c`

## Output
Devices `a`, `b`, and `c` enabled in the room configuration, with video conferencing terminal (d) enabled if `remote_attendees` is true (handled by the reused skill).
