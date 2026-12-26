---
name: multi-select-mr09-r16
description: |
  Provisional Skill for Device Configuration with Reused Video Conferencing Setup
---

### Provisional Skill for Device Configuration

**Supported Rule:**  
When `training` is true, `remote_attendees` is true, and `breakout_groups` is true (with `presentation` false and `large_meeting` false), the required devices include:  
- **[reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: enables device d for remote connectivity]**  
- **f (Shared whiteboard link)** for breakout group collaboration.  

**Observations:**  
- In trajectory **R16**, enabling `d` and `f` contributed to a successful outcome.  
- The episode included `remote_attendees` (true) and `training` (true), aligning with the need for video conferencing and shared whiteboard tools.  

**Unresolved Alternatives:**  
- **a (Main lighting)** and **b (Door occupancy sign)** were enabled in this case but may be part of a general setup policy (e.g., always-on for visibility or occupancy tracking). Their inclusion here does not confirm a direct dependency on the observed attributes.  
- Other configurations (e.g., `large_meeting` true) might require different devices, but this example does not test such scenarios.  

**Excluded Possibilities:**  
- No evidence supports that `presentation` (false) or `breakout_groups` (true) alone would require devices beyond `d` and `f` in this context.  

**Limitations:**  
This rule applies only to the tested combination of attributes. A single example cannot confirm universal requirements. Alternative explanations (e.g., `a` and `b` being standard for all bookings) remain plausible.  

**Cited Trajectory:**  
- **R16**: Enabled `a`, `b`, `d`, `f` with `task_success` true.

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: enables device d for remote connectivity]
2. Enable device `f` (Shared whiteboard link) using `enable_device("f")` for breakout group collaboration

## Verification
Confirm device `d` is enabled via the reused skill and device `f` is enabled in the on-list when `remote_attendees` is true and `breakout_groups` is true

## Constraints / Guardrails
- Only applicable when `remote_attendees` is explicitly true and `breakout_groups` is true
- Does not apply to in-person only meetings or scenarios without breakout groups
- Does not require additional devices beyond `d` and `f` for this specific configuration

## Output
Video conferencing terminal (d) enabled via shared skill and shared whiteboard link (f) enabled for breakout group collaboration in training sessions with remote attendees
