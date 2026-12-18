---
name: device-requirements-small-in-person
description: |
  Skill: Device Requirements for Small In-Person Meetings Without Training or Presentation
---

### Skill: Device Requirements for Small In-Person Meetings Without Training or Presentation

**Purpose**  
Provides device setup for small in-person meetings without training or presentation, relying on foundational base devices.

**When to Use**  
For small in-person meetings with no training, no presentation, and no remote attendees. Breakout groups are not applicable in this scenario.

**Inputs / Expected Context**  
- A meeting booking with `small_meeting` and `no_training` attributes  
- No remote attendees (`remote_attendees` is false)  
- No presentation planned (`presentation` is false)  

**Workflow**  
1. [reuse skill: base-devices-setup | when: small in-person meeting | provides: base devices]  
2. Confirm the on-list contains only **Main lighting (a)** and **Door occupancy sign (b)**. No additional devices are required for this configuration.  

**Verification**  
- Ensure the on-list shows exactly **a** and **b**.  
- No rewards for enabling **c** (projector) or **e** (lectern amplification) indicate they are unnecessary.  

**Constraints / Guardrails**  
- **Main lighting (a)** and **Door occupancy sign (b)** are always required.  
- **Projector (c)** and **Lectern amplification (e)** are explicitly excluded based on zero rewards for their activation.  
- This setup does not support breakout groups or additional devices like **f** (shared whiteboard link) or **y** (decorative lights).  

**Output**  
The room is equipped with **Main lighting (a)** and **Door occupancy sign (b)**, with no additional devices enabled for small in-person meetings without training or presentation.
