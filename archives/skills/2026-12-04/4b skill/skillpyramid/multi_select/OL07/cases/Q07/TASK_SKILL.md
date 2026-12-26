# Onboarding Letter Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, particularly for cross-city moves.

## Possible Strategies
1. **Always Required Sections**: Sections a (position/start date) and b (contact info) are always required.
2. **Conditional Sections**: 
   - Section d (handover method/date) is required if `cross_city_move` is true.
   - Section e (relocation details) is required if `support_requested` is true.
   - Section f (access slot) is required if `normally_remote` is true.
3. **Excluded Sections**: Sections c (training) and e (relocation) are excluded if their respective flags are false.

## Retrieved Lessons
- **Always Required**: Sections a and b are always included, as confirmed by the reference data.
- **Cross-City Move**: Section d is included when `cross_city_move` is true, as evidenced by the reference data's handover method and date.
- **Support Requested**: Section e is excluded when `support_requested` is false, aligning with the policy's exclusion criteria.
- **Normally Remote**: Section f is excluded when `normally_remote` is false, as per the reference data.

## Execution Checklist
- **Check Attributes**: 
  - `cross_city_move` is true → include section d.
  - `support_requested` is false → exclude section e.
  - `normally_remote` is false → exclude section f.
- **Map Fields**: Use reference data for position, start date, contact info, handover method, and date.
- **Submit**: Call `submit()` after including sections a, b, and d with correct fields.

## Cautions
- Cross-city moves may require relocation sections even if `support_requested` is false. Verify field values against reference data before submission.
- Ensure no duplicate sections are added. Only include sections required by the policy and attributes.
- If `company_equipment` is true, section d is included regardless of `cross_city_move`, but this case is untested and requires confirmation.