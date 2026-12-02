# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for including onboarding letter sections based on employee attributes (e.g., normally_remote, cohort_training) and reference data, ensuring compliance with policy and correct field values.

## Possible Strategies
1. **Always Required Sections**: Include sections for position/start date (a) and contact info (b) regardless of attributes.
2. **Attribute-Driven Sections**: Include training (c) if `cohort_training` is true, relocation (e) if `support_requested` is true, and access slot (f) if `normally_remote` is true.
3. **Exclude Unnecessary Sections**: Omit sections for handover method (d) if `cross_city_move` is false, and benefit name (d) if not tied to attributes.

## Retrieved Lessons
- **Always Required**: Sections a (position/start date) and b (contact info) are mandatory.
- **Attribute-Driven**: Section f (access slot) is required when `normally_remote` is true.
- **Excluded by Flags**: Sections c (training) and e (relocation) are excluded due to `cohort_training` and `support_requested` being false.
- **Unresolved**: Section x (referral code) and d (benefit name) are untested and not included based on current flags.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always include. Use `position` and `start_date` from reference.
2. **Section b (Contact Info)**: Always include. Use `contact_name` and `contact_email` from reference.
3. **Section f (Access Slot)**: Include if `normally_remote` is true. Use `access_slot` from reference.
4. **Verify Fields**: Ensure all fields match the work order and reference data.
5. **Submit**: Call `submit()` after including all required sections.

## Cautions
- **No Duplicates**: Ensure each required section appears exactly once.
- **Field Accuracy**: Verify all field values align with the work order and reference data.
- **Policy Compliance**: Follow the fixed policy for section inclusion based on attributes, not ambiguous or untested alternatives.
- **Unresolved Cases**: Section x (referral code) and d (benefit name) remain unverified and should be excluded unless explicitly required by attributes.

Current observations and environment feedback always override this skill.