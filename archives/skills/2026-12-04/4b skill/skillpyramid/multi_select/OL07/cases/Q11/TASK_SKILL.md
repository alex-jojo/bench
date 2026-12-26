# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring correct field values from the reference data.

## Possible Strategies
1. **Always Required Sections**: Sections a (position/start date) and b (contact info) are always required.
2. **Conditional Sections**: 
   - Section e (relocation) is required if `cross_city_move` is true, regardless of `support_requested`.
   - Section f (access slot) is required if `normally_remote` is true.
3. **Excluded Sections**: 
   - Section d (handover method) is excluded if `cross_city_move` is true, even if `company_equipment` is true.
   - Section c (training) is excluded if `cohort_training` is false.

## Retrieved Lessons
- **multi-select-ol07-r03**: Work order attribute-based section inclusion. If `cross_city_move` is true, section e is included.
- **multi-select-ol07-r15**: Section inclusion rules with attribute dependencies. `normally_remote` true requires section f.
- **multi-select-ol07-r11**: Attribute-driven section selection strategy. Always required sections a and b are included.

## Execution Checklist
1. **Always Required**: Include sections a and b with fields from reference data.
2. **Conditional Inclusion**: 
   - If `cross_city_move` is true, include section e (relocation details).
   - If `normally_remote` is true, include section f (access slot).
3. **Exclusions**: 
   - Do not include section d if `cross_city_move` is true.
   - Do not include section c if `cohort_training` is false.
4. **Field Validation**: Ensure all fields in included sections match the reference data exactly.

## Cautions
- Avoid including sections not required by any attribute combination.
- Ensure field values match reference data exactly. 
- If `support_requested` is false but `cross_city_move` is true, section e is still required based on the move, not the support request.
- Section d is excluded even if `company_equipment` is true when `cross_city_move` is true.