# Onboarding Letter Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes like remote work status and equipment needs, while reusing foundational sections for position/start date and contact info.

## Possible Strategies
1. Reuse the position-start-date-contact-info skill for mandatory sections A and B
2. Add conditional sections based on employee attributes:
   - Write Section F (Access Slot) when normally_remote is true
   - Write Section D (Handover Details) when normally_remote is true
   - Write Section E (Relocation Support) when support_requested is true
   - Write Section C (Training Session) when cohort_training is true
   - Write Section G (Company Equipment) when company_equipment is true

## Retrieved Lessons
- Use position-start-date-contact-info for mandatory sections A and B
- Include Section F (Access Slot) when normally_remote is true
- Include Section D (Handover Details) when normally_remote is true
- Avoid duplicate sections and ensure all fields match reference data

## Execution Checklist
1. Verify normally_remote is true (current value: true)
2. Write Section A (Position/Start Date) with:
   - position: "Design Assistant"
   - start_date: "2027-02-15"
3. Write Section B (Contact Info) with:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"
4. Write Section D (Handover Details) with:
   - handover_method: "courier delivery"
   - handover_date: "2027-02-15"
5. Write Section F (Access Slot) with:
   - access_slot: "2027-02-15 09:30 UTC"
6. Confirm no duplicate sections exist
7. Call submit() when all required sections are correctly written

## Cautions
- Ensure all fields match the reference data exactly
- Do not include sections for false flags (company_equipment, cross_city_move, support_requested)
- Verify Section D and F are included for normally_remote = true
- Avoid adding extra sections not specified in the policy
- Check for correct section field mappings from the catalog
- Reserve one call to submit() for final submission