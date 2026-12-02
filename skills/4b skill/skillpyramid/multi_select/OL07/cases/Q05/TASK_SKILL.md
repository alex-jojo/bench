# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required onboarding letter sections based on employee attributes and work order flags, ensuring all fields match the reference data.

## Possible Strategies
1. **Always Required Sections**: Include sections a (position/start date) and b (contact info) regardless of attributes.
2. **Conditional Sections**: 
   - Include section c (training) if `cohort_training` is true.
   - Include section f (access slot) if `normally_remote` is true.
3. **Excluded Sections**: 
   - Exclude section d (handover) if `cross_city_move` is false and `support_requested` is false.
   - Exclude section e (relocation) if `cross_city_move` is false.

## Retrieved Lessons
- **Cohort Training**: Include section c when `cohort_training` is true.
- **Normally Remote**: Include section f when `normally_remote` is true.
- **Always Required**: Sections a and b are always included.
- **Exclusion Rules**: Sections d and e are excluded when their triggering attributes are false.

## Execution Checklist
1. **Section a**: Include position and start date from reference data.
2. **Section b**: Include contact name and email from reference data.
3. **Section c**: Include training session and date if `cohort_training` is true.
4. **Section f**: Include access slot if `normally_remote` is true.
5. **Submit**: Call `submit()` after all required sections are correctly populated.

## Cautions
- Ensure sections are only included if they match two or fewer attributes.
- Verify field values match the reference data exactly.
- Do not include sections for attributes that are false (e.g., `cross_city_move` is false, so section d is excluded).
- Current observations and environment feedback always override this skill.