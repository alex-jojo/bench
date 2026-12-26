# Onboarding Letter Sections for OL08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter with required sections based on employee attributes and work order flags.

## Possible Strategies
1. Identify required sections using attribute flags and policy guidelines.
2. Map reference data to section fields.
3. Generate `write_section` calls for required sections.
4. Submit the final draft after verifying all fields.

## Retrieved Lessons
- **Attribute-based selection**: Sections are required based on flags (e.g., `normally_remote`, `company_equipment`).
- **Validation**: Fields must match the reference sheet exactly.
- **Flag overrides**: Attributes override reference data when conflicting.

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Use `position` and `start_date` from reference.
2. **Section b (Contact Info)**: Always required. Use `contact_name` and `contact_email` from reference.
3. **Section f (Access Slot)**: Required when `normally_remote` is true. Use `access_slot` from reference.
4. **Section d (Handover)**: Required if `company_equipment` is true. Skip if false.
5. **Section e (Relocation)**: Required if `support_requested` is true. Skip if false.
6. **Section x (Referral Code)**: Not required unless tied to attributes. Skip.
7. **Section g (Benefit Name)**: Not required unless tied to attributes. Skip.

## Cautions
- **Attribute flags override reference data**: Always verify fields against the reference sheet.
- **Field accuracy**: Incorrect values (e.g., `access_slot`) will invalidate the submission.
- **Section inclusion**: Only include sections explicitly required by attributes or universal rules.

Current observations and environment feedback always override this skill.