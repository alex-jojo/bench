# Onboarding Letter Section Inclusion and Field Accuracy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes and populating fields with values from the work order.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Map reference data to section fields
3. Validate field accuracy against work order data

## Retrieved Lessons
- **Section inclusion rules**: Sections a (position/start date), b (contact info), e (relocation), and f (access slot) are required when cross_city_move and normally_remote are true.
- **Field accuracy**: Ensure all values match the reference data exactly, including relocation_contact and access_slot.
- **Exclusion patterns**: Sections related to cohort_training (c) and company_equipment (d) are excluded when their attributes are false.

## Execution Checklist
1. **Section a (Position & Start Date)**: Include always required fields from reference
   - Position: "Project Analyst"
   - Start Date: "2027-03-22"
2. **Section b (Contact Info)**: Include always required fields from reference
   - Contact Name: "Sam Dale"
   - Contact Email: "sam.dale@example.org"
3. **Section e (Relocation Details)**: Include when cross_city_move is true
   - Relocation Contact: "Chris Lane"
   - Relocation Deadline: "2027-03-29"
4. **Section f (Access Slot)**: Include when normally_remote is true
   - Access Slot: "2027-03-22 14:00 UTC"

## Cautions
- Avoid including sections not required by attributes (e.g., training section c when cohort_training is false)
- Ensure field values match reference data exactly (e.g., relocation_contact must be "Chris Lane", not "Jo Vale")
- Do not include sections like d (handover) when cross_city_move is true but handover_method is not explicitly required
- Verify that all required sections have correct field values before submission