

**Skill: Determine Required Devices Based on Meeting Attributes**

**Rules:**
1. **Main Lighting (a):** Always enable if `large_meeting` is true.
2. **Door Sign (b):** Always enable.
3. **Video Conferencing Terminal (d):** Enable if `remote_attendees` is true.
4. **Lectern Amplification (e):** Enable if `training` is true.
5. **Projector (c):** Enable if `presentation` is true.
6. **Shared Whiteboard Link (f):** Enable if `breakout_groups` is true **and** `training` is true (with exceptions in some cases).

**Applicability:**
- **Large Meeting:** Always enable `a` (Main Lighting).
- **Remote Attendees:** Enable `d` (Video Conferencing Terminal).
- **Training:** Enable `e` (Lectern Amplification).
- **Presentation:** Enable `c` (Projector).
- **Breakout Groups & Training:** Enable `f` (Shared Whiteboard Link) if applicable (e.g., R17), though exceptions exist (e.g., R04).

**Unresolved Cases:**
- **Breakout Groups:** `f` (Shared Whiteboard Link) is not consistently required. In R04 (breakout groups, no training), `f` is not enabled, but the outcome was successful. This suggests `f` may not be universally required unless explicitly needed for training or presentation.

**Example Application:**
For a meeting with `large_meeting`, `remote_attendees`, `training`, and `presentation`, enable: `a`, `b`, `d`, `e`, `c`. If `breakout_groups` is also true, consider enabling `f` if training is active. 

**Outcome:** The skill combines consistent rules (a, b, d, e, c) with conditional exceptions for `f` based on training and breakout groups.