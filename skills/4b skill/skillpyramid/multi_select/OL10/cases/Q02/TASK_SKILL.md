# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. Evaluate flags to identify required sections:
   - Section a (Position/Start Date): Always required
   - Section b (Contact Info): Always required
   - Section c (Training): Required if `cohort_training` is true
   - Section d (Handover): Required if `cross_city_move` is true
   - Section e (Relocation): Required if `support_requested` or `cross_city_move` is true
   - Section f (Access Slot): Required if `normally_remote` is true
   - Section g (Benefits): Required if `support_requested` is true

2. Map reference data fields to section requirements using the provided work order.

## Retrieved Lessons
- Always include sections a, b, and c in this case (cohort_training = true)
- Exclude sections d, e, f, g as their flags are false
- Use reference sheet values for all included sections

## Execution Checklist
1. Write section a with:
   - position: "Office Coordinator"
   - start_date: "2027-01-18"

2. Write section b with:
   - contact_name: "Casey Moss"
   - contact_email: "casey.moss@example.org"

3. Write section c with:
   - training_session: "TR-9687"
   - training_date: "2027-01-20"

4. Submit the draft after all required sections are correctly included

## Cautions
- Only include sections required by flags (cohort_training = true)
- Verify all fields match the reference sheet values
- Ensure no duplicate sections are added
- Do not include sections with no applicable values (e.g., relocation when support_requested = false)
- Current observations and environment feedback always override this skill