# Complete skill directory

## File SKILL.md

---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Always Required
- **Section a**: Position and Start Date (always included)
- **Section b**: Contact Information (always included)

### Conditional Requirements
- **Section e**: Relocation Contact if `cross_city_move` = true (regardless of `support_requested`)
- **Section e**: Relocation Support if `cross_city_move` and `support_requested` = true
- **Section d**: Cohort Training if `cohort_training` = true
- **Section f**: Remote Work if `normally_remote` = true
- **Section c**: Equipment Details if `company_equipment` = true

### Rules
- Use at most two attributes per section
- Prioritize `cross_city_move` over `support_requested` for relocation sections
- Verify all flag combinations against the [applicability-evidence.md](references/applicability-evidence.md) table

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Include always-required sections (a/b) unconditionally
2. Check `cross_city_move` flag first: Add relocation_contact and relocation_deadline sections if true
3. Verify conditional sections using two-attribute combinations from the applicability table
4. Copy field values verbatim from reference material
5. Validate all fields match work order values before first write
6. Check draft for existing sections to prevent duplicates
7. Reserve final call for submit() only after all required sections are correctly written
8. Confirm no extra/duplicate sections exist


## Validation Checks

Before submitting, verify:
- All required sections are included (no extras or duplicates)
- Every field value matches the work order's reference data
- Section inclusion aligns with at most two applicable flags
- No incorrect sections are appended after a valid first copy
- Reward feedback (0 = error, 1 = correct) is validated for all steps

## File references/applicability-evidence.md

## Applicability Decision Table
| Section | Required When |
|---------|--------------|
| relocation_contact | cross_city_move = true |
| training_session | cohort_training = true |
| equipment_disclosure | company_equipment = true |
| remote_policy | normally_remote = true |
| relocation_support | support_requested = true |

**Note**: Always prioritize flag-based conditions over support_requested status for relocation sections.

