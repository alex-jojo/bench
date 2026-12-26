# Onboarding Letter Section Inclusion Policy Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections of an onboarding letter are required based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work order flags.

## Possible Strategies
1. Map attributes to required sections using the reference sheet values and policy rules.
2. Validate section fields against the work order data.
3. Use the `write_section` tool to append required sections with correct fields.
4. Submit the completed letter when all required sections are included with correct values.

## Retrieved Lessons
- **Always required**: Position/start_date (section a), contact info (section b).
- **Conditional on attributes**:
  - `cohort_training` → Training session (section c).
  - `cross_city_move` → Handover method/date (section d), relocation contact/deadline (section e).
  - `support_requested` → Relocation contact/deadline (section e).
  - `normally_remote` → Access slot (section f).
  - `company_equipment` → Equipment details (section g, but not included in this work order).
- **Excluded if attributes are false**: Sections related to attributes not met.

## Execution Checklist
1. **Evaluate attributes**:
   - `cohort_training`: true → include section c.
   - `cross_city_move`: true → include sections d and e.
   - `support_requested`: true → include section e.
   - `normally_remote`: true → include section f.
   - `company_equipment`: true → no required section (section g not included).

2. **Write sections**:
   - **Section a**: Position = "Project Analyst", Start Date = "2027-03-29".
   - **Section b**: Contact Name = "Robin Hale", Contact Email = "robin.hale@example.org".
   - **Section c**: Training Session = "TR-6964", Training Date = "2027-03-30".
   - **Section d**: Handover Method = "courier delivery", Handover Date = "2027-03-29".
   - **Section e**: Relocation Contact = "Jo Vale", Relocation Deadline = "2027-04-05".
   - **Section f**: Access Slot = "2027-03-29 14:00 UTC".

3. **Submit**:
   - Ensure no duplicate sections.
   - Confirm all required sections are included with correct fields.
   - Call `submit()` when the draft contains exactly one copy of every required section with correct values.

## Cautions
- **Attribute-to-section mapping**: Ensure alignment with reference sheet values. For example, `cross_city_move` triggers sections d and e, but `support_requested` alone does not require section e unless `cross_city_move` is true.
- **Field validation**: Verify that all fields match the work order data exactly (e.g., "TR-6964" for training session, "2027-04-05" for relocation deadline).
- **Policy adherence**: Sections are included only when explicitly required by attributes, not all referenced fields. For example, `company_equipment` does not trigger section g in this work order.
- **Duplicate check**: Avoid adding duplicate sections, as this results in task failure.
- **Unresolved cases**: The policy may not cover all scenarios (e.g., benefit_name not included despite being in the reference data). Prioritize the fixed policy rules over untested factors.