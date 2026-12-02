# Complete skill directory

## File SKILL.md

---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Conditions
- **Relocation Support (e)**: Required if `support_requested` is true or `cross_city_move` is true
- **Equipment Info (b)**: Required if `company_equipment` is true
- **Handover Details (a)**: Always required
- **Remote Setup (d)**: Required if `normally_remote` is true
- **Training Info (c)**: Required if `cohort_training` is true
- **Access Slot (f)**: Required if `cross_city_move` is true or access slot date exists

Evaluate sections using flag combinations: cross_city_move + support_requested triggers relocation support. Always include section a first. Use up to two attributes per section.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check for existing sections before writing
2. Prioritize section a (always required) first
3. Evaluate flag combinations (e.g., cross_city_move + support_requested) for relocation support
4. Validate fields against reference material values
5. Write sections in order: a → d/e/f → b/c
6. Confirm no duplicates and all required sections are included
7. Cross-reference with [applicability-evidence.md](references/applicability-evidence.md) for flag combinations


## References

### applicability-evidence.md
Contains validated flag combinations and section inclusion rules from success records.

## File references/applicability-evidence.md

## Flag Combination Examples
- `cross_city_move` + `support_requested` = section e (Relocation Support)
- `company_equipment` = section b (Equipment Info)
- `normally_remote` = section d (Remote Setup)
- `cohort_training` = section c (Training Info)
- Always include section a (Handover Details)

Section f (Access Slot) required when cross_city_move=true or access slot date exists.

