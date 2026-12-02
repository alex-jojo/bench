---
name: multi-select-mr01-r12
description: |
  Configures devices for training and presentation attributes using shared attribute-driven rules
---

### Skill: Training & Presentation Device Configuration
**Purpose**  
Adjust device states for bookings with `training` or `presentation` attributes using shared attribute-driven rules.

**When to Use**  
- When booking attributes include `training` or `presentation`  
- When conditional device states depend on these attributes  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `training`, `presentation`  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: training or presentation attributes | provides: attribute-driven device configuration]  
2. Explicitly ensure devices `a` and `c` are **on** (always-on devices).  

**Verification**  
- Confirm `f` and `y` are off when `training` is true.  
- Confirm `b` and `e` are on when `presentation` is true.  
- Validate `a` and `c` remain on throughout the process.  

**Constraints / Guardrails**  
- Relies on shared skill `attribute-driven-device-configuration` for core attribute-driven logic.  
- Explicitly enforces always-on devices outside shared rules.  
- Does not handle other attributes like `breakout_groups` or `remote_attendees`.  

**Output**  
- Updated device states compliant with `training` and `presentation` requirements.
