---
name: multi-select-mr11-r10
description: |
  Skill: Device Requirements for Training with Breakout Groups and Presentations using shared device logic
---

### Skill: Device Requirements for Training with Breakout Groups and Presentations

**Supported Rules**  
1. **Training**, **breakout_groups**, and **presentation** attributes trigger device enablement via shared logic.  

**Unresolved Alternatives**  
- **Door occupancy sign (b)** was enabled in R10 but remains untested. Its inclusion depends on venue policies not specified in the task.  

**Excluded Possibilities**  
- **Background music (x)** and **decorative lights (y)** are not required, as the request did not mention ambiance-related needs.  

**Applicability**  
These rules apply when **training is true**, **breakout_groups is true**, and **presentation is true**. Device activation depends on the shared attribute-driven logic.  

**Citations**  
- Trajectory R10: Enabled `a`, `c`, `f`, and `b` for a training session with breakout groups and a presentation. The final `ready()` call succeeded, confirming these devices as required.  
- Policy: Devices are evaluated based on up to two attributes (e.g., `c` for `presentation` and `training`).  

**Limitations**  
A single example (R10) cannot establish universal rules. For instance, `b` (door occupancy sign) may or may not be required depending on venue policies not explicitly stated in the task.

[reuse skill: device-enablement-by-attribute | when: training, breakout_groups, presentation | provides: attribute-driven device activation]
