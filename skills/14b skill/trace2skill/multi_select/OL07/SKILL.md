# Complete skill directory

## File SKILL.md

---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Section Inclusion Rules
- **Always Required**: Sections a (position/start date) and b (contact info) are mandatory.
- **Conditional Sections**:
  - Section e (relocation details): Required if `cross_city_move` is true.
  - Section d (equipment policy): Required when `company_equipment` is false.
  - Section g (equipment provision): Required when `company_equipment` is true.
  - Section f (work location policy): Required when `normally_remote` is false.
  - Section h (training schedule): Required when `cohort_training` is true.
  - Section i (relocation support): Required when `cross_city_move` is true AND `support_requested` is true.
  - Section x (referral code): Required when `normally_remote` is false.
- Verify flag values directly from the work order before adding any section.

See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed conditions.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against the catalog to identify required sections
2. For each required section, verify all field values match the work order reference exactly
3. Use write_section() for each required section in any order
4. Cross-reference section inclusion rules with current work order flags before writing
5. Ensure each required section is written exactly once (duplicates invalidate completions)
6. Call submit() only when all required sections are present with perfect field matches
7. Refer to [references/date-validation.md](references/date-validation.md) for exact date field requirements
8. Check the draft array to prevent duplicate sections before writing
9. Confirm all field values are copied verbatim from the work order's reference data


## Validation Checkpoints

### Duplicate Section Check
- Use `draft` array to verify no duplicate section IDs exist before writing.
### Coverage Validation
- Cross-check all work order flags against the catalog's required sections (see references/applicability-evidence.md)

## File references/applicability-evidence.md

---
name: applicability-evidence
description: Flag-to-section mapping for onboarding letter requirements
---
# Flag-to-Section Mapping

| Flag                | Section ID | Description |
|---------------------|------------|-------------|
| company_equipment   | d          | Equipment policy (required when false) |
| company_equipment   | g          | Equipment provision (required when true) |
| cross_city_move     | e          | Relocation details (required when true) |
| cross_city_move     | i          | Relocation support (required when true AND support_requested=true) |
| support_requested   | i          | Relocation support (required when true AND cross_city_move=true) |
| normally_remote     | f          | Work location policy (required when false) |
| normally_remote     | x          | Referral code (required when false) |
| normally_remote     | remote_setup (g) | Remote setup (required when true) |
| cohort_training     | h          | Training schedule (required when true)

## File references/date-validation.md

### Date Field Validation Protocol
1. Always use the exact date format from the work order (e.g., "2027-07-26 14:00 UTC")
2. Verify year, month, day, and time components separately
3. Do not assume date values from previous instances
4. Reject any section with date fields that don't match the reference

