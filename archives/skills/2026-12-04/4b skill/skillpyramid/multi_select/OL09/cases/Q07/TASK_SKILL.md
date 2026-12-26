# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring sections are included only when mandated by policy or explicit attributes.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the employee's attributes (cross_city_move, cohort_training, company_equipment, support_requested, normally_remote) and work order flags.
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (relocation, handover, training)
   - Conditional inclusion based on up to two attributes

## Retrieved Lessons
- **Cross-City Move (true)**: Include section e (relocation info) with fields `relocation_contact` and `relocation_deadline`.
- **Support Requested (false)**: Exclude section c (equipment) and section d (handover method) unless explicitly required by other attributes.
- **Normally Remote (false)**: Exclude section f (access slot) unless required by other attributes.
- **Position and Contact Info (sections a and b)**: Always required regardless of attributes.

## Execution Checklist
1. Check if `cross_city_move` is true → Include section e with relocation details.
2. Check if `support_requested` is true → Include section d (handover method) if required.
3. Check if `normally_remote` is true → Include section f (access slot) if required.
4. Always include sections a (position/start date) and b (contact info).
5. Validate that all required sections are included exactly once with correct field values.
6. Exclude sections not required by attributes or policy.

## Cautions
- Avoid including sections that don't match any attribute criteria.
- Ensure field values align with work order data.
- Verify that all required sections are present in the final draft.
- If `support_requested` is false, exclude section d (handover method) unless explicitly required by other attributes.
- If `normally_remote` is false, exclude section f (access slot) unless required by other attributes.
- Always include sections a and b regardless of attributes.

Current observations and environment feedback always override this skill.