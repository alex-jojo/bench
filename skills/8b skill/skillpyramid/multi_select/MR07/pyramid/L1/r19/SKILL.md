---
name: device-requirements-for-training-with-breakout-groups
description: |
  Skill for configuring devices in training sessions with breakout groups and large attendance, delegating attribute-to-device mappings to a shared skill
---

### Skill: Device Requirements for Training with Breakout Groups

**Supported Rules:**  
For a **training session** (`training = true`), **large group** (`large_meeting = true`), **no presentation** (`presentation = false`), and **breakout groups** (`breakout_groups = true`):  
- **Required devices**: Determined through [reuse skill: attribute-to-device-mappings | when: training=true, large_meeting=true, breakout_groups=true | provides: mapped device IDs]

**Evidence:**  
- The shared mapping skill identifies `f` (whiteboard link), `e` (lectern), `b` (door sign), and `a` (lighting) as required for these conditions.  
- Excluded devices like `d` (video conferencing) and `c` (projector) are explicitly ruled out by the shared mapping logic.  

**Applicability:**  
This rule applies **only to the specific conditions** in this instance. A single example cannot establish a universal "always/never" rule. Other scenarios (e.g., remote attendees, presentations) may require different configurations.  

**Cited Observations:**  
- Trajectory `R19`: Steps 2–5 enabled `f`, `e`, `b`, `a` with rewards, while `d` and `c` were rewarded 0.  
- Final `ready()` call failed due to extra devices (`d`, `c`), confirming their exclusion.
