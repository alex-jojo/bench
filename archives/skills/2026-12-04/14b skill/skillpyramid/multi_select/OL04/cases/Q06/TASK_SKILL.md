# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on flag logic and reference data accuracy.

## Possible Strategies
Evaluate each catalog section against flag-based inclusion rules, map reference data to section fields, and ensure exact one-time section inclusion.

## Retrieved Lessons
- **onboarding-letter-section-policy**: Universal rule for section inclusion based on flag logic (e.g., section f is included if `normally_remote` is true).
- **onboarding-section-inclusion-policy**: Abstract rule for section inclusion based on flag logic (e.g., sections a and b are always required).
- **multi-select-ol04-r05**: Confirmed that section f (access slot) is included when `normally_remote` is true, and section d (handover method/date) is included when `company_equipment` is true.
- **multi-select-ol04-r11**: Highlighted the importance of avoiding duplicate sections and ensuring all required sections are present once with correct fields.

## Execution Checklist
1. **Always include sections a (Position/Start Date) and b (Contact Info)** using fields from reference data (`position`, `start_date`, `contact_name`, `contact_email`).
2. **Conditionally include other sections** based on flag states:
   - **Section f (Access Slot)**: Include if `normally_remote` is true. Use `access_slot` from reference data.
3. **Validate field values** against reference data (e.g., `access_slot` must match exactly).
4. **Avoid duplicate sections** and ensure each required section is included exactly once.
5. **Call submit()** when all required sections are correctly included.

## Cautions
- Must avoid duplicate sections, even if fields are correct.
- Ensure field-value accuracy from reference data (e.g., incorrect dates prevent task success).
- Strictly follow the single-policy inclusion rules (e.g., section f is only included if `normally_remote` is true).
- Unconditional sections a and b must always be included regardless of flag states.

Current observations and environment feedback always override this skill.