# Onboarding Letter Preparation for OL10 Work Order Q03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter for OL10 work order Q03 with company equipment provided, ensuring all required sections are included with correct field values.

## Possible Strategies
1. Analyze work_order flags and reference data
2. Determine required sections based on company_equipment=true
3. Write sections with correct field values
4. Submit final letter with all required sections

## Retrieved Lessons
- **Always Required Sections (a & b):** Position/start_date and contact_name/email are always included (multi-select-ol10-r16, multi-select-ol10-r05)
- **Conditional Sections:** No additional sections are required for company_equipment=true when cross_city_move=false and support_requested=false (multi-select-ol10-r19, multi-select-ol10-r05)

## Execution Checklist
1. **Write Section a (Position & Start Date):**
   - Fields: position, start_date
   - Values: "Office Coordinator", "2027-01-25"
2. **Write Section b (Contact Information):**
   - Fields: contact_name, contact_email
   - Values: "Robin Hale", "robin.hale@example.org"
3. **Submit the completed letter**

## Cautions
- Avoid duplicate sections (section a was duplicated in trajectory R19, leading to failure)
- Ensure no sections are omitted for company_equipment=true when cross_city_move=false
- Verify field values match reference data exactly

Current observations and environment feedback always override this skill.