# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and generate required onboarding letter sections based on work order flags and company policy.

## Possible Strategies
1. Evaluate work order flags against section inclusion criteria
2. Map required sections to their corresponding fields from reference data
3. Generate letter sections using the write_section tool

## Retrieved Lessons
- **Attribute-based inclusion**: Always include sections `a` (position/start date) and `b` (contact details) regardless of other flags.
- **Support requested**: Include section `e` (relocation_contact/relocation_deadline) when `support_requested` is true.
- **Company equipment**: Include section `d` (handover_method/handover_date) when `company_equipment` is true.
- **Remote work**: Include section `f` (access_slot/referral_code/benefit_name) when `normally_remote` is true.
- **Cohort training**: Include section `c` (training_session/training_date) when `cohort_training` is true.

## Execution Checklist
1. Check if `support_requested` is true → include section `e`
2. Always include section `a` (position, start date)
3. Always include section `b` (contact name, email)
4. Check if `company_equipment` is true → include section `d`
5. Check if `normally_remote` is true → include section `f`
6. Check if `cohort_training` is true → include section `c`
7. Verify field values match reference data
8. Call `submit()` when all required sections are correctly included

## Cautions
- Only include sections that meet the company's inclusion criteria
- Verify field values match reference data
- Avoid duplicate or extraneous sections
- If a section is incorrectly included, subsequent corrections earn 0 credit
- Always call `submit()` when the draft contains exactly the required sections with correct field values

Current observations and environment feedback always override this skill.