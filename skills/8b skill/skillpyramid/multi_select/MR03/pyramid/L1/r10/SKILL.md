---
name: multi-select-mr03-r10
description: |
  Skill: Device Configuration for Large Meetings with Breakout Groups and Presentations
---

### Skill: Device Configuration for Large Meetings with Breakout Groups and Presentations

**Supported Rules:**  
1. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting = true, breakout_groups = true, presentation = true | provides: attribute-driven device requirements]

**Excluded Device:**  
- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (confirmed by reward 0 for enabling it in this case).  

**Unresolved Alternative:**  
- **Background music (x)** was enabled but not explicitly tied to any attribute. Its inclusion may depend on contextual preferences (e.g., ambiance for large groups), but the evidence does not confirm its necessity.  

**Applicability:**  
This rule set applies to large meetings (`large_meeting = true`) with breakout groups (`breakout_groups = true`) and presentations (`presentation = true`). Devices like `d` (video conferencing) are excluded when `remote_attendees = false`.  

**Citations:**  
- Trajectory R10: Enabling `d` yielded reward 0, ruling it out for this configuration.  
- All required devices (c, f, e, b, a) were enabled with reward 1, confirming their necessity.  
- `x` was enabled but not labeled as required, preserving alternative explanations.
