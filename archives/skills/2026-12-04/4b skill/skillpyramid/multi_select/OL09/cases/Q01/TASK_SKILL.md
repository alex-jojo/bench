# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Guides the inclusion of onboarding letter sections based on employee attributes, ensuring sections are added only when required by policy or explicit attributes.

## Possible Strategies
Evaluate each section against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion. Sections are required if any attribute applies. The reference sheet provides values for all sections, including those not required by attributes.

## Retrieved Lessons
- **Attribute-Based Policy**: Sections are required if any attribute applies. Always-required sections (like position/start date) are included regardless of attributes.
- **Flag-Driven Inclusion**: Sections like training (cohort_training), relocation (cross_city_move), and access slot (normally_remote) are included based on specific flags.
- **Reference Data Priority**: Even if attributes are false, sections in the reference data are included if they are always required.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` from reference data.
2. **Section b (Contact Info)**: Required if `support_requested` is true. Include `contact_name` and `contact_email` from reference data.
3. **Section c (Training Session)**: Required if `cohort_training` is true. Include `training_session` and `training_date` from reference data.
4. **Section d (Relocation Info)**: Required if `cross_city_move` is true. Include `relocation_contact` and `relocation_deadline` from reference data.
5. **Section f (Access Slot)**: Required if `normally_remote` is true. Include `access_slot` from reference data.
6. **Section e (Benefit Name)**: Required if `normally_remote` is true. Include `benefit_name` from reference data.
7. **Section x (Referral Code)**: Required if `support_requested` is true. Include `referral_code` from reference data.

**Check for Attribute Matches**:
- If `cohort_training` is true, include section c.
- If `cross_city_move` is true, include section d.
- If `normally_remote` is true, include sections f and e.
- If `support_requested` is true, include sections b and x.

**Validate Fields**:
- Ensure all fields match the reference data exactly.
- Exclude sections not required by attributes or policy.

## Cautions
- Ensure all sections are checked against attributes, even if attributes are false.
- Use reference sheet values for fields, not just attributes.
- Avoid including sections not required by attributes or policy.
- If attributes are false, only include always-required sections (like a and b).