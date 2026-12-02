---
name: multi-select-ol03-r16
description: |
  Manages onboarding letter sections with mandatory components and conditional attributes
---

# Section Inclusion Based on Attributes and Field Accuracy  

## Purpose  
Generates onboarding letters with mandatory sections and conditionally includes additional sections based on employee attributes.  

## When to Use  
When creating an onboarding letter for an employee with defined attributes (cross_city_move, normally_remote, etc.).  

## Inputs / Expected Context  
- Employee's position name, start date, contact name, email address  
- Flags: cross_city_move, normally_remote, support_requested, cohort_training, company_equipment  

## Workflow  
1. [reuse skill: position-start-date-contact-info | when: onboarding letter generated | provides: mandatory position/start date and contact info]  
2. Write Section D (Handover Method and Date) if `cross_city_move` is false.  
3. Write Section F (Access Slot) if `normally_remote` is true.  
4. Write Section C (Relocation Support) if `support_requested` or `cross_city_move` is true.  
5. Write Section E (Training) if `cohort_training` is true.  

## Verification  
Confirm:  
- Sections A and B are included via reuse from `position-start-date-contact-info` with correct field values.  
- Section D is present when `cross_city_move` is false.  
- Section F is present when `normally_remote` is true.  
- Section C is present when `support_requested` or `cross_city_move` is true.  
- Section E is present when `cohort_training` is true.  
- No duplicate sections or missing mandatory components.  

## Constraints / Guardrails  
- Must reuse `position-start-date-contact-info` for sections A and B  
- Sections D, F, C, and E require specific attribute conditions  
- Conditional sections must follow their respective flag rules  
- No direct duplication of foundational sections  

## Output  
Onboarding letter containing mandatory and conditionally required sections with accurate field values
