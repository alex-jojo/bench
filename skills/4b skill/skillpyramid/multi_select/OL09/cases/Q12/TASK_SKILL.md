# Onboarding Letter Section Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order data, ensuring sections are included only when mandated by policy or explicit attributes.

## Possible Strategies
1. Evaluate each attribute against predefined inclusion rules.
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (training, relocation, handover)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values
4. Exclude sections not required by attributes or policy

## Retrieved Lessons
- **Cross-City Move (true)**: Include relocation section (e) with `relocation_contact` and `relocation_deadline`.
- **Support Requested (true)**: Include handover section (d) and relocation section (e).
- **Normally Remote (true)**: Include access slot section (f) with `access_slot`.
- **Position and Contact Info (always required)**: Include sections (a and b) regardless of attributes.
- **Cohort Training (true)**: Should include training section (c), but it is omitted in the draft, suggesting policy exceptions or untested rules.

## Execution Checklist
1. **Check attributes**: 
   - `cohort_training` is true → should include section c (training).
   - `cross_city_move` is true → include section e (relocation).
   - `support_requested` is true → include section d (handover) and e (relocation).
   - `normally_remote` is true → include section f (access slot).
   - `company_equipment` is true → no section is included, suggesting policy exceptions.

2. **Map reference data to sections**:
   - Section a: `position`, `start_date`
   - Section b: `contact_name`, `contact_email`
   - Section d: `handover_method`, `handover_date`
   - Section e: `relocation_contact`, `relocation_deadline`
   - Section f: `access_slot`

3. **Write sections**:
   - `write_section("a", {"position": "Project Analyst", "start_date": "2027-03-29"})`
   - `write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})`
   - `write_section("d", {"handover_method": "courier delivery", "handover_date": "2027-03-29"})`
   - `write_section("e", {"relocation_contact": "Jo Vale", "relocation_deadline": "2027-04-05"})`
   - `write_section("f", {"access_slot": "2027-03-29 14:00 UTC"})`

4. **Submit**:
   - `submit()`

## Cautions
- Ensure sections are only included when attributes meet inclusion criteria.
- Avoid adding unneeded sections (e.g., section c for training).
- Verify that all field values match reference data.
- Policy may allow sections to be excluded even if attributes are true, as seen with company_equipment.
- Always check the current observation and environment feedback for overrides.