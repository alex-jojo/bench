# Complete skill directory

## File SKILL.md

---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use flag combinations (max 2 attributes) to determine section inclusion:
- **Section 'd' (Relocation Support)**: Required if `cross_city_move` = true OR `support_requested` = true
- **Section 'e' (Cross-City Move)**: Required if `cross_city_move` = true AND `support_requested` = true
- **Section 'a' (Training)**: Required if `cohort_training` = true
- **Section 'b' (Remote Policy)**: Required if `normally_remote` = true
- **Section 'c' (Equipment)**: Required if `company_equipment` = true
- **Section 'f' (General Onboarding)**: Always required
Always reference [references/applicability-evidence.md](references/applicability-evidence.md) for flag-section mappings and field value examples.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate attribute combinations (e.g., `cross_city_move` + `support_requested`) to determine required sections
2. Check draft for duplicates before writing new sections
3. Use reference data verbatim for all fields (e.g., position, start date) regardless of flag values
4. Validate flag combinations against section requirements (max 2 attributes)
5. Confirm all required sections are present with correct field values
6. Cross-reference policy flags with catalog section conditions
7. Reserve final call: Submit only after all sections are fully written with exact field values
⚠️ **Critical Warning**: Premature submission yields 0 reward. Always verify fields match reference values exactly.


## File references/applicability-evidence.md

## Section Requirements
- **Section 'd'**: Required when `cross_city_move` = true OR `support_requested` = true
- **Section 'e'**: Required when `cross_city_move` = true AND `support_requested` = true
- **Section 'a'**: Required when `cohort_training` = true
- **Section 'b'**: Required when `normally_remote` = true
- **Section 'c'**: Required when `company_equipment` = true
- **Section 'f'**: Always required

## Flag Combinations
- `cross_city_move` + `support_requested` = Section 'e'
- `cohort_training` = Section 'a'
- `normally_remote` = Section 'b'
- `company_equipment` = Section 'c'

## Field Accuracy
Use exact values from reference material (e.g., 'courier delivery' for handover_method). Never infer or abbreviate.

