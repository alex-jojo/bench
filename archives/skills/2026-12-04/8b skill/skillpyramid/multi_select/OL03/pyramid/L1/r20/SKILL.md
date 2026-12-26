---
name: multi-select-ol03-r20
description: |
  Provisional Skill: Section Inclusion Based on Cross-City Move and Relocation Support with Reuse
---

# Provisional Skill: Section Inclusion Based on Cross-City Move and Relocation Support

## Purpose
Delivers conditional sections (handover details and relocation contact/deadline) based on employee attributes while reusing foundational sections for all onboarding letters.

## When to Use
When generating an onboarding letter for an employee with cross-city move or relocation support requests.

## Inputs / Expected Context
- Employee's position name  
- Start date  
- Contact name  
- Email address  
- `cross_city_move` (boolean)  
- `support_requested` (boolean)  

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]  
1. Write Section A (Position & Start Date) with the employee's position name and start date  
2. Write Section B (Contact Info) with the employee's contact name and email address  
3. If `cross_city_move` is true, write Section d (Handover Details)  
4. If `support_requested` is true, write Section e (Relocation Contact/Deadline)  

## Verification
Confirm:  
- Sections A (position/start date) and B (contact info) are present via reuse  
- Section d is included if `cross_city_move` is true  
- Section e is included if `support_requested` is true  

## Constraints / Guardrails
- Must include exactly one copy of sections A and B via reuse  
- Sections d and e are conditionally required based on attributes  
- No duplicate sections allowed  
- Reuse reference must be used for foundational sections  
- Conditional sections (d/e) must only appear when their respective attributes are true  

## Output
Onboarding letter containing mandatory position/start date, contact information, and conditional handover/relocation sections
