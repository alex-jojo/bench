# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
1. Evaluate each catalog entry independently against the five facts using explicit policy rules.
2. Apply conditional logic from retrieved skills (e.g., include "Training schedule" (c) when `cohort_training` is true).
3. Exclude sections not mandated by the facts (e.g., avoid "Referral award" (x) unless explicitly justified).

## Retrieved Lessons
- **onboarding-section-policy-logic**: Sections are determined by facts, not names. For example, "Relocation support" (e) is required only if `support_requested` is true.
- **multi-select-ol11-r01**: "Relocation support" (e) is required if `support_requested` is true; "Remote access" (f) is required if `normally_remote` is true.
- **multi-select-ol11-r03**: "Appointment" (a) and "Onboarding contact" (b) are required for all onboarding tasks.
- **multi-select-ol11-r06**: "Training schedule" (c) is required if `cohort_training` is true; "Equipment handover" (d) is required if `company_equipment` is true.

## Execution Checklist
1. **Check `cohort_training`**: If true, include "Training schedule" (c).
2. **Check `company_equipment`**: If true, include "Equipment handover" (d).
3. **Check `support_requested`**: If true, include "Relocation support" (e).
4. **Check `normally_remote`**: If true, include "Remote access" (f).
5. **Include "Appointment" (a) and "Onboarding contact" (b)** unconditionally, as per retrieved skills.
6. **Exclude all other sections** (x, y, etc.) unless explicitly justified by the facts.

## Cautions
- Do not assume section requirements based on names (e.g., "Anniversary benefit" (y) is not inherently tied to any fact).
- Verify that sections are determined by facts, not intuition (e.g., "Training schedule" (c) may be excluded when `cohort_training` is false, even if it seems intuitive to include it).
- Avoid adding sections like "Referral award" (x) unless explicitly justified by the request.

Current observations and environment feedback always override this skill.