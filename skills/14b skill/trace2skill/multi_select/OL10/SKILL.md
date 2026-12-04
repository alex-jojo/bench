# Complete skill directory

## File SKILL.md

---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Always include core sections (a, b) for basic employee information and contact details. These are mandatory regardless of conditional flags. Additional sections are required based on flag states:
- **Section a (Welcome Message)**: Always required
- **Section b (Contact Details)**: Always required
- **Section c (Training Details)**: Required if cohort_training=true
- **Section d (Equipment Details)**: Required if company_equipment=true
- **Section e (Relocation Information)**: Required if cross_city_move=true
- **Section f (Relocation Support)**: Required if support_requested=true
- **Section g (Remote Work Setup)**: Required if normally_remote=true
- **Section f (Relocation Support)**: Also required if benefit_name is present
- **Section e (Relocation Information)**: Required if cross_city_move=true and support_requested=false
- Use [references/applicability-evidence.md](references/applicability-evidence.md) for detailed flag-to-section mappings and field requirements.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Write core sections (a, b) first to establish foundational details
2. Evaluate conditional sections using flag combinations:
   - cohort_training=true → section c (training details)
   - company_equipment=true → section d (equipment details)
   - cross_city_move=true → section e (relocation information)
   - support_requested=true → section f (relocation support)
   - normally_remote=true → section g (remote work setup)
   - benefit_name present → section f (relocation support)
3. For each required section, copy field values verbatim from the work order reference
4. Verify draft contains exactly one copy of every required section with correct values
5. Check for duplicates: if a section appears twice, remove the earlier instance before submission
6. Cross-check final draft against work order flags to ensure full coverage
7. Submit immediately after all required sections are correctly appended, avoiding unnecessary delays
> Critical: Never paraphrase field values - use exact strings from the work order reference object


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Section inclusion rules and field mappings based on employee attributes
---
# Applicability Evidence

## Core Mandatory Sections
- **a**: Employee Information (always required)
- **b**: Contact Details (always required)

## Conditional Section Triggers
| Flag                  | Section | Description                     | Fields to Include |
|-----------------------|---------|---------------------------------|-------------------|
| cohort_training=true  | c       | Training program details        | training_session, training_date |
| company_equipment=true| d       | Equipment issuance instructions | equipment_type, pickup_date |
| cross_city_move=true  | e       | Relocation logistics            | move_date, city_change |
| support_requested=true| f       | Relocation support documentation| move_date, city_change |
| normally_remote=true  | g       | Remote work setup requirements  | remote_tools, access_instructions |
| benefit_name present  | f       | Relocation support documentation| move_date, city_change |

> Note: Section e (Relocation Information) is required if cross_city_move=true and support_requested=false.

