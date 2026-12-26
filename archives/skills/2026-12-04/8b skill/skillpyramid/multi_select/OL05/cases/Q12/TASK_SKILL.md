# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and work order data, then submit the completed draft with correct fields.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Write sections with correct field values from work order data
3. Submit the completed onboarding letter

## Retrieved Lessons
- **Section a (Position & Start Date):** Always required (reference: "Project Analyst", "2027-03-29")
- **Section b (Contact Info):** Always required (reference: "Robin Hale", "robin.hale@example.org")
- **Section c (Training):** Required if `cohort_training` is true (reference: "TR-6964", "2027-03-30")
- **Section d (Handover):** Required if `company_equipment` is true (reference: "courier delivery", "2027-03-29")
- **Section e (Relocation):** Required if both `cross_city_move` and `support_requested` are true (reference: "Jo Vale", "2027-04-05")
- **Section f (Access Slot):** Required if `normally_remote` is true (reference: "2027-03-29 14:00 UTC")

## Execution Checklist
1. **Write Section a** with position and start_date fields
2. **Write Section b** with contact_name and contact_email fields
3. **Write Section c** with training_session and training_date fields (if cohort_training is true)
4. **Write Section d** with handover_method and handover_date fields (if company_equipment is true)
5. **Write Section e** with relocation_contact and relocation_deadline fields (if cross_city_move and support_requested are both true)
6. **Write Section f** with access_slot field (if normally_remote is true)
7. **Submit** the draft after all required sections are written with correct fields

## Cautions
- Ensure sections are not duplicated
- Verify field values match work order data exactly
- Follow exact attribute conditions for section inclusion
- Reserve final submit call for completion verification
- Avoid including unneeded sections like "y" (benefit name) when company_equipment and support_requested are true

Current observations and environment feedback always override this skill.