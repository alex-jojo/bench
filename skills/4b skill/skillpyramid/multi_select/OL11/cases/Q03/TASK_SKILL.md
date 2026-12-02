# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the onboarding letter by including only the required sections based on employee attributes and work order data.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, cross_city_move, normally_remote, company_equipment, support_requested) against section inclusion rules.
2. Map reference data to required fields for included sections.
3. Generate valid `write_section` calls for required sections with correct field values.

## Retrieved Lessons
- **multi-select-ol11-r14**: Relocation sections (e) are required when `cross_city_move` is true, but not when false.
- **multi-select-ol11-r16**: Field accuracy is critical; incorrect values (e.g., `relocation_contact`) result in task failure.
- **multi-select-ol11-r05**: Access slot (f) is included when `normally_remote` is false, even if not explicitly tied to relocation.

## Execution Checklist
1. **Check attributes**: 
   - `cohort_training`: false → exclude section c (training).
   - `cross_city_move`: false → exclude section e (relocation).
   - `normally_remote`: false → include section f (access slot).
   - `company_equipment`: true → no specific section requirement.
2. **Map reference data**:
   - Section a: position ("Office Coordinator"), start_date ("2027-01-25").
   - Section b: contact_name ("Robin Hale"), contact_email ("robin.hale@example.org").
   - Section f: access_slot ("2027-01-25 09:30 UTC").
3. **Generate `write_section` calls**:
   - `write_section("a", {position: "Office Coordinator", start_date: "2027-01-25"})`
   - `write_section("b", {contact_name: "Robin Hale", contact_email: "robin.hale@example.org"})`
   - `write_section("f", {access_slot: "2027-01-25 09:30 UTC"})`
4. **Submit** after confirming all required sections are included with correct fields.

## Cautions
- **Avoid duplicates**: Ensure no section is added more than once.
- **Verify field values**: Match reference data exactly (e.g., `relocation_contact` must be "Jo Vale" if required).
- **Attribute-based inclusion**: Only include sections explicitly required by attributes (e.g., `cross_city_move` triggers section e).
- **Unverified cases**: If attributes are ambiguous, prioritize the policy's "always required" or "required according to at most two attributes" rules.