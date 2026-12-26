---
name: onboarding-letter-section-inclusion-rules
description: |
  Consolidated rules for including onboarding letter sections based on employee attributes and field accuracy.
---

### Onboarding Letter Section Inclusion Rules

**Purpose**  
Determine which sections of an onboarding letter must be included based on employee attributes, ensuring compliance with the policy of using at most two attributes per section and verifying field accuracy.

**When to Use**  
- When generating an onboarding letter for a new employee with specific attributes.  
- When validating section inclusion against the reference data and policy constraints.

**Inputs / Expected Context**  
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.  
- Reference data for section fields (e.g., `access_slot`, `relocation_deadline`).  

**Workflow**  
1. **Always Required Sections**:  
   - **Section a (Position & Start Date)**: Mandatory in all cases.  
   - **Section b (Contact Name & Email)**: Mandatory in all cases.  

2. **Conditional Sections**:  
   - **Section c (Training Session & Date)**: Required if `cohort_training` is true.  
   - **Section d (Handover Method & Date)**: Required if `company_equipment` is true.  
   - **Section e (Relocation Contact & Deadline)**: Required if `support_requested` is true.  
   - **Section f (Access Slot)**: Required if `normally_remote` is true.  

3. **Field Accuracy**:  
   - All included sections must match reference data exactly (e.g., `access_slot` date must align with the reference).  
   - Incorrect field values invalidate the letter, even if the section is included.  

4. **Policy Compliance**:  
   - No section is required based on more than two attributes.  
   - Duplicate sections (e.g., writing section a twice) result in zero reward and task failure.  

**Verification**  
- Confirm all required sections are included with correct fields.  
- Ensure no unnecessary sections are added (e.g., section e when `support_requested` is false).  
- Validate that field values match reference data exactly.  

**Constraints / Guardrails**  
- **Unresolved Cases**:  
  - Section e may also depend on `cross_city_move` if `support_requested` is false.  
  - Section f could require `company_equipment` or `cross_city_move` in untested scenarios.  
- **Field Accuracy**: Errors in section fields (e.g., incorrect dates) cause task failure.  
- **Uniqueness**: Duplicate sections are invalid, even if the first is correct.  

**Output**  
- A complete onboarding letter with all required sections included and fields validated against reference data.
