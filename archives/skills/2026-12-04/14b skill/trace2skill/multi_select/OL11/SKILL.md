# Complete skill directory

## File SKILL.md

---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate each catalog section using these criteria:
1. **Attribute-based inclusion** - Sections are conditionally included based on work order attributes:
   - Section a (welcome): Always required
   - Section b (access): Always required
   - Section c (training): cohort_training=true
   - Section d (equipment): company_equipment=true
   - Section e (relocation): cross_city_move=true OR support_requested=true
   - Section f (remote): normally_remote=true
   - Section g (cross-city remote): cross_city_move=true AND normally_remote=true
2. **Field alignment** - Only include sections where all required fields exist in the work order reference data (e.g., position/start_date → section a)
3. **Exclusion logic** - Skip sections where all attributes evaluate to false (e.g., company_equipment=false excludes section d)

Refer to [applicability-evidence.md](references/applicability-evidence.md) for full mapping rules.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate section inclusion using attribute-based rules and field existence checks
2. Map fields directly from work order reference data with exact value copies (e.g., relocation_city, start_date, equipment_type)
3. Append sections one at a time using `write_section()` with precise field mappings
4. Ensure uniqueness: no duplicate sections (each required section must appear exactly once)
5. Verify draft completeness: all required sections present with correct fields, no missing/mismatched data
6. Submit only after final verification with `submit()`

## Validation Checkpoints
- Before writing a section: Confirm all required fields exist in reference data
- For conditional sections: Explicitly document attribute evaluation (e.g., 'include section g because cross_city_move=true AND normally_remote=true')
- After writing all sections: Verify no duplicates and all fields match reference data
- If a section fails: Analyze mismatch between reference data and catalog fields before retrying


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed section inclusion rules based on work order attributes
---
# Section Inclusion Logic

## Section Mapping Rules

| Section | Inclusion Condition | Relevant Attributes |
|--------|---------------------|---------------------|
| a (welcome) | Always required | N/A |
| b (access) | Always required | N/A |
| c (training) | cohort_training=true | cohort_training |
| d (equipment) | company_equipment=true | company_equipment |
| e (relocation) | cross_city_move=true OR support_requested=true | cross_city_move, support_requested |
| f (remote) | normally_remote=true | normally_remote |
| g (cross-city remote) | cross_city_move=true AND normally_remote=true | cross_city_move, normally_remote |

## Field Value Mapping Checklist
- Copy `relocation_city` directly from work order reference
- Use `start_date` from reference for access slot expiration
- Mirror `equipment_type` from company_equipment reference
- Pull `training_module` from cohort_training reference
- Validate `support_amount` against relocation support reference

