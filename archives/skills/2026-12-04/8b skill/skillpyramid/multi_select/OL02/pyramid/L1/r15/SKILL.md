---
name: multi-select-ol02-r15
description: |
  Delegates section inclusion logic to shared rules for onboarding letters
---

# Multi-Select OL02 R15  

## Purpose  
Determines required onboarding letter sections by delegating to shared inclusion rules.  

## When to Use  
Triggered when determining section inclusion for onboarding letters based on employee attributes.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  

## Workflow  
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: conditional section requirements]  

## Verification  
- Confirm section inclusion follows shared rules  
- Validate no duplicate sections exist  
- Ensure fields match reference data when included  

## Constraints / Guardrails  
- Must delegate to section-inclusion-rules  
- Cannot reimplement section inclusion logic  
- Maintains all original attribute dependencies  

## Output  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
