---
name: multi-select-ol02-r04
description: |
  Onboarding Letter Section Inclusion Rules (reused from section-inclusion-rules)
---

# Multi-Select OL02 R04  

## Purpose  
Determines required onboarding letter sections by reusing standardized inclusion rules based on employee attributes.  

## When to Use  
Triggered when generating onboarding letters with conditional section inclusion logic.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  

## Workflow  
[reuse skill: section-inclusion-rules | when: employee attributes are available | provides: section inclusion logic]  
- Apply rules from section-inclusion-rules to determine required sections  
- Ensure sections are written exactly once with correct field values  
- Validate no duplicate sections exist  

## Verification  
- Confirm all required sections are present  
- Validate no duplicate sections exist  
- Check fields match reference data when included  

## Constraints / Guardrails  
- Must delegate to section-inclusion-rules for conditional logic  
- Cannot reimplement section inclusion rules independently  
- Always include sections `a` and `b` regardless of attributes  
- Sections must be written exactly once based on policy conditions  

## Output  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
