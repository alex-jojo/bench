# Complete skill directory

## File SKILL.md

---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Section Inclusion Criteria
- **Core Sections**: Always include Position, Start Date, and Contact Information as they are universally required.
- **Conditional Inclusion**: Evaluate each catalog section against work order flags (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`) and reference data. For example:
  - Include Relocation Support Details only if `cross_city_move=true` AND `support_requested=true`
  - Include Equipment Provisioning if `company_equipment=true`
  - Include Remote Work Policy if `normally_remote=true`
  - Include Training Program if `cohort_training=true`
  - Include Relocation Details if `cross_city_move=true`
- **Reference Data Check**: Verify presence of required fields (e.g., `relocation_contact`, `training_session`) in reference data before including conditional sections.

Reference: See [Applicability Evidence](references/applicability-evidence.md) for detailed condition matrices.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Validation Steps
1. **Verify Flags**: Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote` against the inclusion criteria above.
2. **Check for Duplicates**: Ensure no section ID appears more than once in the draft.
3. **Validate Fields**: Confirm all field values are copied directly from the work order.
4. **Consult Reference File**: Use [Applicability Evidence](references/applicability-evidence.md) for detailed evaluation rules.
5. **Submit Only When Complete**: Call `submit()` only after all required sections are included without errors.
6. **Field Mapping**: Map each section's fields directly to their exact reference data counterparts (e.g., `training_session`: `TR-3924`).
7. **Dependency Order**: Write sections in dependency order (e.g., relocation sections before equipment).
8. **Reference Data Validation**: Validate reference data fields for required sections before inclusion (e.g., `position` → section `a`).
9. **Accuracy Check**: Confirm 100% field accuracy on first attempt to earn incremental rewards.
10. **Submit Immediately**: Submit after all required sections are appended without duplicates.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed condition matrices and field mappings for onboarding letter sections
---
# Applicability Evidence

## Section Inclusion Conditions

| Section | Inclusion Criteria | Example |
|---------|-------------------|---------|
| Relocation Support | `cross_city_move=true` AND `support_requested=true` | Included when employee requested support and is moving cities |
| Equipment Provisioning | `company_equipment=true` | Only when company issues equipment |
| Remote Work Policy | `normally_remote=true` | Required for remote workers |
| Training Program | `cohort_training=true` | Only when employee attends cohort training |
| Relocation Details | `cross_city_move=true` | Required if employee is moving cities |
| Access Slot | Direct copy from work order | Use `access_slot` date verbatim |

## Field Mapping Examples
- `position` → `position` field
- `training_session` → `TR-3924`
- `relocation_contact` → `relocation_contact` field

