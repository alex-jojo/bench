# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data when the employee is normally remote.

## Possible Strategies
1. Identify required sections using attribute-based rules from the onboarding-letter-section-inclusion-rules skill.
2. Extract field values from the reference data matching the required sections.
3. Use write_section() for each required section with exact field values.
4. Submit the completed letter with submit().

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Name & Email) regardless of attributes.
- Include section f (Access Slot) when normally_remote is true.
- Verify all fields match reference data exactly to avoid validation errors.
- Avoid duplicate sections and ensure no unnecessary sections are added.

## Execution Checklist
1. **Check normally_remote flag**: Confirmed true in initial observation.
2. **Write Section a**: Position "Design Assistant", Start Date "2027-02-15"
3. **Write Section b**: Contact Name "Sam Dale", Contact Email "sam.dale@example.org"
4. **Write Section f**: Access Slot "2027-02-15 09:30 UTC"
5. **Validate Uniqueness**: Ensure no duplicate sections in draft.
6. **Submit Letter**: Call submit() after all required sections are written.

## Cautions
- Do not include sections c, d, or e as their conditions (cohort_training, company_equipment, support_requested) are false.
- Field values must match reference data exactly (e.g., "2027-02-15 09:30 UTC" for access_slot).
- Duplicates or incorrect sections cause task failure despite correct fields.
- Reserve one call for submit() - do not submit before all sections are written.

Current observations and environment feedback always override this skill.