---
name: device-configuration-booking-attributes
description: |
  Configures room devices based on booking attributes like training, breakout_groups, and remote_attendees.
---

### Device Configuration Based on Booking Attributes

**Purpose**  
Enforces device states according to booking attributes (e.g., `training`, `breakout_groups`, `remote_attendees`, `presentation`, `large_meeting`). Ensures required devices are on and others are off based on attribute combinations.

**When to Use**  
- When booking attributes (`training`, `breakout_groups`, `remote_attendees`, `presentation`, `large_meeting`) are known.  
- When setting up the room for a meeting or training session.  

**Inputs / Expected Context**  
- Current room state (devices on/off).  
- Booking attributes: `training`, `breakout_groups`, `remote_attendees`, `presentation`, `large_meeting`.  

**Workflow**  
1. **Check Attributes**: Identify which attributes are true (e.g., `training: true`, `breakout_groups: true`).  
2. **Apply Rules**:  
   - **Training (true)**: Turn on `a`, `c`.  
   - **Breakout Groups (true)**: Turn on `b`, `d`.  
   - **Remote Attendees (true)**: Turn on `a`, `d`, `f`.  
   - **Presentation (true)**: Turn on `x`, `b`.  
   - **Large Meeting (true)**: Turn on `a`, `b`, `f`.  
   - **Breakout Groups (true)**: Turn off `f`, `y`.  
   - **Remote Attendees (true)**: Turn off `f`, `x`.  
   - **Training (true)**: Turn off `f`, `x`.  
   - **Presentation (true)**: Turn off `f`, `x`.  
   - **Large Meeting (true)**: Turn off `d`, `y`.  
3. **Final Check**: Ensure all required devices are on and others are off. Call `ready()` when complete.  

**Verification**  
- Confirm all required devices are on (e.g., `a`, `b`, `c`, `d`, `f`, `x`, `y` based on attributes).  
- Ensure non-required devices are off (e.g., `d`, `y` when `breakout_groups` is false).  

**Constraints / Guardrails**  
- Only applies to the five specified attributes.  
- Assumes no conflicting attribute combinations (e.g., `training` and `presentation` together).  
- Does not handle unlisted attributes or device interactions.  

**Output**  
- Final device state matching the booking attributes.  
- `ready()` called when all required devices are on and others are off.
