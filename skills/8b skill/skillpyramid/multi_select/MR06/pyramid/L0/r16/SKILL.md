---
name: multi-select-mr06-r16
description: |
  Skill: Training with Breakout Groups
---

### Skill: Training with Breakout Groups  
**Supported Rules:**  
- **Main lighting (a)** is required for all sessions (always on).  
- **Lectern amplification (e)** is required for training sessions (training = true).  
- **Shared whiteboard link (f)** is required when breakout groups are planned (breakout_groups = true).  

**Applicability:**  
This rule set applies to training sessions with no presentation, no remote attendees, and breakout groups. The devices **a, e, f** are enabled based on the attributes.  

**Unresolved Cases:**  
- The task failed despite enabling **a, e, f**, suggesting a possible missing device (e.g., **c** for breakout group visuals) or a policy discrepancy.  
- **Breakout groups** may require additional devices not explicitly listed in the catalog.  

**Evidence:**  
- Trajectory **R16** enabled **a, e, f** (rewarded for each), but the final task failed.  
- **Training = true** and **breakout_groups = true** directly justify **e** and **f**.  
- **Main lighting (a)** is always required per historical records (all training bookings start with all devices off, implying **a** is not always required but was enabled here).  

**Alternative Explanations:**  
- The failure might stem from an untested possibility (e.g., **c** or **d** required for breakout groups).  
- The policy may prioritize **f** over **e** in breakout scenarios, but this is unconfirmed.  

**Caveat:**  
A single instance cannot confirm or deny rules. Further testing is needed to resolve discrepancies.
