# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the five facts using explicit policy rules, checking for direct fact matches or conditional dependencies. For example:
- Section d ("Equipment handover") is required when company_equipment is true.
- Section f ("Remote access") is required when normally_remote is true.
- Section e ("Relocation support") is required only when support_requested is true, even if cross_city_move is true.

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides schema for fact-to-section mapping. For example, company_equipment directly triggers section d, and normally_remote directly triggers section f.
- **multi-select-ol11-r02**: Confirms that company_equipment being true requires section d, and normally_remote being true requires section f.
- **multi-select-ol11-r13**: Indicates that sections a and b are not always required unless explicitly tied to facts, aligning with the policy's instruction to avoid assumptions based on names.

## Execution Checklist
1. **Check company_equipment**: If true, add section d ("Equipment handover").
2. **Check normally_remote**: If true, add section f ("Remote access").
3. **Check support_requested**: If true, add section e ("Relocation support") despite cross_city_move status.
4. **Avoid assumptions**: Do not add sections like a ("Appointment") or b ("Onboarding contact") unless explicitly required by facts or policy.
5. **Exclude unrelated sections**: Do not add sections like e if support_requested is false, and exclude x ("Referral award") and y ("Anniversary benefit") unless explicitly tied to facts.

## Cautions
- Avoid assuming section requirements based on name similarity (e.g., "Relocation support" does not automatically apply to cross_city_move without support_requested being true).
- Do not include sections like a or b unless explicitly mandated by the policy or facts.
- Ensure no duplicates or omissions in the final draft; submit only the required sections once all checks are complete.

Current observations and environment feedback always override this skill.