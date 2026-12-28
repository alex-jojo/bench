---
name: multi-select-mr03-r20
description: |
  **Provisional Skill: Required Devices for Training with Remote Attendees and Large Group**
---

**Provisional Skill: Required Devices for Training with Remote Attendees and Large Group**  
The trajectory confirms that the following devices are required for the booking: **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, and **e (Lectern amplification)**.  

**Supported Rules:**  
1. **Training (true)** → Requires **c (Projector)** and **e (Lectern amplification)** for presentations.  
2. **Remote_attendees (true)** → Requires **d (Video conferencing terminal)**.  
3. **Large_meeting (true)** → Implies **b (Door occupancy sign)** is enabled (untested possibility, as the request does not explicitly mention it).  
4. **Presentation (true)** → Requires **c (Projector)** and **e (Lectern amplification)**.  

**Untested Possibility:**  
The **door occupancy sign (b)** is enabled in the successful trajectory, but the request does not explicitly mention it. This could be due to a fixed policy for large meetings, but no evidence in the request or facts directly links it to the attributes.  

**Evidence Rules Out:**  
- **Breakout_groups (false)** is not a factor here, as the room remains as one group.  
- **Large_meeting (true)** does not require **x (Background music)** or **y (Decorative lights)**, as they are not enabled.  

**Unresolved Alternatives:**  
- Whether **a (Main lighting)** is required for training sessions (not explicitly tied to attributes).  
- Whether **b (Door occupancy sign)** is universally required for large meetings (unconfirmed by the request).  

**Trajectory IDs:**  
- **R20** (successful outcome with on-list: ["a", "b", "c", "d", "e"]).  
- **Steps 1–6** confirm enabling devices and final readiness.
