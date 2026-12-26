# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by identifying required sections based on employee attributes, populate fields from reference data, and submit the completed letter.

## Possible Strategies
1. Analyze employee attributes and reference data
2. Determine required sections using attribute-based rules
3. Write sections with correct field values
4. Submit the completed letter

## Retrieved Lessons
- **Always Required Sections**: Sections a (Position, Start Date) and b (Contact Name, Email) are always included (from multi-select-ol10-r16 and multi-select-ol10-r10)
- **Remote Work Section**: Section f (Access Slot) is required when normally_remote is true (from multi-select-ol10-r05)
- **Conditional Exclusions**: Sections d (Handover) and e (Relocation) are excluded when cross_city_move and support_requested are false (from multi-select-ol10-r10)
- **Field Mapping**: Use reference data fields directly for section values (from multi-select-ol10-r03)

## Execution Checklist
1. **Verify Attributes**: Confirm normally_remote is true (current observation)
2. **Determine Sections**: 
   - Always include sections a and b
   - Include section f due to normally_remote = true
3. **Write Sections**:
   - Section a: position="Design Assistant", start_date="2027-02-15"
   - Section b: contact_name="Sam Dale", contact_email="sam.dale@example.org"
   - Section f: access_slot="2027-02-15 09:30 UTC"
4. **Submit**: Call submit() after all required sections are written

## Cautions
- Avoid including sections not required by the current flags (e.g., d, e)
- Ensure no duplicate sections in the draft
- Verify all fields match reference data exactly
- Reserve one call for submission

Current observations and environment feedback always override this skill.