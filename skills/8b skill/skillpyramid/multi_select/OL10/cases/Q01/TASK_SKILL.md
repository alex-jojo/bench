# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules when no active flags are present.

## Possible Strategies
1. Always include Appointment (a) as a mandatory section.
2. Exclude sections not directly tied to explicit policy rules when flags are false.
3. Avoid adding untested sections like referral award (x) or anniversary benefit (y) without explicit policy justification.

## Retrieved Lessons
- **Appointment (a)** is required for all onboarding processes (confirmed by reward in step 1).
- **Training schedule (c)** is included if the employee requires any training, but cohort_training is explicitly false here.
- **Equipment handover (d)** depends on company_equipment or support_requested, both of which are false.
- **Relocation support (e)** is excluded when cross_city_move and support_requested are both false.
- **Referral award (x)** and **Anniversary benefit (y)** were added without explicit policy justification and received no reward.

## Execution Checklist
1. **Add "a" (Appointment)** - Mandatory for all onboarding workflows.
2. **Avoid other sections** - No flags are true, and no policy rules require additional sections.
3. **Submit** - Finalize the draft with only the required section.

## Cautions
- Policy may require sections even when flags are false; avoid assumptions about option names.
- Prioritize sections tied directly to stated conditions and avoid untested additions.

Current observations and environment feedback always override this skill.