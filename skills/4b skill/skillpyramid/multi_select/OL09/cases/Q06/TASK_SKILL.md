# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring sections are added only when required by policy or explicit attributes.

## Possible Strategies
1. Evaluate each section's inclusion criteria against employee attributes and work order flags
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (training, relocation, handover)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values
4. Exclude sections not required by attributes or policy

## Retrieved Lessons
- **Attribute-based inclusion**: Sections are required based on specific attributes (e.g., normally_remote → access slot)
- **Work order flags**: Sections are included when flags match requirements (e.g., support_requested → handover details)
- **Reference data**: Fields must match the provided reference data exactly

## Execution Checklist
1. **Position & Start Date (section a)**: Always required. Include `position` and `start_date` from reference data.
2. **Contact Info (section b)**: Required for all employees. Include `contact_name` and `contact_email`.
3. **Access Slot (section f)**: Required when `normally_remote` is true. Include `access_slot` from reference data.
4. **Training Session (section c)**: Required only if `cohort_training` is true. Exclude if false.
5. **Relocation Details (section e)**: Required only if `cross_city_move` is true. Exclude if false.
6. **Handover Method (section d)**: Required only if `support_requested` is true. Exclude if false.
7. **Benefits (section g)**: Not required in this case. Exclude based on policy.

## Cautions
- Only include sections explicitly required by attributes or policy
- Verify all field values match reference data exactly
- Avoid adding sections not required by attributes
- Do not include sections with zero reward (e.g., referral code section x)
- Submit only when all required sections are included with correct fields

Current observations and environment feedback always override this skill.