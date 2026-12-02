---
name: multi-select-ol04-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sections and Fields for Onboarding Letter**  
The observations establish that the following sections are required based on the work order flags and reference data:  
- **Section a** (position, start_date): Always required for all employees.  
- **Section b** (contact_name, contact_email): Required when a contact is provided (e.g., "Sam Dale").  
- **Section d** (handover_method, handover_date): Required for cross-city moves (true).  
- **Section e** (relocation_contact, relocation_deadline): Required when support_requested is true.  
- **Section f** (access_slot): Required for cross-city moves and support_requested, but **the field value must match the work order's access_slot** (e.g., "2027-09-06 14:00 UTC").  

**Evidence for inclusion**:  
- **Section a**: Always required (no flags override this).  
- **Section b**: Contact details are provided in the work order.  
- **Section d**: Cross-city move (true) necessitates handover details.  
- **Section e**: Support requested (true) requires relocation contact and deadline.  
- **Section f**: Cross-city move and support requested imply access_slot is required, but the **incorrect date** ("2028-07-17") in the draft rules it out.  

**Unresolved alternatives**:  
- **Section c** (benefit_name): The reference includes "museum pass," but the draft excludes it. The flags do not explicitly require it, so its inclusion is untested.  
- **Section g** (unspecified): No flags or reference data indicate its necessity.  

**Policy implications**:  
- Sections are included if their fields align with the work order's data and flags.  
- A correct field value (e.g., "2027-09-06 14:00 UTC" for access_slot) is critical for task success.  
- Unneeded sections (e.g., c, g) or incorrect fields (e.g., f) result in task failure, even if other sections are correct.  

**Key takeaway**: The access_slot in section f must strictly match the work order's value, as deviations (e.g., future dates) invalidate the letter.
