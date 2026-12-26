# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by conditionally including required sections based on employee attributes and work order data, then submit the completed letter.

## Possible Strategies
1. Evaluate all five attributes to determine section inclusion criteria
2. Write required sections using reference data fields
3. Submit the letter once all required sections are correctly appended

## Retrieved Lessons
- Mandatory sections "a" (Position & Start Date) and "b" (Contact Info) are always required
- Conditional sections depend on attribute values (e.g., "c" for cohort_training, "d" for company_equipment)
- No flags are active (all boolean attributes are false), so only mandatory sections apply
- Field values must match reference data exactly
- Sections must be unique in the draft; duplicates are rejected

## Execution Checklist
1. **Verify attributes**: Confirm all flags are false (cohort_training=false, company_equipment=false, cross_city_move=false, support_requested=false, normally_remote=false)
2. **Write section "a"**:
   - Section ID: "a"
   - Fields: 
     - position: "Project Analyst"
     - start_date: "2027-01-11"
3. **Write section "b"**:
   - Section ID: "b"
   - Fields: 
     - contact_name: "Sam Dale"
     - contact_email: "sam.dale@example.org"
4. **Submit**:
   - Call submit() after all required sections are written

## Cautions
- No sections should be included unless explicitly required by the policy
- Field values must match reference data exactly
- The submit() function must be reserved for the final step
- No additional sections (e.g., "c", "d", "e", "f") are required with all flags inactive

Current observations and environment feedback always override this skill.