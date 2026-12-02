# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable framework for evaluating employee attributes to determine required onboarding letter sections, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (true/false) to determine section inclusion criteria.
2. **Section Inclusion Rules**:
   - **Always required**: position/start_date (a), contact_name/contact_email (b)
   - **Conditional inclusion**: relocation (e) when support_requested = true
   - **Exclusion**: relocation (e) when cross_city_move = true and support_requested = false
3. **Policy Enforcement**:
   - Include each required section exactly once
   - Verify all fields match reference values
   - Exclude sections not mandated by attributes

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Defines inclusion criteria based on attribute combinations
- **multi-select-ol03-r11**: Attributes cross_city_move = true and support_requested = false require sections a, b, f
- **multi-select-ol03-r19**: Attributes support_requested = true require sections e (relocation)

## Execution Checklist
1. **Check attributes**: cross_city_move = true, support_requested = true
2. **Include always required sections**: a (position/start_date), b (contact_name/contact_email)
3. **Include conditional sections**: e (relocation_contact/relocation_deadline)
4. **Verify fields**:
   - Section a: position = "Project Analyst", start_date = "2027-03-08"
   - Section b: contact_name = "Alex Reed", contact_email = "alex.reed@example.org"
   - Section e: relocation_contact = "Jo Vale", relocation_deadline = "2027-03-15"
5. **Submit** when all required sections are correctly included

## Cautions
- Ensure sections are only included when required by the policy
- Verify all field values match reference data
- Avoid duplicate sections (same ID with identical fields)
- Policy overrides attribute-based rules when conflicting
- Current observations and environment feedback always override this skill