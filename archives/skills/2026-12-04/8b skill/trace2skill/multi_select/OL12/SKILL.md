# Complete skill directory

## File SKILL.md

---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Conditions
| Section | Required When |
|--------|--------------|
| a | Always required |
| b | Always required |
| c | cohort_training = true |
| d | company_equipment = true |
| e | cross_city_move = true AND support_requested = true |
| f | normally_remote = true |
| g | cross_city_move = true AND company_equipment = false |
| x | support_requested = true OR company_equipment = true |
| y | cross_city_move = false AND support_requested = false |

Use this table to verify which sections apply based on the employee's attributes. Cross-reference [applicability-evidence.md](references/applicability-evidence.md) for exact field values.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote` flags against section requirements.
2. Cross-reference [applicability-evidence.md](references/applicability-evidence.md) for exact field values (e.g., "TR-8158").
3. Append sections only if their conditions are met by the employee's attributes.
4. Verify all fields match reference data exactly before final submission.
5. Confirm all required sections are present and correct before calling submit().

### Validation Checklist
- Confirm all required sections are present
- Verify fields match reference values exactly
- Ensure no duplicate sections
- Check attribute interactions for conditional sections
- Validate completeness using reward feedback before submission


## File references/applicability-evidence.md

## Applicability Evidence

### Flag Conditions
- `cross_city_move` = true ➜ Include relocation support section
- `support_requested` = true ➜ Add relocation details
- `cohort_training` = true ➜ Include training session with TR-XXXX format
- `company_equipment` = true ➜ Add equipment list section
- `normally_remote` = true ➜ Include remote work policy section

### Validation Examples
- When `cross_city_move` = true and `support_requested` = true: Include both relocation support and equipment details sections.
- When `cohort_training` = true: Include training session section with TR-XXXX format.

