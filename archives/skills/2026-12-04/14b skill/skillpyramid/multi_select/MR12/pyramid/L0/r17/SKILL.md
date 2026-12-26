---
name: multi-select-mr12-r17
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
When **presentation**, **remote_attendees**, and **large_meeting** are all true, the required devices to turn on are **a, b, d**. This is evidenced by the trajectory **R17**, where these three attributes were true, and the devices **a, b, d** were explicitly set to on (initially off) to achieve a successful task.  

**Applicability:**  
This rule applies to bookings with the combination of **presentation = true**, **remote_attendees = true**, and **large_meeting = true**. It does not address the status of devices **c** and **e**, which were already on in the initial state but were not modified.  

**Unresolved Cases:**  
- **Devices c and e:** The initial state had **c** and **e** on, but their inclusion in the target state is untested. They may be part of a base setup (always on) or depend on other attributes (e.g., **training** or **breakout_groups**). This requires further evidence.  
- **Exclusion of other attributes:** The rule does not confirm whether **training** or **breakout_groups** influence device states, as they were false in this case.  

**Evidence Cited:**  
- Trajectory **R17** shows **a, b, d** were set to on (rewarded) when **presentation, remote_attendees, large_meeting** were true.  
- The initial on-list included **c, e**, but their status was unchanged, leaving their necessity unresolved.  

**Untested Possibility:**  
Devices **c** and **e** might be always-on components of the room’s infrastructure, but this cannot be confirmed without additional examples where they start off or are explicitly toggled.  

**Excluded Possibility:**  
The evidence does not rule out the need to turn **c** or **e** off in other scenarios (e.g., if **training** were true or **breakout_groups** were active).
