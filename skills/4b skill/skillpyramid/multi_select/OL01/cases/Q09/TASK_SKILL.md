# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding letter section inclusion based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess employee attributes (cross_city_move, support_requested, etc.) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., cross_city_move: true → include handover details).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data.
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.

## Retrieved Lessons
- **Always Required**: Sections a (position/start date), b (contact info), and x (referral code) are always required.
- **Conditional Requirements**:
  - Section d (handover method/date) is required when cross_city_move is true.
  - Section e (relocation contact/deadline) is required when support_requested is true and cross_city_move is true.
  - Section f (access slot) is required when normally_remote is true.
  - Section g (benefits) is required when company_equipment is true.

## Execution Checklist
1. **Check Attributes**:
   - cross_city_move: true → include section d.
   - support_requested: true → include section e.
   - normally_remote: false → exclude section f.
   - company_equipment: false → exclude section g.
   - cohort_training: false → exclude section c.

2. **Include Required Sections**:
   - Section a: position = "Project Analyst", start_date = "2027-03-08".
   - Section b: contact_name = "Alex Reed", contact_email = "alex.reed@example.org".
   - Section d: handover_method = "desk pickup", handover_date = "2027-03-05".
   - Section e: relocation_contact = "Jo Vale", relocation_deadline = "2027-03-15".
   - Section x: referral_code = "REF-6043".

3. **Validate Fields**:
   - Ensure all fields match the reference data exactly.
   - No duplicates or missing sections.

## Cautions
- **Field Accuracy**: Ensure all fields match the reference data exactly; mismatches result in task failure.
- **Attribute Dependencies**: Sections are included only if their attributes are true or fields are explicitly provided in the reference.
- **Duplicate Sections**: Any duplicate sections invalidate the draft, even if the first copy is correct.
- **Policy Compliance**: Relocation sections are required only when cross_city_move and support_requested are true.