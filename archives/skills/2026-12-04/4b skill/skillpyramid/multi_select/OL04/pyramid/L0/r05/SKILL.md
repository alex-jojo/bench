---
name: multi-select-ol04-r05
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags  

**Supported Rules:**  
- **Section `a` (Position & Start Date):** Always required. The employee’s position (`Office Coordinator`) and start date (`2027-08-09`) are explicitly provided in the work order and included in the final draft.  
- **Section `b` (Contact Info):** Always required. The contact name (`Alex Reed`) and email (`alex.reed@example.org`) are directly derived from the work order and included.  
- **Section `d` (Handover Method & Date):** Required if the employee is starting on-site (`normally_remote` is true). The handover method (`desk pickup`) and date (`2027-08-06`) are included, aligning with the employee’s on-site start date.  
- **Section `e` (Relocation Contact & Deadline):** Required if relocation support is requested (`support_requested` is true). The relocation contact (`Pat North`) and deadline (`2027-08-16`) are included, even though the employee is not moving (`cross_city_move` is false).  
- **Section `f` (Access Slot):** Required if the employee works remotely (`normally_remote` is true). The access slot (`2027-08-09 09:30 UTC`) is included, reflecting the remote work setup.  

**Untested Possibility:**  
- **Handover Method (`d`)**: The inclusion of `d` despite `cross_city_move` being false may reflect a policy that handover details are required for on-site employees (`normally_remote` is true), but this is not explicitly stated in the rules. The evidence does not rule out the possibility that handover details are required regardless of cross-city status.  

**Evidence Rules Out:**  
- **Section `c` (Training Session):** Not included because `cohort_training` is false, and the training session (`TR-8390`) is not required for employees not attending cohort training.  
- **Section `g` (Benefit Info):** Not included despite the benefit name (`museum pass`) being provided, as the policy does not mandate benefit sections for this employee.  

**Alternative Explanations:**  
- The inclusion of `e` (relocation contact) despite `cross_city_move` being false could stem from the employee’s request for relocation support (`support_requested` is true), even if no physical move is required.  
- The access slot (`f`) may be tied to the employee’s remote work setup (`normally_remote` is true), but this is not explicitly defined in the policy.  

**Conclusion:**  
The final draft correctly includes sections `a`, `b`, `d`, `e`, and `f` based on the work order flags. The inclusion of `d` and `e` in the absence of cross-city movement or relocation is supported by the flags but remains untested in the policy.
