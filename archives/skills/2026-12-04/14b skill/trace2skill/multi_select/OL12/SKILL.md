# Complete skill directory

## File SKILL.md

---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate flags to determine required sections:
- **Universal sections** (a, b): Always required (position/start date, contact info)
- **Conditional sections**:
  - Section c (equipment): Required if `company_equipment=true` (fields: equipment_type, pickup_location)
  - Section d (relocation contact): Required if `cross_city_move=true` (fields: move_date, relocation_contact)
  - Section e (relocation support): Required if `cross_city_move=true` AND `support_requested=true` (fields: relocation_deadline, assistance_steps)
  - Section f (access slot): Required if `normally_remote=true` (fields: access_date, access_time)
  - Section g (remote setup): Required if `normally_remote=true` (fields: remote_setup_guidelines, tech_support_contact)
  - Section h (training details): Required if `cohort_training=true` (fields: training_date, program_link)
- Exclude section x (referral code) if `normally_remote=true`
- All date/time fields must be copied verbatim from work order reference data
- Verify all five flags against catalog requirements before submission

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


1. **Flag Evaluation**: Identify universal sections (a, b) first. Evaluate conditional sections using flag combinations (e.g., `cross_city_move` AND `support_requested` for section e).
2. **Data Copying**: Map fields directly to work order reference values (e.g., `access_slot` must match exact timestamp from reference data).
3. **Validation**: Use [Field Validation Checklist](references/field-validation.md) to verify all fields match work order exactly.
4. **Section Writing**: Write sections in priority order: a → b → c → d → e → f → g → h → i.
5. **Submission**: Confirm all required sections are present with correct fields. Submit immediately to optimize call usage.

- [applicability-evidence](references/applicability-evidence.md)

- [section-conditions](references/section-conditions.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed examples of section inclusion rules based on work order flags
---
# Applicability Evidence Examples

## Example 1: Relocation Support
**Flags**: cross_city_move=true, support_requested=true  
**Outcome**: Section e included (both flags true)

## Example 2: Equipment Section
**Flags**: company_equipment=true  
**Outcome**: Section c required (unconditional on other flags)

## Example 3: Remote Work Section
**Flags**: normally_remote=true  
**Outcome**: Sections f and g required (unconditional on other flags)

## Example 4: Training Details
**Flags**: cohort_training=true  
**Outcome**: Section h included (unconditional on other flags)

## Example 5: Conditional Section d
**Flags**: cross_city_move=true, support_requested=false  
**Outcome**: Section d included (only cross_city_move required)

## File references/field-validation.md

---
name: field-validation
description: Detailed rules for validating field values in onboarding letters
---
# Field Validation Checklist

## Core Validation Rules

| Field Name          | Validation Rule                                                                 |
|---------------------|---------------------------------------------------------------------------------|
| position            | Must match exact job title from work order                                      |
| start_date          | Must use YYYY-MM-DD format from work order                                      |
| relocation_contact  | Must match name in work order's 'relocation_contact' field                      |
| access_slot         | Must use exact time format (e.g., 'Mon 9AM') from work order                    |
| equipment_type      | Must match equipment model number from company inventory records                |

## Validation Workflow
1. Cross-reference each field with the work order's reference data
2. Reject any field value that requires interpretation or assumption
3. Use exact strings from the work order, even if they contain special characters
4. Validate equipment_type against company inventory records before writing

## File references/section-conditions.md

---
name: section-conditions
description: Conditions for including sections in onboarding letters
---
# Section Inclusion Conditions

| Section ID | Required When | Policy Basis |
|-----------|---------------|--------------|
| a         | Always        | Mandatory onboarding section |
| b         | Always        | Mandatory onboarding section |
| c         | company_equipment=true | Equipment issuance policy |
| d         | cross_city_move=true | Relocation contact policy |
| e         | cross_city_move=true AND support_requested=true | Relocation support policy |
| f         | normally_remote=true | Remote access policy |
| g         | normally_remote=true | Remote setup policy |
| h         | cohort_training=true | Training program policy |
| i         | company_equipment=true | Equipment details policy

