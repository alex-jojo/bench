# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A comprehensive framework for determining which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. **Flag Analysis**: Evaluate each of the five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine which sections are required.
2. **Section Mapping**: Map each catalog section to its applicable flag(s) based on the policy rules.
3. **Inclusion Decision**: Include sections only if their corresponding flag is true; exclude otherwise.
4. **Reference Validation**: Verify that all included sections match the reference sheet's values for the current work order.

## Retrieved Lessons
- **Flag-Driven Inclusion**: Sections are included only if their flags are true (e.g., training if `cohort_training` is true).
- **Reference Sheet Compliance**: Always verify field values against the reference sheet when including sections.
- **Policy Enforcement**: The letter must adhere to the policy's rules for section inclusion to avoid duplication or exclusion.

## Execution Checklist
- **Step 1**: Identify all catalog sections (a, b, c, d, e, f, g, etc.).
- **Step 2**: Map each section to its applicable flag(s):
  - **Section a (Position/Start Date)**: Always required.
  - **Section b (Contact Info)**: Always required.
  - **Section c (Training)**: Required if `cohort_training` is true.
  - **Section d (Handover)**: Required if `cross_city_move` is true.
  - **Section e (Relocation)**: Required if `support_requested` or `cross_city_move` is true.
  - **Section f (Access Slot)**: Required if `normally_remote` is true.
  - **Section g (Benefits)**: Required if `support_requested` is true.
- **Step 3**: Determine inclusion based on flag values:
  - In this case, all flags are false (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote` are all `false`).
  - Only sections a and b are required (always required).
- **Step 4**: Write sections a and b with the correct fields from the reference sheet:
  - **Section a**: Position = "Project Analyst", Start Date = "2027-01-11"
  - **Section b**: Contact Name = "Sam Dale", Contact Email = "sam.dale@example.org"
- **Step 5**: Submit the draft after including only sections a and b.

## Cautions
- **Flag Overrides**: If any flag were true, additional sections (c, d, e, f, g) would be included. Ensure no flags are misinterpreted.
- **No Duplicates**: Only include sections a and b; do not add other sections.
- **Field Accuracy**: Verify that all fields in sections a and b match the reference sheet's values.
- **Policy Compliance**: The letter must adhere to the policy's rules for section inclusion to avoid duplication or exclusion.
- **Submit Only Once**: Call `submit()` after all required sections are correctly included.

Current observations and environment feedback always override this skill.