---
name: multi-select-ol08-r18
description: |
  Onboarding letter with mandatory sections and attribute-based conditional additions
---

# Onboarding Letter with Conditional Sections  
**Supported Rules:**  
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R18).  
   - *Applicability:* Mandatory for all employees, regardless of flags.  

2. **Section b (Contact Info):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R18).  
   - *Applicability:* Mandatory for all employees, regardless of flags.  

3. **Section d (Handover Details):** Required if `company_equipment` is true.  
   - *Evidence:* Included in R18 (`company_equipment` = true).  
   - *Applicability:* Confirmed by flag value.  

4. **Section e (Relocation Support):** Required if `support_requested` is true.  
   - *Evidence:* Included in R18 (`support_requested` = true).  
   - *Applicability:* Confirmed by flag value.  

5. **Section f (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R18 (`normally_remote` = true).  
   - *Applicability:* Confirmed by flag value.  

**Unresolved Alternatives:**  
- **Section c (Training Details):** Not included in R18 (`cohort_training` = false). Could be excluded if `cohort_training` is false, but this is not explicitly tested.  
- **Section g (Benefit Details):** Not included in R18. May depend on `benefit_name` or other untested conditions.  
- **Section h (Referral Code):** Not included in R18. May be optional or tied to unobserved rules.  

**Excluded Possibilities:**  
- **Section e** is not required if `support_requested` is false (evidence from R18 rules out inclusion when `support_requested` = false).  
- **Section f** is not required if `normally_remote` is false (evidence from R18 rules out inclusion when `normally_remote` = false).  

**Limitation:** A single instance (R18) cannot confirm "always" or "never" rules for untested sections (e.g., c, g, h). Alternative explanations remain plausible.  

**Citation:** Trajectory R18, observations, and flag values.

[reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]

## Workflow
1. [reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]
2. Write section "d" with handover details if `company_equipment` is true
3. Write section "e" with relocation support details if `support_requested` is true
4. Write section "f" with access slot details if `normally_remote` is true

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- company_equipment status
- support_requested status
- normally_remote status

## Verification
Confirm all required sections are present with correct field values in the draft. Mandatory sections a and b must be provided by the reused skill.

## Constraints / Guardrails
- Sections must be included exactly once
- Field values must match reference data
- Conditional sections only added when corresponding flags are true
- No duplicate sections allowed

## Output
Complete onboarding letter with mandatory sections a and b, plus conditional sections d, e, and f based on employee attributes
