---
name: multi-select-mr06-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
For a training session with `large_meeting` and `breakout_groups`, the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)**.  

**Evidence:**  
- The trajectory enabled these four devices (`a`, `b`, `e`, `f`) and confirmed the room as ready (`ready()`), indicating they are required.  
- `large_meeting` (true) and `breakout_groups` (true) align with the need for lighting (a), occupancy management (b), amplification (e), and collaborative tools (f).  
- `training` (true) and `no presentation` (false) rule out the projector (c) and background music (x/y), which were not enabled.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b):** While enabled, its necessity is not explicitly tied to the facts. It could be a fixed policy requirement for training sessions, but no evidence directly links it to the attributes.  
- **Shared whiteboard link (f):** Breakout groups may require shared tools, but the policy does not explicitly state this. Alternative explanations (e.g., whiteboard for the entire training) are possible.  

**Rules Established:**  
- **Training + large_meeting + breakout_groups → a, b, e, f** (confirmed by trajectory and outcome).  
- **No presentation → no projector (c)** (trajectory did not enable c).  
- **No remote attendees → no video conferencing terminal (d)** (d was not enabled).  

**Untested Possibility:**  
The door occupancy sign (b) might be required for large meetings, but its inclusion is not definitively tied to the attributes provided. The trajectory assumes it is required, but alternative explanations (e.g., fixed policy) remain unresolved.
