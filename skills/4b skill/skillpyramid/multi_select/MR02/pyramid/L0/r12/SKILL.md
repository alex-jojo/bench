---
name: multi-select-mr02-r12
description: |
  Provisional Skill: Room Setup Policy
---

### Provisional Skill: Room Setup Policy  
**Supported Rules:**  
1. **Training (true)** → Devices `b` (on) and `c` (on) are required.  
2. **Presentation (true)** → Device `a` (on) is required.  
3. **Breakout Groups (false)** → Devices `f` and `y` (off) are not required.  
4. **Large Meeting (false)** → No large-scale equipment (e.g., `f`, `y`) is needed.  

**Evidence for Inclusion:**  
- Device `b` was turned on (reward 1) due to training being true.  
- Device `a` remained on, aligning with presentation being true.  
- Devices `f` and `y` were turned off, consistent with breakout groups and large meeting being false.  

**Evidence for Exclusion:**  
- Devices `f` and `y` were explicitly turned off, ruling out their necessity in this booking’s context.  

**Unresolved Alternative:**  
- Could device `c` be required by a combination of training and presentation (e.g., a microphone for training or a screen for presentation)? The trajectory does not confirm this, leaving it as an unresolved alternative.  

**Applicability:**  
- The policy applies to this booking’s attributes (training, presentation, breakout groups, large meeting) and results in devices `a`, `b`, `c` being on, while `f`, `y` are off.  

**Trajectory ID:** `R12`  
**Key Observations:**  
- Final on-list: `["a", "b", "c"]` (matches policy).  
- Devices `f`, `y` were turned off, consistent with breakout groups and large meeting being false.
