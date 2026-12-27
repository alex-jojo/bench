---
name: multi-select-ol01-r18
description: |
  Adds required sections based on employee facts using onboarding-requirements
---

# Multi-Select Onboarding Sections  

## Purpose  
Delegates section selection to a specialized skill that applies rules based on employee facts.  

## When to Use  
When determining which onboarding sections to add for an employee based on their specific attributes.  

## Inputs / Expected Context  
- cohort_training (boolean)  
- company_equipment (boolean)  
- cross_city_move (boolean)  
- support_requested (boolean)  
- normally_remote (boolean)  

## Workflow  
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote | provides: section selection based on facts]  

## Verification  
Check that the draft contains exactly the required sections (a, e, d, b) when their corresponding facts are true.  

## Constraints / Guardrails  
- Only adds sections explicitly required by the facts.  
- Does not include untested sections like x or y.  
- Ensures relocation support (e) is added when support_requested is true.  

## Output  
A draft with sections a (Appointment), e (Relocation support), d (Equipment handover), and b (Onboarding contact) when their respective facts are true.
