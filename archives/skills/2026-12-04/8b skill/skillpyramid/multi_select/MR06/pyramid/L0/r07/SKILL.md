---
name: multi-select-mr06-r07
description: |
  Skill: Device Configuration for Large Training Meetings
---

### Skill: Device Configuration for Large Training Meetings

**Supported Rules:**  
1. **Large Meeting Requirement:** When `large_meeting` is true, devices `a`, `b`, `c`, and `e` must be on.  
   - *Evidence:* The trajectory turned on `a`, `b`, `c`, and left `e` on (initially on, then not toggled off). These devices were critical for the final state, though the task failed.  
   - *Exclusion:* Device `d` was initially on but turned off, suggesting it may not be required for this configuration.  

2. **Training Requirement:** When `training` is true, device `y` must be on.  
   - *Evidence:* The trajectory turned on `y`, but this step earned no reward, indicating ambiguity. The task failure may relate to `y` being incorrectly added or not required.  

**Unresolved Alternatives:**  
- **Device `y`:** The step to turn it on yielded no reward, but it could be required for training. Alternatively, it might be unnecessary or incorrectly included.  
- **Device `d`:** Initially on but turned off, but its necessity is unconfirmed. The policy may or may not require it for large meetings.  

**Caveats:**  
- A single episode cannot confirm "always" or "never" rules.  
- The failure could stem from `y` being misconfigured or other untested dependencies.  

**Trajectory Reference:** R07 (steps 1–7, final `on` list: `a`, `b`, `c`, `e`, `y`).
