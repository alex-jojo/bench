# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and work order flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) to determine section inclusion criteria.
2. **Section Inclusion Rules**:
   - **Always Required**: Position/Start Date (a), Contact Name/Email (b)
   - **Conditional Inclusion**: Relocation (e) when support_requested is true
   - **Exclusion**: Relocation (e) when cross_city_move is false and support_requested is false
   - **Access Slot (f)**: Included when normally_remote is true

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Attribute-based section selection
- **multi-select-ol03-r11**: Cross-city move and support request logic
- **multi-select-ol03-r19**: Relocation and training section inclusion rules

## Execution Checklist
1. **Check support_requested**: If true, include relocation sections (e).
2. **Verify cross_city_move**: If false and support_requested is false, exclude relocation sections.
3. **Confirm normally_remote**: If true, include access slot (f).
4. **Write sections**: Use `write_section` for required sections with exact reference values.
5. **Submit**: Call `submit()` after all required sections are correctly included.

## Cautions
- Ensure sections are only included if they match required attributes.
- Avoid duplicate sections.
- Field values must exactly match reference data.
- Policy overrides attribute-based rules when conflicting.

Current observations and environment feedback always override this skill.