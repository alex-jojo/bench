---
name: multi-select-mr11-r12
description: |
  **Provisional Skill: Setup for Training with Presentation**
---

**Provisional Skill: Setup for Training with Presentation**  
When **training** is true and **presentation** is true, the following devices must be on: **a**, **b**, and **c**. Devices **f** and **y** are not required under these conditions.  

**Evidence for Rules:**  
- **Supported Rule 1 (Always On):**  
  - **Devices a, b, c** are on in the final state (after steps).  
  - **Training** (true) and **presentation** (true) are active, aligning with the need for training and presentation equipment.  
  - **Remote_attendees** (false) and **large_meeting** (false) rule out remote or large-scale equipment (e.g., f, y).  
  - **Breakout_groups** (false) confirms no need for breakout room devices.  

- **Supported Rule 2 (Never On):**  
  - **Devices f and y** were initially on but explicitly turned off in steps.  
  - These devices are not required when **training** and **presentation** are true, as confirmed by the final on-list (a, b, c).  

**Unresolved Alternative:**  
- **Possibility:** Could **device y** be required for a different attribute (e.g., breakout groups)?  
  - **Evidence Rules Out:** **Breakout_groups** is false, and **large_meeting** is false, so no need for large or breakout-specific devices.  
  - **Alternative Explanation:** The initial on-list (a, c, f, y) may reflect a default setup, but the policy overrides it based on attributes.  

**Applicability:**  
- This skill applies to bookings with **training = true**, **presentation = true**, **remote_attendees = false**, **large_meeting = false**, and **breakout_groups = false**.  
- No further testing is needed for this instance, as the trajectory confirms the policy’s outcome.
