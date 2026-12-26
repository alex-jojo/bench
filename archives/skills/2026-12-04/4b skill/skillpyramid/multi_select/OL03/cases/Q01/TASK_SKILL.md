# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding letter sections based on employee attributes and work order data, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine section inclusion.
2. **Section Inclusion Rules**:
   - **Always Required**: Position/start_date (section `a`), contact info (section `b`).
   - **Conditional Inclusion**: Access slot (section `f`) when provided in the work order.
   - **Exclusion**: Relocation sections (d, e) when `cross_city_move` is false and `support_requested` is false.
3. **Policy Enforcement**: Include only sections with relevant data in the reference, avoid duplicates, and ensure field accuracy.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Sections `a` and `b` are always required. Section `f` is included if an access slot is provided.
- **multi-select-ol03-r11**: When `cross_city_move` is false and `support_requested` is false, sections `a`, `b`, and `f` are included.
- **multi-select-ol03-r15**: Section `f` (access slot) is included if the work order provides it, regardless of attributes.

## Execution Checklist
1. **Check Attributes**:
   - `cohort_training`: false → Training section (`c`) excluded.
   - `company_equipment`: false → No equipment-related sections required.
   - `cross_city_move`: false → Relocation sections (`d`, `e`) excluded.
   - `support_requested`: false → Relocation sections (`d`, `e`) excluded.
   - `normally_remote`: false → Access slot section (`f`) included if provided.

2. **Verify Reference Data**:
   - Section `a`: position = "Project Analyst", start_date = "2027-01-11".
   - Section `b`: contact_name = "Sam Dale", contact_email = "sam.dale@example.org".
   - Section `f`: access_slot = "2027-01-11 11:00 UTC".

3. **Write Sections**:
   - Use `write_section(section, fields)` for each required section with exact reference values.
   - Avoid duplicates and ensure all fields match the reference.

4. **Submit**:
   - Call `submit()` after appending all required sections with correct fields.

## Cautions
- **Section Exclusion**: Relocation sections (`d`, `e`) are excluded when `cross_city_move` is false and `support_requested` is false.
- **Field Accuracy**: All fields must match the reference data exactly; mismatches result in task failure.
- **Duplicate Avoidance**: Only include each section once; duplicates earn zero credit.
- **Policy Compliance**: Section inclusion depends solely on attributes and reference data, not on employee requests.

Current observations and environment feedback always override this skill.