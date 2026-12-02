# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and populating them with exact field values from the reference data.

## Possible Strategies
1. Identify required sections using attribute combinations:
   - Always include sections a (Position & Start Date) and b (Contact Info)
   - Include section e (Relocation Details) when `cross_city_move` is true
   - Include section f (Access Slot) when `normally_remote` is true
2. Extract field values from the reference data for each required section
3. Validate section fields against catalog requirements
4. Submit the completed letter with exactly one copy of each required section

## Retrieved Lessons
- Sections a and b are always required (confirmed across multiple trajectories)
- Section e is required for cross-city moves (R01, R02, R05)
- Section f is required when normally_remote is true (R08)
- Field values must match the reference exactly (R16, R09)
- Avoid including unneeded sections like x (R02)

## Execution Checklist
1. **Verify attributes**: Confirm `cross_city_move: true`, `normally_remote: true`, `company_equipment: true`, `support_requested: false`
2. **Write section a**:
   - Fields: position, start_date
   - Values: "Project Analyst", "2027-03-22"
3. **Write section b**:
   - Fields: contact_name, contact_email
   - Values: "Sam Dale", "sam.dale@example.org"
4. **Write section e**:
   - Fields: relocation_contact, relocation_deadline
   - Values: "Chris Lane", "2027-03-29"
5. **Write section f**:
   - Fields: access_slot, benefit_name
   - Values: "2027-03-22 14:00 UTC", "museum pass"
6. **Submit** the draft after verifying all required sections are included with correct fields

## Cautions
- Do not include sections d (handover) or x (referral code) as they are unneeded
- Ensure all fields match the reference values exactly
- Avoid duplicate sections or missing required sections
- Reserve one call for submission

Current observations and environment feedback always override this skill.