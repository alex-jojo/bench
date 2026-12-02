# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order data, ensuring sections are included only when mandated by policy or explicit attributes.

## Possible Strategies
1. Evaluate employee attributes against predefined inclusion rules
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (handover, support-related details)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values
4. Exclude sections not required by attributes or policy

## Retrieved Lessons
- **Cross-City Move (false)**: No relocation section (e) is required
- **Support Requested (true)**: Include contact details (b) and handover method (d)
- **Normally Remote (false)**: No access slot (f) is required
- **Company Equipment (false)**: No equipment section (c) is required
- **Cohort Training (false)**: No training section (c) is required
- **Position and Start Date (a)**: Always required

## Execution Checklist
1. Check if `support_requested` is true → Include section b (contact details)
2. Check if `support_requested` is true → Include section d (handover details)
3. Check if `normally_remote` is true → Include section f (access slot) if applicable
4. Always include section a (position/start date)
5. Validate all fields match reference data
6. Submit when all required sections are included with correct values

## Cautions
- Only include sections mandated by attributes or policy
- Ensure field values match reference data exactly
- Do not include sections not required by attributes
- Policy prioritizes attribute-based inclusion over optional sections
- Current observations and environment feedback always override this skill