---
name: onboarding-section-inclusion-rules
description: |
  Determines required onboarding sections based on employee attributes using conditional logic
---

### Onboarding Section Inclusion Rules  
**Purpose**  
Define which sections must be included in the onboarding letter based on employee attributes like remote work status, equipment needs, and relocation requirements.  

**When to Use**  
- When generating an onboarding letter for a new employee  
- When determining conditional sections based on attribute values  

**Inputs / Expected Context**  
- Employee attributes: `normally_remote`, `company_equipment`, `cohort_training`, `cross_city_move`, `support_requested`  
- Reference data for section fields (e.g., equipment specs, access slots)  

**Workflow**  
1. [reuse skill: onboarding-mandatory-sections | when: generating onboarding letter | provides: position/start date and contact details]  
2. If `normally_remote` is true, include Section "f" (Access Slot) with `access_slot` and `benefit_name`  
3. If `company_equipment` is true, include Section "d" (Handover Method & Date) with equipment specifications  
4. If `cohort_training` is true, include Section "c" (Training Session & Date)  
5. If `cross_city_move` is true OR `support_requested` is true, include Section "e" (Relocation Support) with relocation details  
6. If `support_requested` is true, include Section "x" (Referral Code)  

**Verification**  
- Confirm mandatory sections "a" and "b" are included via reuse  
- Validate conditional sections match attribute values  
- Ensure no duplicate sections are added  
- Check field values align with reference data  

**Constraints / Guardrails**  
- Always use the onboarding-mandatory-sections skill for base sections  
- Conditional sections must follow exact attribute rules  
- Sections are required based on at most two attributes (e.g., `cross_city_move`/`support_requested` for "e")  
- Duplicate sections are rejected, even with correct fields  
- Fields must match reference data exactly  

**Output**  
- Onboarding letter with required sections based on employee attributes  
- No unnecessary sections included
