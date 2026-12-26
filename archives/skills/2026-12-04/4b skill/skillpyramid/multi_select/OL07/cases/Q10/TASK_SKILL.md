# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, then map reference data to section fields.

## Possible Strategies
1. **Always Required Sections**: Sections a (position/start date) and b (contact info) are always required.
2. **Conditional Sections**: 
   - Section c (training) is required if `cohort_training` is true.
   - Section e (relocation) is required if `support_requested` is true.
3. **Attribute Mapping**: Map reference data to section fields based on the work order's flags and attributes.

## Retrieved Lessons
- **Always Required**: Sections a and b are always included (position/start date, contact info).
- **Conditional Inclusion**: 
  - `cohort_training: true` → include section c (training details).
  - `support_requested: true` → include section e (relocation details).
- **Excluded Sections**: 
  - `company_equipment: false` → section d (handover method) is not included.
  - `normally_remote: false` → section f (access slot) is not included.

## Execution Checklist
1. **Check Flags**: 
   - If `cohort_training` is true, include section c.
   - If `support_requested` is true, include section e.
2. **Map Reference Data**: 
   - Section a: position and start date from reference.
   - Section b: contact name and email from reference.
   - Section c: training session and date from reference.
   - Section e: relocation contact and deadline from reference.
3. **Validate Fields**: Ensure all fields in included sections match the reference data exactly.
4. **Submit**: Call `submit()` after including all required sections with correct fields.

## Cautions
- Ensure field values strictly match reference data.
- Avoid duplicate sections.
- Verify attribute dependencies before inclusion.
- If a section is excluded due to a flag, ensure no alternative policies or attributes trigger it.
- Current observations and environment feedback always override this skill.