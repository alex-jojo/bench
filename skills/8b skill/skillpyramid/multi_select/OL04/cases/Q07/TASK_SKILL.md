# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring compliance with section inclusion rules and field accuracy.

## Possible Strategies
1. Identify always-required sections (Section a and b) and conditional sections based on attributes.
2. Extract field values from work_order.reference.
3. Write sections using write_section tool.
4. Submit the completed letter.

## Retrieved Lessons
- **Always Required Sections**: Section a (Position & Start Date) and Section b (Contact Name & Email) are mandatory in all cases.
- **Conditional Sections**: Section e (Relocation Contact & Deadline) may require special attention if cross_city_move is true and support_requested is false, though policy specifies it depends on support_requested. Current observation shows support_requested is false, so Section e is not required.
- **Field Accuracy**: All included sections must match reference data exactly (e.g., dates, names).

## Execution Checklist
1. **Check Attributes**: Confirm cross_city_move is true, and other attributes (cohort_training, company_equipment, support_requested, normally_remote) are false.
2. **Write Section a**: Use position "Project Analyst" and start_date "2027-02-22".
3. **Write Section b**: Use contact_name "Robin Hale" and contact_email "robin.hale@example.org".
4. **Validate Sections**: Ensure no extra sections are added and fields match reference data exactly.
5. **Submit Letter**: Call submit() after writing all required sections.

## Cautions
- **Field Errors**: Incorrect field values (e.g., wrong dates) cause task failure.
- **Duplicates**: Writing sections more than once invalidates the letter.
- **Unresolved Dependencies**: Section e's dependency on cross_city_move when support_requested is false is ambiguous; follow explicit policy rules unless clarified.

Current observations and environment feedback always override this skill.