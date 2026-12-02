# Onboarding Letter Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including the required sections based on employee attributes and work order flags.

## Possible Strategies
1. Identify required sections using the inclusion policy.
2. Use the reference data to fill in field values.
3. Submit the draft once all required sections are correctly included.

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a), contact info (section b).
- **Conditional inclusion**: Handover method/date (section d) when `cross_city_move` is false.
- **Excluded if attributes are false**: Sections related to attributes not met (e.g., no cross-city move → no relocation sections).

## Execution Checklist
1. **Section a (Position & Start Date)**:
   - Field: position → "Design Assistant"
   - Field: start_date → "2027-03-01"
   - Use `write_section("a", {"position": "Design Assistant", "start_date": "2027-03-01"})`

2. **Section b (Contact Info)**:
   - Field: contact_name → "Casey Moss"
   - Field: contact_email → "casey.moss@example.org"
   - Use `write_section("b", {"contact_name": "Casey Moss", "contact_email": "casey.moss@example.org"})`

3. **Section d (Handover Method & Date)**:
   - Field: handover_method → "desk pickup"
   - Field: handover_date → "2027-02-27"
   - Use `write_section("d", {"handover_method": "desk pickup", "handover_date": "2027-02-27"})`

4. **Submit**:
   - Call `submit()` after all required sections are correctly included.

## Cautions
- Ensure field values match the reference data.
- Avoid duplicates or missing sections.
- Cross-verify with work order flags and employee attributes.
- Current observations and environment feedback always override this skill.