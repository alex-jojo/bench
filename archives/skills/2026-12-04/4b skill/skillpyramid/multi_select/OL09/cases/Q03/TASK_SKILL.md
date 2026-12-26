# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring sections are included only when mandated by policy or explicit attributes.

## Possible Strategies
1. Evaluate each attribute (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against the company's fixed policy.
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (training, relocation, handover)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values
4. Exclude sections not required by attributes or policy

## Retrieved Lessons
- **Cross-City Move (true)**: Include relocation section (e) with relocation_contact and relocation_deadline
- **Normally Remote (true)**: Include access slot section (f) with access_slot
- **Position and Start Date (section a)**: Always required
- **Contact Information (section b)**: Always required
- **Support Requested (true)**: Include handover method (d) and relocation (e)
- **Company Equipment (true)**: Not explicitly required when support_requested is false

## Execution Checklist
1. Check work_order flags for cross_city_move, support_requested, normally_remote, etc.
2. Include section a (position/start date) with reference values
3. Include section b (contact info) with reference values
4. If cross_city_move is true, include section e (relocation) with reference values
5. If support_requested is true, include section d (handover) with reference values
6. If normally_remote is true, include section f (access slot) with reference values
7. Validate all included sections have correct field values from reference data
8. Submit when all required sections are included with correct fields

## Cautions
- Only include sections required by attributes or policy
- Ensure field values match reference data exactly
- Avoid duplicate sections
- Policy prioritizes attribute-based inclusion over optional sections
- Current observations and environment feedback always override this skill