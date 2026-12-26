---
name: multi-select-ol02-r02
description: |
  Onboarding Letter Section Inclusion with Delegated Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion with Delegated Rules

**Supported Rules:**  
1. **Section A (Position & Start Date):** Always included regardless of employee attributes.  
   - *Evidence:* Observed in all successful attempts (trajectory R02).  
   - *Applicability:* Mandatory for all work orders.  

2. **Section B (Contact Information):** Always included regardless of employee attributes.  
   - *Evidence:* Observed in all successful attempts (trajectory R02).  
   - *Applicability:* Mandatory for all work orders.  

[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]

## Purpose
Defines mandatory sections for onboarding letters and delegates complex inclusion logic to a shared skill, ensuring consistency across workflows.

## When to Use
Triggered when determining which sections to include in an onboarding letter based on employee attributes.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision

## Workflow
1. Always include sections `a` (Position/Start Date) and `b` (Contact Info)
2. Delegate section inclusion logic to `section-inclusion-rules` for all other sections
3. Ensure each section is written exactly once through delegated validation

## Verification
- Confirm sections `a` and `b` are always present
- Validate no duplicate sections exist
- Check delegated logic matches reference data when included

## Constraints / Guardrails
- Sections must be written exactly once
- Inclusion depends on up to two attributes per section
- Always include sections `a` and `b` regardless of attributes

## Output
- Mandatory sections `a` and `b` with correct field values
- Delegated sections from `section-inclusion-rules` with accurate conditions
- No duplicate sections
