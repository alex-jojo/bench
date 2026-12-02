# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags.

## Possible Strategies
1. **Always Required Sections**: Sections a (position/start date) and b (contact info) are always required.
2. **Conditional Required Sections**: 
   - Section e (relocation details) is included if `cross_city_move` is true or `support_requested` is true.
   - Section f (access slot) is included if `normally_remote` is true.
3. **Excluded Sections**: Sections c (training) and d (handover) are excluded based on the current attributes.

## Retrieved Lessons
- **Always Required**: Sections a and b are always included.
- **Conditional Inclusion**: Section e is included if `cross_city_move` or `support_requested` is true. Section f is included if `normally_remote` is true.
- **Excluded**: Sections c and d are excluded when their respective attributes are false.

## Execution Checklist
1. **Check Section a**: Always include position and start date.
2. **Check Section b**: Always include contact name and email.
3. **Check Section e**: Include relocation details if `cross_city_move` is true or `support_requested` is true.
4. **Check Section f**: Include access slot if `normally_remote` is true.
5. **Exclude Sections c and d**: Do not include training or handover sections if their attributes are false.

## Cautions
- Ensure sections are only included when their criteria are met.
- Avoid adding sections that don't apply to the current profile.
- Verify that all included sections have the correct fields based on the work order data.