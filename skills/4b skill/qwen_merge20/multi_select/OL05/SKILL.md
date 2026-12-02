

```markdown
# Onboarding Letter Preparation Skill

## Application Procedure
1. **Initialize Draft**: Start with an empty draft array.
2. **Evaluate Attributes**: Check the five attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`) to determine required sections.
3. **Write Sections**: For each required section, use the reference data to populate fields. Append exactly one copy of each required section.
4. **Submit**: Call `submit()` only when the draft contains exactly one copy of every required section with all fields correct.

## Conditional Rules
### Required Sections
- **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` from reference.
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` from reference.
- **Section f (Access Slot)**: Required when `normally_remote` is true. Include `access_slot` from reference.

### Conditional Sections
- **Section d (Handover)**: Required when `cross_city_move` is true. Include `handover_method` and `handover_date` from reference.
- **Section e (Relocation)**: Required when `support_requested` is true. Include `relocation_contact` and `relocation_deadline` from reference.
- **Section c (Training)**: Required when `cohort_training` is true **and** `support_requested` is true. Include `training_session` and `training_date` from reference.

### Excluded Sections
- **Section g (Company Equipment)**: Not required. `company_equipment` being true does not mandate this section.
- **Section x (Referral Code)**: Not required unless `support_requested` is true. Excluded in this case.

## Field Validation
- All fields in included sections must match the reference data exactly. Incorrect field values (e.g., wrong `access_slot` date) result in submission failure.

## Unresolved Cases
1. **Training Section (c)**: The policy is unclear whether it is required when `cohort_training` is true but `support_requested` is false. This case remains untested.
2. **Relocation Section (e)**: While `cross_city_move` is true, the draft may exclude this section if `support_requested` is false. This depends on policy interpretation.
3. **Company Equipment (g)**: The policy does not explicitly link `company_equipment` to a required section, so its inclusion is untested.
4. **Benefit Name (museum pass)**: The reference includes this field, but its inclusion is not mandated by the five attributes. Its presence in the draft is unverified.

## Policy Notes
- **Duplicate Sections**: Only one copy of each required section is allowed. Duplicates result in submission failure.
- **Field Accuracy**: Incorrect field values (e.g., wrong `access_slot` date) invalidate the submission, even if other sections are correct.
- **Attribute Precedence**: Conflicting attributes (e.g., `cross_city_move` and `support_requested`) may lead to unresolved cases where sections are omitted or included based on policy interpretation.

## Example Workflow
1. **Check Attributes**: `cohort_training: true`, `cross_city_move: true`, `support_requested: true`, `normally_remote: true`.
2. **Include Sections**: a, b, c, d, e, f.
3. **Validate Fields**: Ensure all fields match reference data.
4. **Submit**: Only if all sections are correctly included and fields are accurate.

This skill ensures the onboarding letter adheres to the policy, handles known requirements, and acknowledges unresolved ambiguities in the catalog's application.
```