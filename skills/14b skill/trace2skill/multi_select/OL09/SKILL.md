# Complete skill directory

## File SKILL.md

---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

1. **Mandatory Core Sections**: Always include sections a (position/start date) and b (contact info) as they are fundamental to all onboarding letters.
2. **Flag-Based Conditional Inclusion**: Map work order flags to catalog sections using explicit criteria from the reference file:
   - `training_details` (section c) requires `cohort_training`=true
   - `relocation_support` (section d) requires `cross_city_move`=true AND `support_requested`=true
   - `equipment_issue` (section h) requires `company_equipment`=true
   - `remote_work_policy` (section f) requires `normally_remote`=true
   - `handover_instructions` (section e) requires `cross_city_move`=true
   - `benefit_details` (section i) requires `support_requested`=true
   - `relocation_details` (section g) requires `cross_city_move`=true
   - `handover_details` (section j) requires `handover_method` exists
   - `access_schedule` (section k) requires `access_slot` exists
3. **Policy Exceptions**: If `cross_city_move`=true, include `relocation_support` even if `support_requested`=false. If `benefit_name` exists, include `benefit_details`. Avoid `referral_code` as it is never required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against the reference file to determine required sections.
2. Write each required section exactly once using verbatim field values from the work order's reference data.
3. Cross-check all fields against the reference file before writing to ensure completeness.
4. Validate draft contains no duplicates and all required sections.
5. Confirm mandatory sections a and b are present with correct fields.
6. Check flag states to conditionally add relevant sections (e.g., `relocation_support` only if `cross_city_move` AND `support_requested` are true).
7. Submit only after final validation: All required sections must be included with correct fields, no duplicates, and all fields copied verbatim from reference data.

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Section inclusion conditions, field mappings, and policy exceptions
---
# Section Applicability Mapping

## Required Sections by Attribute/Flag

| Section ID         | Required If | Fields to Include                  | Policy Notes |
|--------------------|-------------|------------------------------------|--------------|
| training_details   | cohort_training = true | training_session, training_date | Mandatory for cohort training |
| relocation_support | cross_city_move = true AND support_requested = true | handover_method, access_slot | Required regardless of support_requested status if cross_city_move is true |
| equipment_issue    | company_equipment = true | equipment_type, pickup_location | Only if company_equipment is true |
| remote_work_policy | normally_remote = true | remote_hours, vpn_credentials | Required for remote workers |
| handover_instructions | cross_city_move = true | handover_date, desk_pickup_details | Mandatory for cross-city moves |
| benefit_details    | support_requested = true | referral_code, benefit_name | Triggered by support_requested |
| relocation_details | cross_city_move = true | relocation_contact, relocation_deadline, handover_method | Always included with cross_city_move |
| handover_details   | handover_method = present | handover_method, handover_date | Triggered by handover_method presence |
| access_schedule    | access_slot = present | access_slot, access_instructions | Triggered by access_slot presence |
| referral_code      | Never required | - | Explicitly excluded |

## Policy Exceptions
- If cross_city_move = true, include `relocation_support` even if support_requested = false
- If benefit_name = "museum pass", include both `benefit_details` and `cultural_perks` subsection
- If support_requested = true, include `relocation_support` regardless of cross_city_move status

