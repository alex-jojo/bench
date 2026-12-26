# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring compliance with section inclusion rules and field accuracy.

## Possible Strategies
1. Identify required sections using attribute combinations from the work order flags
2. Extract field values from the reference data
3. Validate section-field accuracy against the reference
4. Submit the completed letter with all required sections

## Retrieved Lessons
- **onboarding-letter-section-inclusion-rules**: 
  - Always include sections a (position/start date) and b (contact name/email)
  - Include section c (training session/date) when cohort_training is true
  - Include section f (access slot) when normally_remote is true
  - Validate all fields match reference data exactly
  - Avoid duplicate sections and ensure no section depends on more than two attributes

## Execution Checklist
1. **Check employee attributes**: 
   - cohort_training: true
   - normally_remote: true
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false

2. **Write required sections**:
   - Section a (Position & Start Date): 
     - position: "Design Assistant"
     - start_date: "2027-02-08"
   - Section b (Contact Name & Email): 
     - contact_name: "Casey Moss"
     - contact_email: "casey.moss@example.org"
   - Section c (Training Session & Date): 
     - training_session: "TR-4803"
     - training_date: "2027-02-09"
   - Section f (Access Slot): 
     - access_slot: "2027-02-08 11:00 UTC"

3. **Verify field accuracy**:
   - Confirm all values match reference data exactly
   - Check for duplicate sections (none required in this case)

4. **Submit the letter**:
   - Call submit() after all required sections are written
   - Ensure no extra sections are added

## Cautions
- Always verify field values match reference data exactly
- Reserve final call for submit() 
- Avoid adding sections based on unsupported attribute combinations
- Watch for potential conflicts in untested scenarios (e.g., section e dependencies)

Current observations and environment feedback always override this skill.