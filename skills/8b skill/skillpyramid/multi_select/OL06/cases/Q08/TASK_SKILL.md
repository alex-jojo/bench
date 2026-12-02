# Onboarding Letter Conditional Builder

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Document Composition: Dynamically includes required onboarding sections based on employee attributes and reference data, ensuring compliance with company policy.

## Possible Strategies
1. Always include core sections (a, b) via core-employee-details reuse
2. Conditionally add relocation support section (e) when support_requested is true
3. Verify attribute-based section inclusion rules from historical trajectories
4. Submit when all required sections with correct fields are written

## Retrieved Lessons
- Core sections (a, b) are always required regardless of attributes
- Section e (Relocation Support) is required when support_requested = true
- Section f (Access Slot) is required when normally_remote = true
- Sections c (Training), d (Handover), g (Benefit) are conditionally included based on specific attributes
- Must avoid duplicate sections and ensure all fields are correctly populated

## Execution Checklist
1. Verify current observation: support_requested = true, normally_remote = false
2. Write section "a" (Position & Start Date) with position and start_date from reference
3. Write section "b" (Contact Information) with contact_name and contact_email from reference
4. Write section "e" (Relocation Support) with relocation_contact and relocation_deadline from reference
5. Confirm no duplicate sections in draft
6. Call submit() when all required sections are written with correct fields

## Cautions
- Do not include sections g (Benefit Name) unless explicitly requested
- Ensure all fields are correctly mapped from reference data
- Avoid adding sections based on untested policies (e.g., section g)
- Verify attribute values match section inclusion rules from historical trajectories

Current observations and environment feedback always override this skill.