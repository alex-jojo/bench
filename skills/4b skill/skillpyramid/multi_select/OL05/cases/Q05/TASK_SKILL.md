# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes such as cohort training, remote work status, and relocation needs.

## Possible Strategies
1. Evaluate the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections.
2. Include sections based on the following rules:
   - **Always required**: Position/start_date (section a), contact info (section b).
   - **Conditional on attributes**:
     - `cohort_training` → Training session (section c).
     - `normally_remote` → Access slot (section f).
3. Exclude sections not explicitly required by the attributes.

## Retrieved Lessons
- **Cohort training (true)**: Include section c (training session).
- **Normally remote (true)**: Include section f (access slot).
- **Always required**: Sections a and b are included regardless of attributes.

## Execution Checklist
- **Section a**: Include position and start date from reference data.
- **Section b**: Include contact name and email from reference data.
- **Section c**: Include training session and date if `cohort_training` is true.
- **Section f**: Include access slot if `normally_remote` is true.

## Cautions
- Ensure sections are only included if their required attributes are true.
- Avoid duplicates or missing sections that could affect task_success.
- Verify field values match the reference data.