---
name: device-selection-training-presentation
description: |
  Selects devices for training sessions with presentation requirements, reusing base devices setup
---

### Device Selection for Training with Presentation

**Purpose**  
Configures essential devices for training sessions requiring presentations, building on foundational room setup capabilities.

**When to Use**  
For training sessions (`training = true`) that include presentations (`presentation = true`), after establishing base room readiness.

**Inputs / Expected Context**  
- Training session confirmed (`training = true`)  
- Presentation required (`presentation = true`)  
- Room readiness confirmed through base devices setup  

**Workflow**  
1. [reuse skill: base-devices-setup | when: training = true and presentation = true and base room readiness confirmed | provides: basic visibility and status]  
2. Enable **Projector (c)** for presentation display  
3. Enable **Lectern amplification (e)** for training audio support  
4. Check for breakout groups (`breakout_groups = true`) to determine additional requirements  

**Verification**  
Confirm:  
- Base devices (a, b) from base-devices-setup are enabled  
- Projector (c) and Lectern amplification (e) are active  
- No extraneous devices (f, x, y) are included  

**Constraints / Guardrails**  
- Relies on base-devices-setup for mandatory devices (a, b)  
- Excludes non-essential devices based on reward feedback  
- Requires explicit training and presentation flags  

**Output**  
Room configured with:  
- Main lighting (a)  
- Door occupancy sign (b)  
- Projector (c)  
- Lectern amplification (e)  
Ready for training presentations without extra peripherals
