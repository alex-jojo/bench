---
name: multi-select-ol11-r14
description: |
  Skill: Onboarding Letter Section Inclusion Rules
---

### Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section A (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (reward 1).  
   - *Applicability:* Independent of attributes.  

2. **Section B (Contact Name & Email):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in this case (`cross_city_move` = true).  
   - *Applicability:* Directly tied to relocation.  

3. **Section D (Handover Method & Date):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in this case (`cross_city_move` = true).  
   - *Applicability:* Relocation logistics.  

4. **Section E (Relocation Contact & Deadline):** Required if `support_requested` is true.  
   - *Evidence:* Included in this case (`support_requested` = true).  
   - *Applicability:* Directly tied to relocation support.  

5. **Section F (Access Slot):** Required if `normally_remote` is false.  
   - *Evidence:* Included in this case (`normally_remote` = false).  
   - *Applicability:* Schedules for on-site start.  

**Unresolved Alternatives:**  
- **Section X (Referral Code):** Untested possibility.  
  - *Evidence:* Included in the draft but rewarded 0.  
  - *Excluded by:* No attribute explicitly triggers it.  
  - *Alternative:* Could be required for all employees, but this case rules it out.  

**Key Takeaway:**  
The trajectory confirms that sections A, B, D, E, and F are required based on attributes, while section X is an untested edge case. The final submission failed due to an incorrect inclusion of section X, highlighting the need to verify all sections against the policy’s attribute-based rules.
