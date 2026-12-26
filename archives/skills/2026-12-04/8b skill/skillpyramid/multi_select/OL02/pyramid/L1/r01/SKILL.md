---
name: multi-select-ol02-r01
description: |
  Skill to generate onboarding letter sections by delegating section inclusion logic to a shared atomic skill
---

# Multi-Select OL02 R01 Skill  

## Purpose  
Generates onboarding letter sections by delegating section inclusion logic to a shared atomic skill while maintaining task-specific workflow for section writing and validation.  

## When to Use  
Triggered when generating onboarding letters for employees with specific attribute combinations (e.g., cross-city moves, remote work status).  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  
- `benefit_name`: String value for benefit sections  

## Workflow  
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]  
1. Call section-inclusion-rules to determine required sections based on attributes  
2. For each required section:  
   a. Write section with correct field values from reference data  
   b. Ensure no duplicate sections are written  
   c. Validate fields match reference data when included  

## Verification  
- Confirm all required sections are present  
- Validate no duplicate sections exist  
- Check fields match reference data when included  

## Constraints / Guardrails  
- Must follow section inclusion rules from shared skill  
- Cannot include sections outside defined policy conditions  
- Must ensure exactly one copy of each required section  

## Output  
- Onboarding letter with required sections based on employee attributes  
- No duplicate sections  
- All included sections meet policy conditions
