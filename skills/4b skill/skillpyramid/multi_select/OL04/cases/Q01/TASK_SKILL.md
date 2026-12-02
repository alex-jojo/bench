# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for evaluating employee attributes and work order data to include/exclude onboarding letter sections, ensuring compliance with policy and reference data.

## Possible Strategies
1. **Evaluate employee attributes** (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against catalog inclusion rules.
2. **Map attributes to section requirements** using reference data:
   - **Section `a` (Position & Start Date)**: Always required.
   - **Section `b` (Contact Info)**: Always required.
   - **Section `x` (Referral Code)**: Required based on reference data, even if not tied to attributes.
3. **Exclude sections not mandated by attributes or reference data** (e.g., training, relocation, handover, access slot, benefits).
4. **Validate field values** against the work order and reference catalog.

## Retrieved Lessons
- **Always required sections**: `a` (position/start_date), `b` (contact details), and `x` (referral_code) based on reference data and policy.
- **Excluded sections**: `c` (training), `d` (handover), `e` (relocation), `f` (access slot), `g` (benefits) due to attribute values (all false except `x`).
- **Policy alignment**: Sections are included only if explicitly required by attributes or reference data.

## Execution Checklist
- **Section `a`**: Include `position` and `start_date` from reference data.
- **Section `b`**: Include `contact_name` and `contact_email` from reference data.
- **Section `x`**: Include `referral_code` from reference data.
- **Exclude**: All other sections (c, d, e, f, g) based on attribute values and reference rules.

## Cautions
- **Attribute evaluation**: Ensure all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are checked against the work order.
- **Field validation**: Verify that all included sections have correct field values from the reference data.
- **No duplicates**: Only include each required section once.
- **Policy compliance**: Follow the fixed policy for section inclusion, even if reference data includes optional sections.

Current observations and environment feedback always override this skill.