---
name: multi-select-ol03-r06
description: |
  Provisional Skill: Section Inclusion Based on Flags with Reuse of Position/Start Date and Contact Info
---

### Provisional Skill: Section Inclusion Based on Flags with Reuse of Position/Start Date and Contact Info

**Supported Rules:**  
- [reuse skill: position-start-date-contact-info | when: generating foundational sections | provides: position/start date and contact info]  
- **Section 'c' (Training Session & Date):** Required if `cohort_training` is true.  
- **Section 'd' (Handover Method & Date):** Required if `company_equipment` is true.  
- **Section 'e' (Relocation Contact & Deadline):** Required if `support_requested` is true.  
- **Section 'f' (Access Slot):** Required if `normally_remote` is true.  
- **Section 'x' (Referral Code):** Explicitly excluded via reuse reference as no flag directly ties to referral codes.  

**Observations:**  
- The trajectory delegates foundational sections to `position-start-date-contact-info`, ensuring mandatory sections A and B are included without duplication.  
- Conditional sections C, D, E, and F are added based on attribute values, maintaining policy compliance.  
- Section 'x' is omitted to avoid unnecessary inclusion, aligning with the shared part's narrower scope.  

**Citation:**  
- Trajectory ID: R06, step 7 (section 'x' excluded via reuse reference).  
- Final draft contains exactly the required sections (a, b, c, d, e, f) with no extras, achieving task success.
