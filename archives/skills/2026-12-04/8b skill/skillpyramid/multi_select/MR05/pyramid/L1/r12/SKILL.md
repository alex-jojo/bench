---
name: multi-select-mr05-r12
description: |
  Configures devices based on training and breakout group status, reusing breakout group device setup
---

### Skill:  
**When training is true, set device e to on. When breakout_groups is false, set devices f and y to off.**  

### Observations:  
- **Training** is true in this booking, and device **e** was turned on (rewarded), aligning with the requirement.  
- **Breakout_groups** is false, and devices **f** and **y** were explicitly turned off (rewarded), suggesting they are excluded when breakout groups are not needed.  
- **Presentation** is true, but device **y** was turned off, indicating no direct link between presentation and y in this policy.  

### Exclusions:  
- The evidence rules out a direct requirement for **y** when **presentation** is true, as it was turned off despite this attribute being true.  
- **Large_meeting** is false, but **f** was turned off, which may relate to breakout groups rather than meeting size.  

### Unresolved Alternatives:  
- The role of **a** and **c** (initially on and left unchanged) is untested; they may be always required or tied to other attributes not analyzed here.  
- **Device b** was turned on without explicit attribute linkage, leaving its rule unresolved.  

### Cited Evidence:  
- Trajectory **R12** shows **e** was turned on for training, **f** and **y** turned off for breakout_groups = false.  
- No other patterns emerge from this single example to generalize further.

[reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: breakout group device setup]
