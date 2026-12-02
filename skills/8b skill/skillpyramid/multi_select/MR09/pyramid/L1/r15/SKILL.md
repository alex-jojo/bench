---
name: multi-select-mr09-r15
description: |
  Provisional Skill: Device Configuration for Training with Remote Attendees and Breakout Groups
---

### Provisional Skill: Device Configuration for Training with Remote Attendees and Breakout Groups

**Supported Rules:**  
1. **Remote Attendees (remote_attendees = true):** Requires video conferencing devices (e.g., `f`, `x`) to be on.  
2. **Training (training = true):** Requires presentation or interactive devices (e.g., `a`, `b`) to be on.  
3. **Breakout Groups (breakout_groups = true):** May require additional devices (e.g., `d`) for group work.  

**Applicability:**  
- Devices `a` and `b` were turned on, aligning with training needs.  
- Devices `f` and `x` were initially on but were turned off, which may conflict with remote attendee requirements.  
- Device `d` remained on, possibly supporting breakout groups.  

**Unresolved Alternatives:**  
- **Device `f`/`x` necessity:** The policy may require these for remote attendees, but the failure could also stem from other untested factors (e.g., incorrect device mapping).  
- **Breakout group device `d`:** Its state was correct, but its role in the setup remains ambiguous.  

**Evidence:**  
- **Excluded:** Turning off `f` and `x` likely violated remote attendee requirements (reward 0 for those steps).  
- **Unconfirmed:** Whether `a` and `b` were necessary for training (no explicit policy violation).  

**Caveat:** This skill is provisional and applies to the given attributes. A single episode cannot confirm or deny broader rules.

[reuse skill: device-x-off-breakout-groups | when: breakout_groups = true | provides: ensures device x is off]

**Workflow**  
1. Check if `remote_attendees` is true. If yes, ensure devices `f` and `x` are on.  
2. Check if `training` is true. If yes, ensure devices `a` and `b` are on.  
3. Check if `breakout_groups` is true. If yes:  
   a. Ensure device `d` is on for group work.  
   b. [reuse skill: device-x-off-breakout-groups] to enforce device x is off.  
4. Verify all devices align with the final on-list.  

**Verification**  
- Confirm devices `a` and `b` are on for training.  
- Confirm devices `f` and `x` are on for remote attendees (unless overridden by breakout_groups).  
- Confirm device `d` is on for breakout groups.  
- Confirm device `x` is off when `breakout_groups` is true.  

**Constraints / Guardrails**  
- Only applies to the specified attributes (`remote_attendees`, `training`, `breakout_groups`).  
- Delegates device x management to `device-x-off-breakout-groups` when `breakout_groups` is true.  
- Assumes device catalog includes `a`, `b`, `d`, `f`, and `x`.  

**Output**  
- Devices `a` and `b` are on for training.  
- Devices `f` and `x` are on for remote attendees (unless `breakout_groups` overrides `x`).  
- Device `d` is on for breakout groups.  
- Device `x` is off when `breakout_groups` is true.
