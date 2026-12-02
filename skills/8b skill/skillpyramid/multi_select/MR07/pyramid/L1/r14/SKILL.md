---
name: multi-select-mr07-r14
description: |
  Skill: Device Configuration Based on Booking Attributes with Shared Breakout Group Handling
---

### Skill: Device Configuration Based on Booking Attributes with Shared Breakout Group Handling

**Supported Rules:**  
1. **Remote Attendees (true):** Turn on devices `e` and `f` (video conferencing tools).  
2. **Breakout Groups (true):** [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures a and b are on]  
3. **Presentation (true):** Ensure devices `a` and `d` (projector/display) are on.  
4. **Large Meeting (true):** Confirm all required devices for remote attendees, breakout groups, and presentations are active.  

**Applicability:**  
- The trajectory confirms that turning on `e`, `f`, and `c` (rewarded) aligns with the attributes.  
- Device `y` was initially on but was turned off (rewarded), suggesting it was incorrect for the target state.  

**Unresolved Cases:**  
- The final task failure indicates a discrepancy between the adjusted state (`a`, `c`, `d`, `e`, `f`) and the target. This could stem from:  
  - An untested possibility: A missing device (e.g., `b`, `g`) required for the large meeting.  
  - Evidence rules out: The current steps addressed all explicitly mentioned devices, but the policy might require additional devices not in the catalog.  

**Citation:**  
- Trajectory `R14` shows rewards for correcting `e`, `f`, and `y`, but the final state failed, implying unaccounted requirements.  
- The policy’s reliance on attributes (e.g., `large_meeting` and `breakout_groups`) may not fully map to the catalog, leaving unresolved alternatives.
