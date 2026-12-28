---
name: multi-select-mr11-r19
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Main lighting (a)** is required for `large_meeting` (true) and `training` (true).  
- **Projector (c)** is required for `training` (true).  
- **Video conferencing terminal (d)** is required for `remote_attendees` (true) and `training` (true).  

**Evidence for Inclusion:**  
- `large_meeting` (true) and `training` (true) necessitate `a` (main lighting) and `c` (projector).  
- `remote_attendees` (true) and `training` (true) necessitate `d` (video conferencing terminal).  

**Evidence for Exclusion:**  
- `door occupancy sign (b)` and `decorative lights (y)` are not required by any combination of the five attributes.  
- `lectern amplification (e)` is not required, as `presentation` is false and `training` does not explicitly mandate it.  

**Unresolved Alternatives:**  
- **Decorative lights (y)** may be required in some contexts, but the evidence does not confirm this.  
- **Lectern amplification (e)** could be needed for training, but its necessity is not definitively supported by the given attributes.  

**Final On-List:**  
The correct devices are `a`, `c`, and `d`. The trajectory included unnecessary devices (`b`, `e`, `y`), leading to a failed task.

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

## Verification
<how to confirm progress or completion>

## Constraints / Guardrails
<limits, failure modes, and unsupported assumptions>

## Output
<expected result or capability provided>
