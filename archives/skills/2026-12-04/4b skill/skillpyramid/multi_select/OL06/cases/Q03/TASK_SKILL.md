# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order flags and employee attributes.

## Possible Strategies
Evaluate each catalog section's requirements against the work order flags and employee attributes to determine inclusion. Use the following rules:
- **Section a (Position & Start Date)**: Always required.
- **Section b (Contact Info)**: Always required.
- **Section f (Access Slot)**: Required when `normally_remote` is false.
- **Section x (Referral Code)**: Required when `referral_code` is present in the reference data.

## Retrieved Lessons
- **multi-select-ol06-r18**: Sections a, b, d, e are included when `support_requested` is true. In this case, `support_requested` is false, so these sections are excluded.
- **multi-select-ol06-r07**: Sections a, b, d, e are required based on attributes. Here, `cross_city_move` is false, so section d is excluded.
- **multi-select-ol06-r14**: Section x (referral code) is included when `referral_code` is present. In this case, it is included.

## Execution Checklist
1. **Section a**: Include position and start date from reference data.
2. **Section b**: Include contact name and email from reference data.
3. **Section f**: Include access slot from reference data (since `normally_remote` is false).
4. **Section x**: Include referral code from reference data (since it is present).

## Cautions
- Avoid adding sections not required by flags.
- Ensure field values match reference data exactly.
- Verify section order doesn't affect validity.
- Check that all required sections are included and no extra sections are added.