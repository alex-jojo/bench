---
name: device-requirements-training-large-presentation
description: |
  Provisional Skill: Device Requirements for Training Sessions with Large Groups and Presentations
---

### Provisional Skill: Device Requirements for Training Sessions with Large Groups and Presentations

**Supported Rules:**  
For a training session (`training = true`) with a large group (`large_meeting = true`) and a presentation (`presentation = true`), the required devices are:  
- **Projector (c)**: Necessary for the presentation.  
- **Lectern amplification (e)**: Likely required for training sessions to ensure audio clarity.  

**Applicability:**  
These rules apply when `training = true`, `large_meeting = true`, `presentation = true`, and `remote_attendees = false`. The combination of these attributes triggers the need for the listed devices.  

**Unresolved Alternatives:**  
The trajectory failed to include a fourth device, possibly the **video conferencing terminal (d)** (though `remote_attendees = false` rules it out) or the **shared whiteboard link (f)** (not mentioned in the request). The evidence does not clarify which device was missing, leaving ambiguity about whether additional devices are required under this configuration.  

**Evidence Cited:**  
- `training = true` and `large_meeting = true` directly justify enabling `c`, `e`, and `b` (steps 1–3).  
- The failure (`task_success = false`) suggests an untested possibility that another device (e.g., `f`) might be required, but this is not confirmed by the observation.  
- The policy’s reliance on "at most two attributes" for device requirements means alternative configurations (e.g., `breakout_groups = true`) could alter the outcome, but this case does not involve such attributes.  

**Limitations:**  
This skill cannot establish an "always" rule, as the failure indicates potential gaps in the current logic. Further testing with varying attributes (e.g., `breakout_groups = true`) would resolve ambiguities.  

[reuse skill: base-devices-setup | when: training = true, large_meeting = true, presentation = true, remote_attendees = false | provides: main lighting and door occupancy sign]

## Workflow  
1. [reuse skill: base-devices-setup | when: training = true, large_meeting = true, presentation = true, remote_attendees = false | provides: main lighting and door occupancy sign]  
2. Enable **Projector (c)** to display the presentation.  
3. Enable **Lectern amplification (e)** to ensure audio clarity during training.  

## Verification  
Confirm **Main lighting (a)** and **Door occupancy sign (b)** are enabled via the reused skill, and **Projector (c)** and **Lectern amplification (e)** are enabled in the on-list before proceeding.  

## Constraints / Guardrails  
- The reused skill ensures **Main lighting (a)** and **Door occupancy sign (b)** are always enabled under the specified conditions.  
- No attribute dependencies (e.g., `breakout_groups`, `remote_attendees`) override the necessity of these base devices.  
- The skill assumes `remote_attendees = false` to exclude **Video conferencing terminal (d)**.  

## Output  
The room is equipped with **Main lighting (a)**, **Door occupancy sign (b)**, **Projector (c)**, and **Lectern amplification (e)**, ensuring visibility, access control, and presentation/audio support for large training sessions.
