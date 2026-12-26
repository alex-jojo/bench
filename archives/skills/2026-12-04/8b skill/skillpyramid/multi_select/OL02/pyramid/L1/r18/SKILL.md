---
name: multi-select-ol02-r18
description: |
  Onboarding Letter Section Inclusion Rules (Delegates to Shared Logic)
---

# Multi-Select OL02 R18: Onboarding Letter Section Inclusion Rules  

## Purpose  
Determines required onboarding letter sections based on employee attributes by delegating to a shared atomic skill.  

## When to Use  
Triggered when determining which sections to include in an onboarding letter based on employee attributes.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  

## Workflow  
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]  

## Verification  
- Confirm all required sections are present  
- Validate no duplicate sections exist  
- Check fields match reference data when included  

## Constraints / Guardrails  
- Delegates to shared atomic skill for section inclusion logic  
- Maintains exact section writing requirements from shared skill  
- Preserves required sections `a` and `b` as base cases  

## Output  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
