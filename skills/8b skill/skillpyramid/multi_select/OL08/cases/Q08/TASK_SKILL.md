# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and populating them with reference data.

## Possible Strategies
1. Reuse foundational sections for all employees (sections a and b)
2. Add conditional sections based on attribute values
3. Use write_section tool to populate fields from reference data
4. Submit the completed letter

## Retrieved Lessons
- Use task-specific conditions from multi-select-ol08-r03 for section inclusion
- Reuse foundational sections from multi-select-ol08-r05 for universal requirements
- Manage conditional sections with multi-select-ol08-r09's validation rules

## Execution Checklist
1. Verify support_requested flag is true (current observation confirms this)
2. Write section "a" (Position & Start Date) with:
   - position: "Design Assistant"
   - start_date: "2027-03-01"
3. Write section "b" (Contact Details) with:
   - contact_name: "Casey Moss"
   - contact_email: "casey.moss@example.org"
4. Write section "e" (Relocation Info) with:
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-03-08"
5. Confirm no duplicate sections
6. Call submit() when all required sections are written

## Cautions
- Ensure fields match reference data exactly
- Do not include sections for attributes not triggered (company_equipment, cross_city_move, normally_remote are false)
- Reserve one call for submit() operation
- Verify section order doesn't contain extra or missing sections

Current observations and environment feedback always override this skill.