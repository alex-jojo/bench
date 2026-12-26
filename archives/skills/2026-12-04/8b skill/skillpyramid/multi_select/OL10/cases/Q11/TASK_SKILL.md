# Onboarding Letter Creation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and populating them with reference data.

## Possible Strategies
1. Identify required sections using the policy rules:
   - Always include sections a (Position, Start Date) and b (Contact Info)
   - Include sections d (Handover Details) and e (Relocation Support) when `cross_city_move` is true
   - Include section f (Access Slot) when `normally_remote` is true

2. Extract field values from the reference data matching the required sections

3. Execute `write_section` calls in the correct order with proper field values

4. Submit the completed letter when all required sections are properly written

## Retrieved Lessons
- **Always Required Sections**: Sections a (Position/Start Date) and b (Contact Info) are mandatory regardless of flags
- **Cross-City Move Requirement**: When `cross_city_move` is true, include sections d (Handover Method/Date) and e (Relocation Contact/Deadline)
- **Remote Work Requirement**: When `normally_remote` is true, include section f (Access Slot/Benefit Name)

## Execution Checklist
1. **Verify Required Sections**:
   - Check `cross_city_move` flag (true) → Include sections d and e
   - Check `normally_remote` flag (true) → Include section f
   - Always include sections a and b

2. **Extract Field Values**:
   - Section a: position = "Project Analyst", start_date = "2027-03-22"
   - Section b: contact_name = "Sam Dale", contact_email = "sam.dale@example.org"
   - Section d: handover_method = "courier delivery", handover_date = "2027-03-22"
   - Section e: relocation_contact = "Chris Lane", relocation_deadline = "2027-03-29"
   - Section f: access_slot = "2027-03-22 14:00 UTC", benefit_name = "museum pass"

3. **Execute Actions**:
   - Call `write_section("a", {position: "Project Analyst", start_date: "2027-03-22"})`
   - Call `write_section("b", {contact_name: "Sam Dale", contact_email: "sam.dale@example.org"})`
   - Call `write_section("d", {handover_method: "courier delivery", handover_date: "2027-03-22"})`
   - Call `write_section("e", {relocation_contact: "Chris Lane", relocation_deadline: "2027-03-29"})`
   - Call `write_section("f", {access_slot: "2027-03-22 14:00 UTC", benefit_name: "museum pass"})`
   - Call `submit()`

## Cautions
- Ensure sections are only included when their conditions are met
- Verify field values match reference data exactly
- Avoid duplicate sections
- Reserve final `submit()` call until all required sections are properly written
- Do not include sections c (Training) or g (Benefit Name) as they are not required under current flags

Current observations and environment feedback always override this skill.