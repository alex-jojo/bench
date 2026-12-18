---
name: multi-select-mr11-r01
description: |
  Skill: Device Configuration for Training Sessions with Large Groups and Presentations using attribute-based enablement
---

### Skill: Device Configuration for Training Sessions with Large Groups and Presentations

**Supported Rules**  
1. **Required Devices**:  
   - **Lectern amplification (e)**: Required for training sessions (training = true).  
   - **Projector (c)**: Mandatory for presentations (presentation = true).  

2. **Excluded Device**:  
   - **Background music (x)**: Not required for training sessions or large meetings. Enabling it in this case (reward = 0) indicates it is unnecessary here.  

**Unresolved Alternatives**  
- **Decorative lights (y)**: Not tested in this trajectory. Could be optional for ambiance, but no evidence supports its necessity.  
- **Shared whiteboard link (f)**: Not mentioned in the request; breakout_groups = false, so collaboration tools are irrelevant.  

**Evidence**  
- **Inclusion**: Devices `e` and `c` were rewarded (reward = 1) and align with the attributes (training, presentation).  
- **Exclusion**: Device `x` was enabled but earned no reward, confirming it is not required for this scenario.  
- **Failure Cause**: The inclusion of `x` (untested possibility) led to an incomplete on-list, resulting in task failure (task_success = false).  

**Applicability**  
This rule applies to training sessions with large groups and presentations. It does not apply to remote attendees or breakout groups. Alternative explanations (e.g., `y` or `f`) remain unresolved without further data.

## Workflow
[reuse skill: device-enablement-by-attribute | when: training = true | provides: lectern amplification (e)]
[reuse skill: device-enablement-by-attribute | when: presentation = true | provides: projector (c)]
[reuse skill: device-enablement-by-attribute | when: large_meeting = true | provides: main lighting (a), door occupancy sign (b)]

## Verification
- Confirm devices `e`, `c`, `a`, and `b` are enabled exactly when their corresponding attributes are true.  
- Ensure no extraneous devices (e.g., `x`) are activated.  

## Constraints / Guardrails
- Relies on `device-enablement-by-attribute` for device activation logic.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

## Output
- A list of enabled devices matching the required attribute conditions for training, presentation, and large_meeting.
