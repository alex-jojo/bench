# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Section Inclusion for Onboarding Letters

## Possible Strategies
Evaluate employee attributes and work order flags to determine required sections, then populate fields with reference data.

## Retrieved Lessons
- Use cohort_training and company_equipment flags to determine training and equipment sections
- Include relocation sections if cross_city_move is true and support_requested is true
- Add remote work details if normally_remote is true

## Execution Checklist
1. **Attribute Evaluation**:
   - Check `cohort_training`: true → include section `c` (training)
   - Check `company_equipment`: true → include section `d` (handover)
   - Check `cross_city_move`: false and `support_requested`: false → exclude section `e` (relocation)
   - Check `normally_remote`: false → exclude section `f` (access slot)

2. **Section Mapping**:
   - Always include section `a` (position/start date)
   - Always include section `b` (contact info)

3. **Field Validation**:
   - Section `a`: position = "Project Analyst", start_date = "2027-02-01"
   - Section `b`: contact_name = "Alex Reed", contact_email = "alex.reed@example.org"
   - Section `c`: training_session = "TR-7317", training_date = "2027-02-04"
   - Section `d`: handover_method = "desk pickup", handover_date = "2027-01-29"

4. **Duplicate Check**:
   - Ensure each section is included exactly once

5. **Exclusion Logic**:
   - Exclude sections when attributes do not trigger inclusion

## Cautions
- Only include sections that match attribute criteria
- Verify field values against reference data
- Avoid duplicate sections
- Relocation sections are required only when `cross_city_move` and `support_requested` are true
- Benefits sections are included only if `company_equipment` is true, as per the reference

Current observations and environment feedback always override this skill.