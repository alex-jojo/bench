# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
1. Check the `support_requested` fact: if true, include section e (Relocation support).
2. Check the `normally_remote` fact: if false, exclude section f (Remote access).
3. Check the `cohort_training` fact: if false, exclude section c (Training schedule).
4. Check the `company_equipment` fact: if false, exclude section d (Equipment handover).
5. Check the `cross_city_move` fact: if false, but `support_requested` is true, still include section e.
6. Include section b (Onboarding contact) for onboarding coordination.

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true, regardless of `cross_city_move`.
- **Onboarding contact (b)** is implied by the need for onboarding coordination.
- **Remote access (f)** is not required if `normally_remote` is false.
- **Training schedule (c)** and **equipment handover (d)** are excluded based on their respective facts.

## Execution Checklist
- Check `support_requested` is true → add section e.
- Check `normally_remote` is false → exclude section f.
- Check `cohort_training` is false → exclude section c.
- Check `company_equipment` is false → exclude section d.
- Check `cross_city_move` is false but `support_requested` is true → still add section e.
- Add section b for onboarding contact.

## Cautions
- Policy requires independent verification of section applicability beyond option names.
- Ensure no duplicate or extraneous sections are added.
- Always align with the employee's profile facts and policy guidelines.