

**Skill: Determine Required Devices Based on Booking Attributes**

**Rules:**
1. **Always Enable**: `a` (Main lighting) and `b` (Door occupancy sign) are required in all cases.
2. **Presentation**: If `presentation` is true, enable `c` (Projector).
3. **Remote Attendees**: If `remote_attendees` is true, enable `d` (Video conferencing terminal).
4. **Large Meeting**: If `large_meeting` is true, enable `e` (Lectern amplification).
5. **Training or Breakout Groups**: If `training` is true or `breakout_groups` is true, enable `f` (Shared whiteboard link).

**Applicability:**
- **`a` and `b`** are always enabled.
- **`c`** is enabled when a presentation is planned.
- **`d`** is enabled when remote attendees are present.
- **`e`** is enabled when the group is large (regardless of other factors).
- **`f`** is enabled if the booking is a training session or involves breakout groups.

**Unresolved Cases:**
- **`e`** (Lectern amplification) is required for large meetings, but exceptions exist (e.g., R19, where a presentation is also planned). However, the policy prioritizes `e` for large groups, and the system may allow flexibility in such cases.

**Example:**
For a booking with `large_meeting`, `remote_attendees`, and `training`, the required devices are: `a`, `b`, `d`, `e`, `f`.

**Citation:**
- R01, R02, R03, R04, R07, R12, R14, R16, R19, R20 show consistent patterns for `a`, `b`, `c`, `d`, `e`, `f` based on attributes. R19 and R14 highlight exceptions where `e` is enabled or not, but the rules align with majority cases.