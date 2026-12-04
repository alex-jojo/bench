# Complete skill directory

## File SKILL.md

---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Determine section inclusion based on work order flags:
- **Core Sections**: Always include a (welcome), b (remote setup), and d (equipment).
- **Conditional Sections**:
  - c (training) if `cohort_training`=true
  - e (relocation) if `cross_city_move`=true AND `support_requested`=true
  - f (move details) if `cross_city_move`=true
- **Exclusion Rule**: Omit sections when flag conditions are unmet (e.g., no relocation section if `cross_city_move` and `support_requested` are both false)

See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed mappings.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Write core sections (a, b, d) first.
2. Check flag conditions for conditional sections (c, e, f) using work order reference data.
3. Validate fields: Copy exact values from work_order.reference_data.
4. Append all required sections in one pass (no edits/duplicates).
5. Verify no duplicates exist in the draft.
6. Cross-check date fields (e.g., access_slot) against work order data.
7. Submit only when all required sections are present with perfect field matches and reward=1 for each section.


## Field Validation Checklist

Before writing a section:
- Cross-reference field names with work_order.reference_data keys
- Use exact string values from reference_data
- Never infer or modify field values

## File references/applicability-evidence.md

---
name: applicability-evidence
description: Section inclusion conditions and field sources
---
# Section Inclusion Logic

## Section a: Welcome
**Always required** for all employees

## Section b: Remote Setup
**Included when:** `normally_remote` = true
**Fields to include:** remote_work_instructions, remote_equipment_list

## Section c: Training
**Included when:** `cohort_training` = true
**Fields to include:** training_start_date, training_link

## Section d: Equipment
**Included when:** `company_equipment` = true
**Fields to include:** equipment_type, pickup_location

## Section e: Relocation
**Included when:** `cross_city_move` = true AND `support_requested` = true
**Fields to include:** relocation_contact, relocation_deadline

## Section f: Move Details
**Included when:** `cross_city_move` = true
**Fields to include:** move_date, relocation_support_contact

### Field Value Sources
All fields must be copied directly from the work order reference object without modification.

