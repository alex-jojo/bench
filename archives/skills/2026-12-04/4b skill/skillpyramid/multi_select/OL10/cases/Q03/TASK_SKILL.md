# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A policy-driven framework for determining which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. **Evaluate Flags**: Check each attribute (e.g., support_requested, cross_city_move) to determine required sections.
2. **Apply Rules**:
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section c (Training)**: Required if `cohort_training` is true.
   - **Section d (Handover)**: Required if `cross_city_move` is true.
   - **Section e (Relocation)**: Required if `support_requested` or `cross_city_move` is true.
   - **Section f (Access Slot)**: Required if `normally_remote` is true.
   - **Section g (Benefits)**: Required if `support_requested` is true.
3. **Exclude Unneeded Sections**: Sections not required by flags (e.g., training if `cohort_training` is false) are omitted.
4. **Validate Sections**: Ensure no duplicates, correct fields, and alignment with the reference sheet.

## Retrieved Lessons
- **Attribute-Based Section Selection**: Use flags to determine required sections (e.g., cohort_training for training, cross_city_move for handover).
- **Reference Sheet Compliance**: Always use reference sheet values for fields of included sections.
- **Flag-Driven Inclusion**: Sections are included only if their flags are true.

## Execution Checklist
- **Check Flags**: Confirm `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote` values.
- **Identify Required Sections**: Based on flags, determine which sections (a, b, c, d, e, f, g) are required.
- **Write Sections**: For each required section, map reference sheet fields to the section's required fields.
- **Submit**: Call `submit()` once all required sections are included with correct fields.

## Cautions
- **Field Accuracy**: Ensure all fields in included sections match the reference sheet exactly.
- **No Duplicates**: Each section must appear exactly once.
- **Flag Compliance**: Only include sections if their corresponding flags are true.
- **Policy Adherence**: The letter must adhere to the policy's rules for section inclusion.
- **Environment Feedback**: Current observations and environment feedback always override this skill.