---
name: multi-select-mr09-r16
description: |
  Skill: Room Setup Based on Booking Attributes with Device X Management (delegates device-x-off-breakout-groups)
---

### Skill: Room Setup Based on Booking Attributes with Device X Management (delegates device-x-off-breakout-groups)

**Supported Rules:**
- **Device 'a'** is required **if** `presentation` is true.  
  - **Evidence**: In R16, `presentation` is true, and device 'a' was turned on (step 1), contributing to task success.  
- **Device 'b'** is required **if** `remote_attendees` is true.  
  - **Evidence**: In R16, `remote_attendees` is true, and device 'b' was turned on (step 2), contributing to task success.  
- **Device 'd'** is required **if** `large_meeting` is false.  
  - **Evidence**: In R16, `large_meeting` is false, and device 'd' remained on (initially on and not turned off), aligning with the final on-list.  
- **Device 'c'** is required **if** both `training` is false **and** `breakout_groups` is false.  
  - **Evidence**: In R16, `training` and `breakout_groups` are false, and device 'c' was turned on (step 3), contributing to task success.  

**Workflow**  
1. Check if `presentation` is true. If yes, turn on device 'a'.  
2. Check if `remote_attendees` is true. If yes, turn on device 'b'.  
3. Check if `large_meeting` is false. If yes, ensure device 'd' remains on.  
4. Check if `training` is false **and** `breakout_groups` is false. If yes, turn on device 'c'.  
5. [reuse skill: device-x-off-breakout-groups | when: `breakout_groups` is true | provides: Ensures device x is off]  
   - If `breakout_groups` is true, invoke the `device-x-off-breakout-groups` skill to turn off device x.  

**Verification**  
- Confirm device 'a' is on when `presentation` is true.  
- Confirm device 'b' is on when `remote_attendees` is true.  
- Confirm device 'd' is on when `large_meeting` is false.  
- Confirm device 'c' is on when `training` and `breakout_groups` are both false.  
- Confirm device x is off when `breakout_groups` is true via delegated skill.  

**Constraints / Guardrails**  
- Device 'c' is only required when both `training` and `breakout_groups` are false.  
- The `device-x-off-breakout-groups` skill is only applied when `breakout_groups` is explicitly true.  
- Assumes all referenced devices (a, b, c, d, x) are part of the device catalog.  

**Output**  
- Devices 'a', 'b', and 'd' are on based on their respective conditions.  
- Device 'c' is on only when `training` and `breakout_groups` are false.  
- Device x is off when `breakout_groups` is true (via delegated skill).
