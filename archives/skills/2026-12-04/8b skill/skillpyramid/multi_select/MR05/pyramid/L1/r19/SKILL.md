---
name: multi-select-mr05-r19
description: |
  Skill for configuring devices based on booking attributes with breakout group reuse
---

### Skill: Device Configuration Based on Booking Attributes with Breakout Group Reuse  
**Supported Rules:**  
1. **Breakout Groups (true):**  
   [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
   - *Evidence:* Devices `a` and `b` are activated, while `d` and `x` are deactivated, aligning with the shared configuration.  

2. **Training (true):** Turn on device **c** (training equipment) and **e** (additional training tools).  
   - *Evidence:* Device `c` was turned on (step 2, reward) and `e` was turned on (step 4, reward).  

3. **Large Meeting (true):** Turn off devices **f** and **y** (non-essential peripherals).  
   - *Evidence:* Devices `f` and `y` were initially on but turned off in steps 5 and 6, earning rewards.  

4. **Remote Attendees (false):** No action required for remote tools (e.g., `x` remains off).  

**Workflow**  
1. **Check breakout_groups attribute:**  
   [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
2. **Turn on device c** (if initially off) for training.  
3. **Turn on device e** (if initially off) for training.  
4. **Turn off devices f and y** (if initially on) for large meetings.  
5. **Confirm final states match the target configuration before calling `ready()`**.  

**Constraints / Guardrails**  
- **Dependent on breakout_groups:** Must first invoke `device-configuration-breakout-groups` when `breakout_groups = true`.  
- **No override:** Device states already correct in the initial setup remain unchanged.  
- **Attribute-specific rules:** Higher-level skills handle `training`, `presentation`, and `large_meeting` configurations.
