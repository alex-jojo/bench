---
name: multi-select-mr07-r18
description: |
  Configures devices for large meetings with breakout groups by reusing shared breakout group setup
---

### Skill: Device Configuration for Large Meetings with Breakout Groups

**Purpose**  
Configures devices for large meetings with breakout groups by reusing shared breakout group setup rules while handling additional requirements for large meetings.

**When to Use**  
This rule applies when `large_meeting` is true and `breakout_groups` is true. It reuses the shared breakout group setup for devices 'a' and 'b' and adds large-meeting-specific device configurations.

**Inputs / Expected Context**  
- The booking attributes `large_meeting` and `breakout_groups` must both be true.  
- The current room state may have devices in any initial state.

**Workflow**  
1. [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups is true | provides: ensures a and b are on]  
2. If `large_meeting` is true:  
   - Turn on device **d**  
   - Turn on device **f**  
3. Leave all other devices unchanged unless specified by other rules.  

**Verification**  
- Confirm devices **a** and **b** are on (via shared skill)  
- Confirm devices **d** and **f** are on when `large_meeting` is true  
- No other devices should be altered unless required by separate rules  

**Constraints / Guardrails**  
- This skill is narrower than broader skills (e.g., r01, r03, r04) and does not override their additional requirements  
- Does not handle device states for other attributes like `training` or `remote_attendees`  
- Assumes the shared skill correctly handles device 'a' and 'b' states  

**Output**  
- Devices **a** and **b** are guaranteed to be on when `breakout_groups` is true  
- Devices **d** and **f** are on when `large_meeting` is true
