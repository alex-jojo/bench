---
name: multi-select-mr07-r13
description: |
  Skill: Device Configuration Based on Booking Attributes with Reused Breakout Group Logic
---

### Skill: Device Configuration Based on Booking Attributes

**Rules:**  
1. **Training (true)** requires devices `e` (computer) and `c` (speaker) to be **on**.  
2. **Breakout Groups (true)** requires devices `b` (screen) and `f` (whiteboard) to be **on**.  
3. **Presentation (true)** requires device `a` (projector) to be **on**.  
4. **Remote Attendees (false)** requires device `y` (camera) to be **off**.  
5. **Large Meeting (false)** requires device `d` (light) to be **off**.  

**Applicability:**  
- The trajectory (R13) confirms these rules by aligning the final on-list (`a`, `b`, `c`, `e`, `f`) with the booking attributes. For example:  
  - `y` was initially on but turned off (per `remote_attendees: false`).  
  - `d` was initially on but turned off (per `large_meeting: false`).  
  - `e` and `c` were explicitly enabled (training).  
  - `b` and `f` were enabled (breakout groups).  
  - `a` remained on (presentation).  

**Unresolved Alternatives:**  
- **Device Mapping Ambiguity:** The catalog IDs (`a`, `b`, etc.) are not explicitly defined, so alternative mappings (e.g., `y` as a microphone) could exist. However, the observed actions (turning `y` off) align with the given rules.  
- **Policy Overlaps:** If multiple attributes (e.g., `training` and `breakout_groups`) influence the same device, the trajectory does not clarify priority.  

**Excluded Possibilities:**  
- The evidence rules out scenarios where `d` or `y` remain on when `large_meeting` or `remote_attendees` are false.  
- It also rules out leaving `a` off despite `presentation: true`, as the final on-list includes `a`.  

**Limitation:** This skill applies to the specific attributes and device mappings in R13. Other configurations (e.g., different attribute combinations) may require adjustments.

[reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups: true | provides: a and b on]

**Workflow**  
1. Check if `breakout_groups` is true.  
2. If true, reuse `enable-devices-a-b-for-breakout-groups` to ensure devices **a** and **b** are **on**.  
3. For `training: true`, explicitly turn on devices `e` (computer) and `c` (speaker).  
4. For `presentation: true`, ensure device `a` (projector) remains **on**.  
5. For `remote_attendees: false`, turn off device `y` (camera).  
6. For `large_meeting: false`, turn off device `d` (light).  
7. Leave all other devices unchanged unless specified by other rules.  

**Verification**  
- Confirm devices **a** and **b** are **on** via the shared skill.  
- Ensure devices `e` and `c` are **on** when `training: true`.  
- Confirm device `a` is **on** when `presentation: true`.  
- Verify device `y` is **off** when `remote_attendees: false`.  
- Confirm device `d` is **off** when `large_meeting: false`.  
- No other devices should be altered unless required by separate rules.  

**Constraints / Guardrails**  
- This rule is **narrower** than broader skills (e.g., r01, r03, r04) and does not override their additional requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  
- The shared skill `enable-devices-a-b-for-breakout-groups` must be available for reuse.  
- Device `f` (whiteboard) is managed separately in this skill.
