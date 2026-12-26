---
name: multi-select-mr05-r06
description: |
  Provisional Skill with Local Lighting/Occupancy Reuse
---

### Provisional Skill with Local Lighting/Occupancy Reuse

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in R06, enabled in step 3).
- **Lectern amplification (e)** is required when `training` is true (observed in R06, enabled in step 2).
- **Main lighting (a) and Door occupancy sign (b)** are automatically enabled when `large_meeting = true` via reuse of the shared lighting/occupancy skill.

**Applicability:**
- Devices are enabled based on specific attributes (`remote_attendees`, `training`) and the shared lighting/occupancy rule for large meetings.
- The failure in R06 suggests missing attribute-specific devices (e.g., `f` for collaboration), but the lighting/occupancy issue is resolved via reuse.

**Unresolved Cases:**
- **Untested Possibility:** Additional devices (e.g., `f` for training, `c` for presentations) may be required, but no evidence confirms this.
- **Evidence Rules Out:** Projector (`c`) is not required when `presentation` is false (as in R06).

[reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy setup]

## Purpose
Enable video conferencing, training amplification, and delegate core lighting/occupancy devices for large meetings based on attribute-specific rules.

## When to Use
Triggered when booking includes `remote_attendees`, `training`, or `large_meeting = true` attributes.

## Inputs / Expected Context
- Observation of `remote_attendees`, `training`, or `large_meeting = true` in initial request
- No explicit override for device requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings] when `large_meeting = true`
2. If `remote_attendees = true`, enable device `d` (Video conferencing terminal)
3. If `training = true`, enable device `e` (Lectern amplification)
4. Confirm all required devices are on the list before proceeding

## Verification
- Devices `d` and `e` must be present if their respective attributes are true
- Devices `a` and `b` must be present if `large_meeting = true` (verified via reuse reference)
- Task success depends on complete device set matching attribute requirements

## Constraints / Guardrails
- Only applies when specific attributes (`remote_attendees`, `training`, `large_meeting`) are true
- Does not consider other attributes (presentation, breakout_groups, etc.)
- Cannot be used as standalone solution for complex meetings with multiple requirements

## Output
Devices `d` (video terminal), `e` (amplification), and `a/b` (lighting/occupancy) enabled based on attribute conditions
