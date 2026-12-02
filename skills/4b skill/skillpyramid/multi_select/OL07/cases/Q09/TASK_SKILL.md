# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values are populated.

## Possible Strategies
1. Evaluate each catalog section against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Map sections to attributes that trigger their inclusion (e.g., support_requested → relocation section)
3. Use reference data to populate section fields
4. Validate sections against the current work order's attribute values

## Retrieved Lessons
- **multi-select-ol07-r03**: Use work order attributes to determine section inclusion (e.g., support_requested → section e)
- **multi-select-ol07-r10**: Map sections to employee attributes (e.g., normally_remote → section f)
- **multi-select-ol07-r11**: Verify section fields against reference data (e.g., access_slot for normally_remote)

## Execution Checklist
1. **Check attributes**: 
   - Always required sections (a, b)
   - Conditionally required sections (e for support_requested, f for normally_remote)
   - Exclude sections where attributes are false (c for cohort_training, d for company_equipment)
2. **Populate fields**:
   - Use reference data for position, contact info, relocation details, and access slot
   - Ensure fields match exact values from the work order
3. **Write sections**:
   - Use `write_section(section, fields)` for each required section
   - Include sections a, b, e, f for this work order
4. **Submit**:
   - Call `submit()` when all required sections are correctly written

## Cautions
- Ensure field values exactly match reference data
- Avoid duplicate sections (e.g., don't include section d when company_equipment is false)
- Validate attribute values before section inclusion
- Current observations and environment feedback always override this skill