# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring field accuracy and policy compliance.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Extract field values from reference data
3. Use write_section for each required section with exact field values
4. Submit the completed letter when all required sections are included

## Retrieved Lessons
- **Attribute-based selection**: Use cohort_training and company_equipment flags to determine required sections (Section c and d)
- **Field accuracy**: All section fields must match reference data exactly (e.g., training_date must be "2027-02-04")
- **Policy compliance**: Only include sections based on valid attribute combinations (max 2 attributes per section)
- **Uniqueness**: Avoid duplicate sections even if first write is correct

## Execution Checklist
- **Verify attributes**: Confirm cohort_training=true and company_equipment=true
- **Write Section c**: 
  - Section ID: "c"
  - Fields: {"training_session": "TR-7317", "training_date": "2027-02-04"}
- **Write Section d**: 
  - Section ID: "d"
  - Fields: {"handover_method": "desk pickup", "handover_date": "2027-01-29"}
- **Write Mandatory Sections**:
  - Section a (Position & Start Date): {"position": "Project Analyst", "start_date": "2027-02-01"}
  - Section b (Contact Info): {"contact_name": "Alex Reed", "contact_email": "alex.reed@example.org"}
- **Final Submission**: Call submit() after all required sections are written

## Cautions
- Do not include Section e (relief contact) as support_requested=false
- Verify all dates and identifiers match reference data exactly
- Avoid writing any sections not specified in the policy rules
- Ensure no duplicate sections are written (even if first attempt is correct)
- Field mismatches invalidate the entire letter

Current observations and environment feedback always override this skill.