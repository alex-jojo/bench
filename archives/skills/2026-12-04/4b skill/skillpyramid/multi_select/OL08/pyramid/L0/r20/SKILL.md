---
name: multi-select-ol08-r20
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Section a (Position & Start Date):** Always required. The employee’s position and start date are mandatory regardless of attributes.  
2. **Section b (Contact Info):** Required for all employees. Contact name and email are included in the draft, consistent with the reference.  
3. **Section c (Training):** Required when `cohort_training` is true. The employee attends cohort training (`cohort_training: true`), so section c (training session and date) is included.  
4. **Section e (Relocation):** Required when `cross_city_move` is true. The employee is moving cross-city (`cross_city_move: true`), so section e (relocation contact and deadline) is included.  
5. **Section f (Access Slot):** Required when `normally_remote` is true. The employee works remotely (`normally_remote: true`), so section f (access slot) is included.  

**Excluded Section:**  
- **Section d (Handover Details):** Not included in the draft. The employee is moving cross-city (`cross_city_move: true`) but did not request relocation support (`support_requested: false`). While the reference includes handover method and date, the policy rules out section d in this case due to the absence of a relocation support request.  

**Unresolved Alternative:**  
- **Section d’s applicability:** If `support_requested` were true, section d might be required. However, in this instance, the lack of a support request excludes it. The policy does not explicitly define when handover details are required, leaving this scenario unresolved.  

**Evidence Cited:**  
- **Trajectory ID R20:** The draft includes sections a, b, c, e, f with correct fields. Section d is omitted.  
- **Work Order Flags:** `cohort_training: true`, `cross_city_move: true`, `normally_remote: true`, `support_requested: false`.  
- **Reference Data:** Section d’s fields are present in the reference but not included in the final draft.  

**Conclusion:** The letter includes sections based on explicit attributes (cohort training, cross-city move, remote work) and always-required fields (position, contact info). Section d is excluded due to the absence of a relocation support request, but this remains an untested case under the policy.
