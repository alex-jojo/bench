---
name: multi-select-ol06-r11
description: |
  Manages conditional section inclusion with essential onboarding core reuse
---

# Multi-Select OL06 R11  

## Purpose  
Handles dynamic section inclusion in onboarding letters using a reusable core for mandatory sections  

## When to Use  
When creating onboarding letters with conditional sections based on employee attributes  

## Inputs / Expected Context  
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`  
- Required context from [reuse skill: core-employee-details]  

## Workflow  
[reuse skill: core-employee-details | when: onboarding preparation | provides: core employee details]  
1. Include section "a" (Position & Start Date) and "b" (Contact Information) via reuse  
2. Add section "d" (Handover Details) when `company_equipment: true`  
3. Add section "e" (Relocation Details) when `cross_city_move: true`  
4. Add section "f" (Equipment Details) when `company_equipment: true`  

## Verification  
Confirm:  
- Sections "a" and "b" are present via reuse with correct fields  
- Conditional sections "d", "e", or "f" appear only when their flags are true  
- No duplicate sections exist in the draft  

## Constraints / Guardrails  
- Sections "a" and "b" must be included exactly once  
- Conditional sections may only appear when their respective flags are true  
- No additional sections beyond "a", "b", "d", "e", and "f" may be added  

## Output  
A complete onboarding letter containing:  
- Mandatory sections "a" and "b" via reuse  
- Conditional sections "d", "e", or "f" based on employee attributes
