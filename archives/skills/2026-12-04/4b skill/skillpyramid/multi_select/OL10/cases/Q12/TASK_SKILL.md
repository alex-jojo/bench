# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven section inclusion for onboarding letters based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. Evaluate flags to identify required sections:
   - Section a (Position/Start Date): Always required
   - Section b (Contact Info): Always required
   - Section c (Training): Required if `cohort_training` is true
   - Section d (Handover): Required if `cross_city_move` is true
   - Section e (Relocation): Required if `support_requested` or `cross_city_move` is true
   - Section f (Access Slot): Required if `normally_remote` is true
   - Section g (Benefits): Required if `support_requested` is true

2. Map sections to reference sheet values for all fields, even non-applicable sections.

## Retrieved Lessons
- Always include sections a and b
- Include section c (training) due to cohort_training = true
- Include section d (handover) due to cross_city_move = true
- Include section e (relocation) due to support_requested = true
- Include section f (access slot) due to normally_remote = true
- Include section g (benefits) due to support_requested = true

## Execution Checklist
1. Write section a with:
   - position: "Project Analyst"
   - start_date: "2027-03-29"

2. Write section b with:
   - contact_name: "Robin Hale"
   - contact_email: "robin.hale@example.org"

3. Write section c with:
   - training_session: "TR-6964"
   - training_date: "2027-03-30"

4. Write section d with:
   - handover_method: "courier delivery"
   - handover_date: "2027-03-29"

5. Write section e with:
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-04-05"

6. Write section f with:
   - access_slot: "2027-03-29 14:00 UTC"

7. Write section g with:
   - benefit_name: "book voucher"

## Cautions
- Ensure all sections are included exactly once
- Verify fields match reference sheet values
- Do not include sections for flags that are false
- Avoid duplicates or unneeded sections
- Submit only after all required sections are correctly written