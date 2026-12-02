# Complete skill directory

## File SKILL.md

---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always include:
- Section a (welcome message)
- Section b (training details) if cohort_training: true
- Section d (equipment handover) if company_equipment: true
- Section e (relocation support) if support_requested: true AND cross_city_move: true
- Section f (remote access setup) if normally_remote: true AND access_slot matches reference

Conditional additions:
- Section d also includes relocation contact and deadline if cross_city_move: true
- Section g (remote work policy) if normally_remote: true

Never include: section x (referral code)

Attribute combinations:
- cross_city_move + support_requested → relocation support section
- cohort_training + normally_remote → training schedule section
- company_equipment + cross_city_move → equipment policy section

Verify against [applicability-evidence.md](references/applicability-evidence.md) for full rules.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Map flags to sections using [applicability-evidence.md](references/applicability-evidence.md)
3. Write required sections with exact field values from work order
4. Validate all fields in required sections before submission
5. Confirm no duplicates exist in draft
6. Add always-required sections (a, b, d) first
7. Verify date fields (e.g., access_slot) match reference format
8. Refer to [section-validation.md](references/section-validation.md) for validation guidelines


## references

### Reference Materials
- [Applicability Evidence](references/applicability-evidence.md)
- [Section Validation Guidelines](references/section-validation.md)

## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed policy-flag relationships for section inclusion
---
# Section Inclusion Conditions
- **Section a**: Always included
- **Section b**: cohort_training = true
- **Section d**: company_equipment = true OR cross_city_move = true
- **Section e**: support_requested = true AND cross_city_move = true
- **Section f**: normally_remote = true AND access_slot matches reference
- **Section g**: normally_remote = true

### Attribute Combinations
- cross_city_move + support_requested → relocation support section
- cohort_training + normally_remote → training schedule section
- company_equipment + cross_city_move → equipment policy section

## File references/section-validation.md

---
name: section-validation
description: Guidelines for section validation and field accuracy
---
# Validation Rules
1. First write of each required section must have all fields correct
2. Do not add sections with incorrect field values
3. Duplicate sections earn zero credit
4. Use work order values exactly as provided
5. Validate all fields in required sections before submission

