---
name: multi-select-ol11-r14
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the observations establish the following rules:  

1. **Relocation-Related Sections (e, d, f, x):**  
   - **Included:** Sections `e` (relocation_contact, relocation_deadline), `d` (handover_method, handover_date), `f` (access_slot), and `x` (referral_code) are required when `cross_city_move` is true (as per the work order).  
   - **Evidence:** These sections were correctly included in the draft, with all fields matching the reference.  

2. **On-Site Work Sections (a, b):**  
   - **Included:** Sections `a` (position, start_date) and `b` (contact_name, contact_email) are required when `normally_remote` is false (as per the work order).  
   - **Evidence:** These sections were correctly included in the draft, with all fields matching the reference.  

3. **Unverified Requirement for `company_equipment` (section c):**  
   - **Tested Possibility:** The draft omitted section `c` (company_equipment), which is true in the work order.  
   - **Evidence Rules Out:** The policy does not explicitly require `company_equipment` sections when `cross_city_move` is true, but the reference includes it.  
   - **Unresolved Alternative:** The absence of section `c` in the draft may indicate an untested possibility (e.g., `company_equipment` is not always required, even when true).  

**Applicability:**  
- The rules for relocation and on-site sections are confirmed by the draft’s correct inclusion of fields.  
- The omission of `company_equipment` (section c) remains unresolved, as the policy does not definitively link `company_equipment` to section inclusion.  

**Unresolved Case:**  
- Whether `company_equipment` (section c) is required when `company_equipment` is true remains untested, as the draft did not include it despite its value being true. This could reflect either a policy gap or an error in the draft’s construction.
