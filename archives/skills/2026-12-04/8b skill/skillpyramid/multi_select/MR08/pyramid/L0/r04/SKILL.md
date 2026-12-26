---
name: multi-select-mr08-r04
description: |
  Skill: Device Configuration for Training, Large Meeting, and Breakout Groups
---

### Skill: Device Configuration for Training, Large Meeting, and Breakout Groups

**Rules Supported by Evidence:**
- **When** `training`, `large_meeting`, and `breakout_groups` are **true**, the following devices must be **on**: `a`, `b`, `d`.  
- **When** `breakout_groups` is **true**, device `y` must be **off**.  
- Devices `e` and `f` are **left as initially on** (no explicit rule governs their state in this context).  

**Applicability:**  
This rule applies to the booking in **R04** (training: true, large_meeting: true, breakout_groups: true). The trajectory confirms that turning on `a`, `b`, and `d` (initially off) and turning off `y` (initially on) achieved success. Devices `e` and `f` remained on, aligning with their initial state.  

**Unresolved Alternatives:**  
- Could `e` and `f` be required by other attributes (e.g., `remote_attendees`)? The absence of remote attendees in this case rules out their necessity for that condition.  
- Could `y` be on if breakout groups use a different setup? The trajectory’s success with `y` off suggests this configuration is valid, but other setups (e.g., multiple projectors) are **not ruled out**.  

**Evidence Cited:**  
- Trajectory **R04** steps: Turning on `a`, `b`, `d` and off `y` resulted in a successful `ready()` call.  
- Initial state of `e` and `f` was `on`, and they remained `on` in the final state.  
- The policy’s fixed setup logic aligns with these actions, as no conflicting states were observed.  

**Limitations:**  
This rule is **not generalizable** to all scenarios. For example, if `remote_attendees` were true, additional devices might be required. This case only confirms the rule for the specific combination of `training`, `large_meeting`, and `breakout_groups`.
