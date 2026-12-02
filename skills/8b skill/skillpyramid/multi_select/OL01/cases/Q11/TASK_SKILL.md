# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes like remote work status, equipment needs, and relocation requirements.

## Possible Strategies
1. Identify required sections using conditional logic from employee attributes
2. Collect field values from work order reference data
3. Write required sections with correct field values
4. Submit the completed letter

## Retrieved Lessons
- Use conditional logic to determine section inclusion: 
  - Include Section "e" (Relocation Support) when cross_city_move is true
  - Include Section "d" (Handover Method & Date) when company_equipment is true
  - Include Section "f" (Access Slot) when normally_remote is true
- Always include mandatory sections "a" and "b" with position/start date and contact details
- Validate field values match reference data exactly
- Avoid duplicate sections

## Execution Checklist
1. Check employee attributes: 
   - company_equipment: true
   - cross_city_move: true
   - normally_remote: true
2. Write Section "a" (Position & Start Date) with:
   - position: Project Analyst
   - start_date: 2027-03-22
3. Write Section "b" (Contact Details) with:
   - contact_name: Sam Dale
   - contact_email: sam.dale@example.org
4. Write Section "d" (Handover Method & Date) with:
   - handover_method: courier delivery
   - handover_date: 2027-03-22
5. Write Section "e" (Relocation Support) with:
   - relocation_contact: Chris Lane
   - relocation_deadline: 2027-03-29
6. Write Section "f" (Access Slot) with:
   - access_slot: 2027-03-22 14:00 UTC
   - benefit_name: museum pass
7. Submit the completed letter

## Cautions
- Verify all field values match reference data exactly
- Ensure no duplicate sections are added
- Confirm all required sections are included based on attribute values
- The letter must contain exactly one copy of every required section

Current observations and environment feedback always override this skill.