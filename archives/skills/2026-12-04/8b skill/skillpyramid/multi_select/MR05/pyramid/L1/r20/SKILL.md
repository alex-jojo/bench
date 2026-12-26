---
name: multi-select-mr05-r20
description: |
  Skill: Device Configuration for Training with Remote Attendees and Breakout Groups
---

### Skill: Device Configuration for Training with Remote Attendees and Breakout Groups

**Purpose**  
Configures devices for training sessions with remote attendees, prioritizing breakout group setup, and managing large meeting constraints.

**When to Use**  
- When `training: true` and `remote_attendees: true`, with `large_meeting: false`.  
- As a foundational step for breakout group configurations when `breakout_groups = true`.  

**Inputs / Expected Context**  
- Booking attributes: `training`, `remote_attendees`, `large_meeting`, and `breakout_groups`.  
- Initial device states for **a**, **b**, **c**, **d**, **e**, **x**, and **y** (may vary but must be corrected to target states).  

**Workflow**  
1. **Check breakout_groups:** If `breakout_groups = true`, call [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: configure a, b, d, x for breakout groups].  
2. **Activate training devices:** If `training = true`, turn on **a**, **c**, and **e**.  
3. **Handle remote attendees:** If `remote_attendees = true`, ensure **a** is on (may be redundant if breakout_groups was true).  
4. **Manage large meetings:** If `large_meeting = false`, turn off **x** (may be redundant if breakout_groups was true).  
5. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a**, **c**, **e** (for training), and **b** (if breakout_groups was true), while excluding **d** and **x** (if breakout_groups or large_meeting rules applied).  
- Reward points are earned for toggling **a**, **b**, **c**, **d**, **e**, and **x** as per their target states.  

**Constraints / Guardrails**  
- **Dependency on breakout_groups:** Must be used in conjunction with the breakout groups skill when `breakout_groups = true`.  
- **No override:** Device states already correct in the initial setup remain unchanged.  
- **Order of operations:** Breakout groups configuration must precede training and large_meeting rules to avoid conflicts.  

**Output**  
- Target device states:  
  - **a**, **b**, **c**, **e** are **on** (for training and breakout groups).  
  - **d** and **x** are **off** (for breakout groups and non-large meetings).  
- Ready to proceed with additional configuration for other attributes.
