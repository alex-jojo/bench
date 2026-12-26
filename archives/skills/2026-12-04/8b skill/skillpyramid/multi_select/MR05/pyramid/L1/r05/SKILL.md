---
name: multi-select-mr05-r05
description: |
  Skill for configuring devices in remote and breakout scenarios with shared breakout setup
---

### Skill: Device Configuration for Remote and Breakout Scenarios with Shared Breakout Setup  
**Rules:**  
- **Device 'd' must be on** when `remote_attendees` is true.  
- **Device 'f' must be on** when `breakout_groups` is true.  
- **Devices 'a' and 'b' are always on** regardless of attributes.  
- **Device 'c' is off** in this setup, suggesting it is not required for the current attributes.  

**Applicability:**  
These rules apply when `remote_attendees` and `breakout_groups` are both true (as in this instance). The evidence confirms that turning on `d` and `f` resolved discrepancies, while `a` and `b` remained on from the initial state.  

**Unresolved Alternatives:**  
- **Device 'c'’s role:** The initial state included 'c', but it was turned off. This could indicate it is not required here, but other scenarios might require it.  
- **Other attributes:** The policy allows for devices to depend on up to two attributes. Further evidence is needed to confirm if `large_meeting` affects additional devices.  

**Evidence:**  
- **Trajectory R05** shows `d` and `f` were added when `remote_attendees` and `breakout_groups` were true.  
- **Initial state** included 'a', 'b', and 'c', but 'c' was turned off, implying it is not required.  
- **Final on-list** (`a`, `b`, `d`, `f`) matches the target state for the given attributes.  

**Exclusion:**  
- The evidence rules out the need for 'c' in this setup.  
- No rule supports turning off 'a' or 'b' in this context.  

**Untested Possibility:**  
- Device 'c' might be required in scenarios where `training` is true, but this is not confirmed by the current data.

## Workflow
1. **Check breakout_groups:**  
   [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a and b on, d and x off]  
2. **Check remote_attendees:** If true, turn on device 'd'.  
3. **Check breakout_groups:** If true, turn on device 'f'.  
4. **Always ensure devices 'a' and 'b' are on** (no action needed if already on).  
5. **Turn off device 'c'** if it was initially on.  
6. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a** and **b**, and exclude **d** and **x** (if breakout_groups is true).  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), and **x** (off).  

**Constraints / Guardrails**  
- **No dependency** on other attributes (`training`, `presentation`, etc.) for the shared breakout setup.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).  

**Output**  
- Target device states: **a** and **b** are **on**, **d** and **x** are **off** (when breakout_groups is true).  
- Ready to proceed with additional configuration for other attributes.
