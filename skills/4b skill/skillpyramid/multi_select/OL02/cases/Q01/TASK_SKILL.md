# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and include them with correct field values from reference data.

## Possible Strategies
1. Identify always-required sections (a and b) that must be included regardless of attributes
2. Evaluate conditional sections (c, d, e, f) based on attribute values
3. Use reference data to populate section fields even when attributes are false
4. Ensure no section is included more than once

## Retrieved Lessons
- Always-required sections: a (position, start_date), b (contact_name, contact_email)
- Conditional sections: 
  - c (training_session, training_date) if cohort_training is true
  - d (handover_method, handover_date) if cross_city_move is true
  - e (relocation_contact, relocation_deadline) if cross_city_move or support_requested is true
  - f (access_slot) if normally_remote is true
- Excluded sections: g (benefit_name), x (referral_code)

## Execution Checklist
1. Write section a with position="Project Analyst" and start_date="2027-01-11"
2. Write section b with contact_name="Sam Dale" and contact_email="sam.dale@example.org"
3. Verify no other sections are included based on attribute values
4. Confirm all fields match reference data
5. Submit when draft contains exactly the required sections

## Cautions
- Only include sections where attributes are true or required by policy
- Use reference data values even when attributes are false
- Avoid duplicate sections
- Ensure relocation sections (e) are only included when cross_city_move is true
- Do not include sections that are explicitly excluded (g, x)