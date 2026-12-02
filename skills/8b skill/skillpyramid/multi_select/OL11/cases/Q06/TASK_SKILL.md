# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from reference data
3. Validate section requirements against policy constraints
4. Execute write_section calls in correct order
5. Submit the completed letter

## Retrieved Lessons
- Section 'a' (Position & Start Date) is always required
- Section 'b' (Contact Info) is always required
- Section 'f' (Access Slot) is required when normally_remote is true
- Sections 'c', 'd', 'e' are conditionally required based on other flags
- Benefit details may require additional sections if attributes trigger them

## Execution Checklist
1. **Check normally_remote flag**: True in current profile
2. **Write Section 'a'**: Include position and start date from reference
3. **Write Section 'b'**: Include contact name and email from reference
4. **Write Section 'f'**: Include access slot and benefit name from reference
5. **Verify all required sections**: Confirm no missing sections for normally_remote = true
6. **Submit letter**: Finalize with submit() after all sections are written

## Cautions
- Ensure no unneeded sections are included
- Verify all fields match reference data
- Do not include sections for equipment or relocation support when flags are false
- Watch for conflicting requirements between attributes

Current observations and environment feedback always override this skill.