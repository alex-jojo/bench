---
name: multi-select-ol03-r07
description: |
  Manages conditional section inclusion for onboarding letters with attribute-based dependencies
---

# Conditional Section Inclusion for Onboarding Letters  

## Purpose  
Handles dynamic section requirements based on employee attributes while reusing foundational contact information  

## When to Use  
When generating an onboarding letter with attribute-dependent sections (cohort training, cross-city moves, relocation support)  

## Inputs / Expected Context  
- Employee attributes: `cohort_training`, `cross_city_move`, `support_requested`  
- Reused contact information from `position-start-date-contact-info`  

## Workflow  
1. [reuse skill: position-start-date-contact-info | when: employee onboarding | provides: position/start date and contact info]  
2. Write Section C (Training Session, Date) if `cohort_training` is true  
3. Write Section D (Handover Method, Date) if `cross_city_move` is true  
4. Write Section E (Relocation Contact, Deadline) if `support_requested` is true  

## Verification  
Confirm attribute-dependent sections (C/D/E) appear exactly once when conditions are met and no duplicates exist  

## Constraints / Guardrails  
- Must delegate foundational sections to `position-start-date-contact-info`  
- Attribute-dependent sections follow "at most two of five attributes" policy  
- No standalone implementation of position/start date or contact info  

## Output  
Onboarding letter with mandatory contact information and conditional sections based on employee attributes
