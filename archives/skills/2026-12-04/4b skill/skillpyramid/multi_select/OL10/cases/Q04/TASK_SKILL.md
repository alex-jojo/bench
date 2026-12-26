# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A comprehensive framework for determining which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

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
- **Attribute-Based Section Evaluation**: Use flags to determine required sections (e.g., cohort_training → section c).
- **Flag-Driven Inclusion**: Sections are included only if their flags are true.
- **Reference Sheet Compliance**: All fields for included sections must match the reference sheet.

## Execution Checklist
1. **Check Flags**:
   - `cohort_training` is true → include section c.
   - `cross_city_move` is false → exclude section d.
   - `support_requested` is false → exclude section e and g.
   - `normally_remote` is false → exclude section f.
2. **Write Required Sections**:
   - **Section a**: Position = "Project Analyst", Start Date = "2027-02-01".
   - **Section b**: Contact Name = "Alex Reed", Contact Email = "alex.reed@example.org".
   - **Section c**: Training Session = "TR-7317", Training Date = "2027-02-04".
3. **Submit**:
   - Call `submit()` after verifying all required sections are included once with correct fields.

## Cautions
- **Field Accuracy**: Ensure all fields match the reference sheet values.
- **No Duplicates**: Each section must appear exactly once.
- **Flag Compliance**: Exclude sections not required by flags (e.g., relocation if `support_requested` is false).
- **Policy Adherence**: Always follow the policy's rules for section inclusion.
- **Environment Feedback**: Current observations override the skill's recommendations.