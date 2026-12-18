---
name: multi-select-mr09-r07
description: |
  Training with Presentation and Breakout Groups Requires Specific Devices with Foundational Lighting Setup
---

### Skill: Training with Presentation and Breakout Groups Requires Specific Devices  
**Rules:**  
- **Always required:** `c` (Projector).  
- **Conditionally required:** `d` (Video conferencing terminal) **if** `training` and `presentation` are true, regardless of `remote_attendees` or `large_meeting`.  
- **Shared infrastructure:** `a` (Main lighting) and `b` (Door occupancy sign) are enabled via the `large-meeting-foundational-devices` skill when `large_meeting = true`.  

**Evidence:**  
- The trajectory enabled `a`, `b`, `c`, and `d` for a training session with `presentation` and `breakout_groups` true, resulting in a successful outcome.  
- `d` (Video conferencing terminal) was rewarded as a required device, despite `remote_attendees` being false.  
- `f` (Shared whiteboard link) was not enabled, but the outcome did not flag it as missing, leaving its necessity unresolved.  

**Exclusions:**  
- `x` (Background music) and `y` (Decorative lights) are explicitly excluded due to no mention of ambiance or entertainment in the request.  
- `e` (Lectern amplification) is not required here, as the trajectory did not enable it, and the outcome did not necessitate it.  

**Unresolved Alternatives:**  
- The role of `d` (Video conferencing terminal) in non-remote scenarios (e.g., for breakout groups) is untested.  
- Whether `f` (Shared whiteboard link) is mandatory for breakout groups remains undetermined.  

**Applicability:**  
This skill applies to training sessions with presentations and breakout groups, but not to other scenarios (e.g., regular meetings, large groups).

## Purpose
Provide devices for training sessions with presentations and breakout groups, leveraging foundational lighting infrastructure for large meetings.

## When to Use  
- When `training = true` and `presentation = true`  
- When `breakout_groups = true`  
- As a prerequisite for training sessions requiring `large_meeting = true` (via `large-meeting-foundational-devices`)

## Inputs / Expected Context  
- `training = true`  
- `presentation = true`  
- `breakout_groups = true`  
- `large_meeting = true` (triggers `large-meeting-foundational-devices` for lighting/sign infrastructure)

## Workflow  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **c** (Projector) for visual aids in training sessions.  
3. If `training` and `presentation` are true, enable **d** (Video conferencing terminal) for remote collaboration.  
4. Exclude `x`, `y`, and `e` as they are not required for this configuration.  

## Verification  
- Confirm `a` and `b` are enabled via `large-meeting-foundational-devices` when `large_meeting = true`.  
- Ensure `c` is enabled for projector support.  
- Validate `d` is enabled only when `training` and `presentation` are true.  
- No unnecessary devices should be included (validated by reward system in historical records).

## Constraints / Guardrails  
- Only applies to training sessions with `training = true`, `presentation = true`, and `breakout_groups = true`.  
- `large-meeting-foundational-devices` is used for lighting/sign infrastructure only when `large_meeting = true`.  
- Does not override or conflict with other attribute-specific rules (e.g., `remote_attendees = true` may require additional devices).  

## Output  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via `large-meeting-foundational-devices` when `large_meeting = true`.  
- `c` (Projector) enabled for training sessions.  
- `d` (Video conferencing terminal) enabled conditionally for presentations.
