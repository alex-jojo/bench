# Complete skill directory

## File SKILL.md

---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Attribute-based Section Requirements
- Always include **sections a (Position & Start Date)**, **b (Contact Info)**, and **d (Equipment Details)** regardless of attributes.
- Include **section c (Training Session)** if `cohort_training` is true.
- Include **section e (Relocation Support)** if `cross_city_move` is true **or** `support_requested` is true.
- Include **section f (Remote Setup)** if `normally_remote` is true and `company_equipment` is false.
- Exclude sections not tied to these conditions. Use the instance's recorded evidence to verify attribute dependencies.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify `cross_city_move`, `support_requested`, `cohort_training`, `normally_remote`, and `company_equipment` flags.
2. Check draft for duplicates before appending sections.
3. Validate all field values match reference material exactly (e.g., use IDs like "TR-3924" for training_session).
4. Cross-check section inclusion criteria against employee attributes (cohort_training, cross_city_move, etc.)
5. Confirm core sections (a, b, d) are always included.
6. Append sections based on flag combinations:
   - Add section c if cohort_training is true
   - Add section e if cross_city_move or support_requested is true
   - Add section f if normally_remote is true and company_equipment is false
7. See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed rules.
8. Submit only when all required sections have correct fields and no duplicates.


## File references/applicability-evidence.md

## Applicability Evidence

| Flag                | Section Included |
|---------------------|------------------|
| cohort_training = true | Cohort Training Details |
| cross_city_move = true | Relocation Support |
| support_requested = true | Relocation Support |
| company_equipment = true | Equipment Information |
| normally_remote = true | Remote Work Policy |

Fields must be populated exactly from the reference sheet. Core contact sections (name, email, phone) are always mandatory. Cross-city moves require relocation-specific sections.

