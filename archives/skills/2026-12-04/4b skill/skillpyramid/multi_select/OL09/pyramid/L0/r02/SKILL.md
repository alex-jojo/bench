---
name: multi-select-ol09-r02
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**  
The observations establish that the following sections are included in the letter:  
- **Section a** (position, start date): Required for all employees, as these are universal onboarding details.  
- **Section b** (contact name, email): Required for communication, supported by the presence of `contact_name` and `contact_email` in the reference.  
- **Section c** (training session, date): Required due to `cohort_training` being true, aligning with training details in the reference.  
- **Section d** (handover method, date): Included despite `cross_city_move` being false, as handover details are explicitly provided in the reference.  
- **Section f** (access slot): Included due to `normally_remote` being true, matching the access slot in the reference.  
- **Section x** (referral code): Included as the referral code is explicitly provided in the reference.  

**Unresolved Alternatives**:  
- **Section e** (company equipment): The attribute `company_equipment` is true, but the draft excludes this section. The reference includes a `benefit_name` (museum pass), which may or may not relate to equipment. This remains untested.  
- **Section g** (relocation details): `support_requested` is false, but `cross_city_move` is false. The draft excludes relocation-related sections (e.g., `relocation_contact`), which may be correct or untested.  

**Evidence Rules Out**:  
- **Section e** is not included in the draft, despite `company_equipment` being true. This suggests that equipment-related sections are not required in this context, though the reference includes a `benefit_name` that may not map to a catalog section.  
- **Section g** is not included, as `support_requested` and `cross_city_move` are both false, aligning with the absence of relocation-related sections in the draft.  

**Alternative Explanations**:  
- The inclusion of **section x** (referral code) may be a one-off requirement, not tied to any attribute, as the reference provides it but the draft does not include all reference fields.  
- The inclusion of **section d** (handover details) despite `cross_city_move` being false could be a policy exception, as handover details are explicitly provided in the reference.  

**Conclusion**: The draft includes sections based on explicit attributes (`cohort_training`, `normally_remote`) and explicit reference data (contact info, training, access slot, referral code). Unresolved cases involve sections tied to `company_equipment` and `relocation` attributes, which require further evidence.
