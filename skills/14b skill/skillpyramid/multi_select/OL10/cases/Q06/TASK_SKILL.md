# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on employee attributes (normally_remote, cohort_training, etc.) and company policy constraints.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Include section f (access slot) when normally_remote = true
3. Exclude sections that depend on false flags (company_equipment, cross_city_move, support_requested)
4. Verify all field values are copied verbatim from work_order.reference

## Retrieved Lessons
- Mandatory sections a and b must always be included regardless of other flags
- Section f (access_slot) is conditionally required when normally_remote = true
- Sections dependent on company_equipment, cross_city_move, or support_requested are excluded when those flags are false
- Duplicates disqualify the letter regardless of field correctness

## Execution Checklist
1. Parse work_order.flags: 
   - normally_remote = true
   - cohort_training = false
   - company_equipment = false
   - cross_city_move = false
   - support_requested = false

2. Write section a with fields:
   - position: "Design Assistant"
   - start_date: "2027-02-15"

3. Write section b with fields:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"

4. Write section f with fields:
   - access_slot: "2027-02-15 09:30 UTC"

5. Verify no sections are included that depend on false flags (equipment, relocation, training)

6. Submit when all required sections are correctly included

## Cautions
- Must copy field values verbatim from work_order.reference
- Avoid adding sections not mandated by the policy
- Respect the single-copy-per-section constraint
- Do not include sections for equipment, relocation, or training when corresponding flags are false
- Verify section f is only included when normally_remote = true

Current observations and environment feedback always override this skill.