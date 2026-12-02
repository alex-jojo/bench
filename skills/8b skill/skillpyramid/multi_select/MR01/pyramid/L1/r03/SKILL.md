---
name: multi-select-mr01-r03
description: |
  Device Setup Based on Booking Attributes with Reused Configuration Logic
---

### Provisional Skill: Device Setup Based on Booking Attributes

**Supported Rules:**  
- **Remote Attendees (true)**: Devices `a` and `b` must be **on**.  
- **Training (true)**: Device `d` must be **on**.  
- **Breakout Groups (true)**: Devices `a`, `b`, and `d` must be **on**.  
- **Large Meeting (false)**: Device `f` must remain **on** (initially on, not altered).  
- **Unrelated Devices**: Devices `e` and `y` (initially on) must be **off** due to training and breakout groups requiring minimal overlap.  

**Observations:**  
- The trajectory confirms that setting `a`, `b`, and `d` to **on** aligns with the policy for `remote_attendees`, `training`, and `breakout_groups`.  
- Turning `e` and `y` **off** (initially on) is consistent with excluding non-essential devices.  
- Device `f` remains **on** (unchanged), which matches the rule for `large_meeting = false`.  

**Unresolved Alternatives:**  
- **Device `c`**: Not addressed in the trajectory. Its state (on/off) could be critical but is not observed.  

**Evidence Exclusion:**  
- The task failure (task_success = false) does not definitively indicate an incorrect rule but suggests a potential oversight (e.g., `c` requiring adjustment).  

**Workflow:**  
1. [reuse skill: attribute-driven-device-configuration | when: booking attributes are defined | provides: attribute-driven device configuration]  
2. Explicitly turn devices `e` and `y` **off** (if initially on) to ensure minimal overlap with training and breakout groups.  
3. Verify device states match policy rules for active attributes.  

**Verification:**  
- Confirm devices `e` and `y` are **off** (if initially on).  
- Ensure all required devices are on, others are off.  

**Constraints / Guardrails:**  
- Relies on fixed venue policy for device state logic.  
- Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training).  
- Preserves task-specific logic for attribute combinations.  
- Explicitly handles device `e` and `y` deactivation not covered by the shared skill.
