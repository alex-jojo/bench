---
name: multi-select-ol09-r16
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
- **Sections a, b, c, e are required** when the employee is moving cross-city (`cross_city_move: true`) and has requested relocation support (`support_requested: true`).  
  - **Evidence:** The final draft includes sections a, b, c, and e with correct field values matching the reference (e.g., `training_session`, `relocation_deadline`).  
  - **Applicability:** These sections are included because their fields align with the work order’s attributes (e.g., `training_session` is required for cohort training).  

- **Section f is required** when the employee is moving cross-city (`cross_city_move: true`) and has a relocation deadline (`relocation_deadline: 2027-11-08`).  
  - **Evidence:** The reference includes `access_slot` as a required field for cross-city moves, but the user’s attempt incorrectly set it to `2028-07-17` instead of the correct `2027-11-01 09:30 UTC`.  

**Untested Possibility:**  
- **Section f’s `access_slot` field may not require a UTC timestamp** if the employee is normally remote (`normally_remote: true`).  
  - **Evidence:** The reference specifies `access_slot` as `2027-11-01 09:30 UTC`, but the user’s error was a date mismatch, not a format issue.  

**Excluded Alternative:**  
- **Sections d and g are not required** for this work order.  
  - **Evidence:** The final draft excludes these sections, and the reference does not provide values for them, indicating they are not needed.  

**Unresolved Case:**  
- **Whether section f should be included if `access_slot` is omitted** (e.g., if the employee is not relocating).  
  - **Evidence:** The reference includes `access_slot` for cross-city moves, but the user’s error was a field value mistake, not a missing section.  

**Key Takeaway:**  
The letter successfully includes sections a, b, c, and e with correct fields, but section f failed due to an incorrect `access_slot` date. The policy requires including section f for cross-city moves, but field value accuracy is critical.
