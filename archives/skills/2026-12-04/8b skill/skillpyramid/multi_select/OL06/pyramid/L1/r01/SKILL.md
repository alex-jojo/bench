---
name: multi-select-ol06-r01
description: |
  Manages conditional section inclusion rules for onboarding letters
---

# Multi-Select Onboarding Section Rules  

## Purpose  
Applies conditional logic to include optional sections in onboarding letters based on employee attributes.  

## When to Use  
When determining which sections to include in an onboarding letter based on specific employee characteristics.  

## Inputs / Expected Context  
- Employee attributes: `cross_city_move`, `support_requested`, `normally_remote`, `cohort_training`, `company_equipment`  

## Workflow  
[reuse skill: core-employee-details | when: letter preparation | provides: core employee details]  

1. Include **section d** and **section e** if `cross_city_move` and `support_requested` are both true  
2. Include **section f** if `normally_remote` is false  
3. Exclude **section c** when `company_equipment` is true  

## Verification  
Confirm all conditional sections match attribute values. Core sections are handled by the referenced skill.  

## Constraints / Guardrails  
- Cannot override essential section requirements  
- Conditional logic must follow exact attribute combinations  
- Must not include duplicate sections  

## Output  
A complete onboarding letter with required core sections and conditionally added sections based on employee attributes
