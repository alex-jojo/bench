---
name: multi-select-ol11-r18
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **Section `a` (Position & Start Date):** Always included regardless of flags.  
   - **Evidence:** The draft includes section `a` with `position` and `start_date` fields, which are present in the reference data.  
   - **Applicability:** This section is required for all employees, as it contains fundamental employment details.  

2. **Section `b` (Contact Info):** Always included regardless of flags.  
   - **Evidence:** The draft includes section `b` with `contact_name` and `contact_email`, which are explicitly required in the reference.  
   - **Applicability:** Contact details are universally necessary for onboarding.  

3. **Section `d` (Handover):** Included when `support_requested` is true.  
   - **Evidence:** The work order has `support_requested: true`, and section `d` is included with `handover_method` and `handover_date`.  
   - **Applicability:** Relocation support triggers inclusion of handover details.  

4. **Section `f` (Access Slot):** Included when `normally_remote` is false.  
   - **Evidence:** The work order has `normally_remote: false`, and section `f` is included with `access_slot`.  
   - **Applicability:** On-site work requires specifying an access slot.  

**Un-tested Possibility:**  
- **Section `e` (Training Session):** The reference includes `training_session` and `training_date`, but the draft excludes this section.  
   - **Evidence:** No section `e` is present in the final draft, despite the flag `cohort_training: true`.  
   - **Resolution:** The policy may prioritize sections based on flags, but the evidence does not confirm whether `cohort_training` directly requires section `e`.  

**Unresolved Alternatives:**  
- **Section `g` (Relocation Contact):** The reference includes `relocation_contact` and `relocation_deadline`, but these fields are not included in the draft.  
   - **Evidence:** The draft omits these fields, though `support_requested: true` might imply their inclusion.  
   - **Resolution:** The policy may require additional sections based on untested flags (e.g., `cross_city_move`), but the trajectory does not confirm this.  

**Conclusion:**  
The draft successfully includes sections `a`, `b`, `d`, and `f` based on flags like `support_requested` and `normally_remote`. However, sections related to training (`e`) and relocation (`g`) are untested and may require further policy clarification.
