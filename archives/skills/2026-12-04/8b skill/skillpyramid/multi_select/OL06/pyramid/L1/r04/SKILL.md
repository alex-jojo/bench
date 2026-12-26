---
name: multi-select-ol06-r04
description: |
  Conditional section inclusion for onboarding letters based on employee attributes
---

# Conditional Section Inclusion for Onboarding Letters  

## Purpose  
Includes optional sections in onboarding letters based on employee-specific flags while reusing core mandatory sections  

## When to Use  
When preparing an onboarding letter that requires conditional sections based on employee attributes  

## Inputs / Expected Context  
- Employee's position and start date (handled by reused skill)  
- Contact name and email (handled by reused skill)  
- `cohort_training` flag for training section  
- `company_equipment` flag for handover section  
- `normally_remote` flag for access slot  

## Workflow  
[reuse skill: core-employee-details | when: employee onboarding | provides: position, start date, contact name, email]  
1. If `cohort_training` is true, include section "c" (Training Session, Date)  
2. If `company_equipment` is true, include section "d" (Handover Method, Date)  
3. If `normally_remote` is true, include section "f" (Access Slot)  
4. Exclude sections "e" (relocation support) and "g" (relocation deadline) when `cross_city_move` and `support_requested` are false  

## Verification  
Confirm:  
- Core sections a and b are included via reuse  
- Conditional sections c, d, f appear only when their respective flags are true  
- Sections e and g are omitted when `cross_city_move` and `support_requested` are false  
- No duplicate sections are included  

## Constraints / Guardrails  
- Cannot conditionally exclude core sections a and b  
- Conditional sections must follow exact flag dependencies  
- Must maintain flag-specific exclusions for sections e and g  

## Output  
A complete onboarding letter containing:  
- Mandatory sections a (Position & Start Date) and b (Contact Information) via reuse  
- Conditional sections c, d, or f based on employee attributes  
- Exclusions for sections e and g when applicable
