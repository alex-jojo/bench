---
name: multi-select-mr05-r06
description: |
  Device Configuration for Remote & Large Meetings with Breakout Group Handling
---

### Skill: Device Configuration for Remote & Large Meetings with Breakout Group Handling  
**Purpose**  
Configures devices for remote attendees and large meetings, delegating breakout group setup to a specialized skill.  

**When to Use**  
- When `remote_attendees = true` and `large_meeting = true`.  
- As a foundational step for bookings requiring both remote access and large-scale setups.  

**Inputs / Expected Context**  
- Booking attributes: `remote_attendees = true`, `large_meeting = true`.  
- Initial device states for all relevant hardware (e.g., projectors, audio/video devices).  

**Workflow**  
1. **Breakout Groups (true) → Reuse Breakout Group Configuration**  
   - [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
   - Ensures devices **a** and **b** are activated, and **d** and **x** are deactivated for breakout group readiness.  
2. **Remote Attendees (true) → Projector (device 'd') must be on.**  
   - Overrides default state for **d** if required by remote attendance, though this may conflict with breakout group settings.  
3. **Large Meeting (true) → Additional audio/video devices (e.g., 'x') may be required.**  
   - Activates supplementary devices if needed, though ambiguity persists due to conflicting policies.  
4. **Default Off for Unspecified Devices:**  
   - Ensures all devices not explicitly required by rules are powered off.  

**Verification**  
- Final `on` list must include **a** and **b** (from breakout groups), and any explicitly required devices for remote/large meetings.  
- Rewards are earned for toggling **a** (on), **b** (on), and any valid adjustments to **d** or **x** based on attribute priorities.  

**Constraints / Guardrails**  
- **No override** for device states already correct in the initial setup.  
- **Conflicts resolved** by prioritizing explicit attribute rules over default states.  
- Must be used in conjunction with `device-configuration-breakout-groups` for consistent breakout group handling.  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off** (unless overridden by remote/large meeting rules).  
- Ready to proceed with additional configuration for other attributes.
