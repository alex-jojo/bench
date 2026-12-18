---
name: multi-select-mr01-r10
description: |
  Provisional Skill: Device Requirements for Training with Large Groups and Breakout Groups using Lectern Amplification
---

### Provisional Skill: Device Requirements for Training with Large Groups and Breakout Groups

**Supported Rules:**
- **Training sessions** (training = true) require **lectern amplification** (device `e`) to ensure audio clarity for instruction, delegated to the `lectern-amplification-for-training` skill.
- **Large meetings** (large_meeting = true) necessitate **door occupancy sign** (device `b`) to manage room access.
- **Breakout groups** (breakout_groups = true) do not explicitly require additional devices in this setup, as the trajectory succeeded without enabling `f` (Shared whiteboard link).

**Applicability:**
- This rule set applies when **training = true**, **large_meeting = true**, and **breakout_groups = true**, with **presentation = false** and **remote_attendees = false**.
- Devices `b` and the `lectern-amplification-for-training` skill are enabled based on the attributes of the request, aligning with the successful outcome in trajectory `R10`.

**Unresolved Alternatives:**
- The absence of `f` (Shared whiteboard link) in the final on-list does not definitively rule out its potential requirement for breakout groups. However, the task success without it suggests it may not be mandatory in this context.
- Other devices (e.g., `c`, `d`, `x`, `y`) are not enabled, leaving their necessity unresolved. The policy allows for device requirements based on up to two attributes, but this case does not test those combinations.

**Citations:**
- Trajectory `R10` confirms success with devices `b` and the `lectern-amplification-for-training` skill enabled, aligning with the attributes of a training session, large group, and breakout groups.

## Workflow
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]
Enable device `b` (Door occupancy sign) to manage room access.

## Verification
Confirm the `lectern-amplification-for-training` skill is active in the on-list before proceeding.

## Constraints / Guardrails
- Relies on the `lectern-amplification-for-training` skill for foundational audio support. Cannot be omitted if training is true.
- Other devices are enabled only when their respective attributes are true.
