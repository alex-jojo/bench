# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order data, ensuring sections are added only when required by policy or explicit attributes.

## Possible Strategies
1. Evaluate employee attributes against predefined inclusion rules
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (relocation, handover)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values
4. Exclude sections not required by attributes or policy

## Retrieved Lessons
- **Cross-City Move (true)** requires inclusion of **relocation section (e)** with fields `relocation_contact` and `relocation_deadline`
- **Support Requested (true)** necessitates inclusion of **handover section (d)** with fields `handover_method` and `handover_date`
- **Position and Start Date (section a)** are always required
- **Contact Information (section b)** is always required
- **Normally Remote (false)** does not require access slot section (f)
- **Cohort Training (false)** does not require training section (c)
- **Company Equipment (false)** does not require equipment section (e)

## Execution Checklist
1. Check if cross_city_move is true → include section e
2. Check if support_requested is true → include section d
3. Always include section a (position/start date)
4. Always include section b (contact info)
5. Verify field values match reference data
6. Call submit when all required sections are correctly included

## Cautions
- Must match section IDs and field values exactly
- Incorrect field values invalidate sections even with correct sections
- Policy prioritizes attribute-based inclusion over optional sections
- Always verify field values against reference data
- Do not include sections not required by attributes or policy

Current observations and environment feedback always override this skill.