# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding letter section inclusion based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cross_city_move: false`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `cross_city_move: false` → include handover section `d`).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `handover_method: desk pickup`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude training section `c`).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Abstracts the common pattern of determining required sections based on attributes.
- **multi-select-ol01-r11**: Sections `a` (position/start date), `b` (contact info), and `d` (handover) are always required.
- **multi-select-ol01-r08**: Section `d` is required when `cross_city_move` is false, regardless of `company_equipment`.

## Execution Checklist
1. **Check Attributes**: 
   - `cross_city_move: false` → Include section `d`.
   - `normally_remote: false` → Exclude section `f`.
   - `support_requested: false` → Exclude relocation sections `e`.
2. **Map Sections**: 
   - Section `a` (position/start date) is always required.
   - Section `b` (contact info) is always required.
   - Section `d` (handover) is required when `cross_city_move` is false.
3. **Validate Fields**: 
   - Section `a`: `position: Project Analyst`, `start_date: 2027-01-11`.
   - Section `b`: `contact_name: Sam Dale`, `contact_email: sam.dale@example.org`.
   - Section `d`: `handover_method: desk pickup`, `handover_date: 2027-01-09`.
4. **Submit**: Call `submit()` after verifying all required sections are included with correct fields.

## Cautions
- Current observation and environment feedback override predefined rules.
- Ensure all section fields are validated against the reference sheet before submission.
- Relocation sections (e.g., `e`) are excluded when `support_requested` is false, even if `cross_city_move` is false.
- Section `f` (access slot) is excluded when `normally_remote` is false.