# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Map each of the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to catalog entries using explicit policy rules
2. Validate each potential section against the policy's requirement criteria
3. Add qualifying sections sequentially using add_section
4. Submit when all required IDs are included

## Retrieved Lessons
- **onboarding-section-selection-policy**: Structured evaluation of catalog entries against facts is required. Never assume requirements based on section names alone.
- **multi-select-ol08-r15**: Specific fact-to-section mappings:
  - `support_requested = true` → include `e` (Relocation support)
  - `company_equipment = true` → include `d` (Equipment handover)
  - `cohort_training = true` → include `c` (Training schedule)
  - `normally_remote = true` → include `f` (Remote access)
  - `Appointment (a)` is likely always required for onboarding

## Execution Checklist
1. Evaluate `cohort_training`:
   - If true, add `c` (Training schedule)
2. Evaluate `company_equipment`:
   - If true, add `d` (Equipment handover)
3. Evaluate `support_requested`:
   - If true, add `e` (Relocation support)
4. Evaluate `normally_remote`:
   - If true, add `f` (Remote access)
5. Add `a` (Appointment) as it is universally required for onboarding
6. Verify no other sections (b, x, y) are included without explicit policy justification
7. Submit when all required IDs (a, c, d, e, f) are included

## Cautions
- Avoid assuming section requirements based solely on name matches (e.g., `e` is not automatically required just because of "relocation" in the request)
- Ensure no duplicate entries in the draft
- Confirm all required sections are included before submission (missing, extra, or duplicate IDs fail the task)
- Do not include sections (b, x, y) unless explicitly triggered by policy rules

Current observations and environment feedback always override this skill.