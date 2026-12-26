# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee attributes and company policy rules.

## Possible Strategies
1. Parse employee attributes from work_order.flags
2. Cross-reference each catalog entry with applicable facts using explicit policy rules
3. Add matching section IDs to draft
4. Submit when all required sections are selected

## Retrieved Lessons
- From multi-select-ol07-r02: Section e (Relocation support) is required when `support_requested` is true
- From multi-select-ol07-r06: Section a (Appointment) is required when both `support_requested` and `cross_city_move` are true; Section x (Referral award) is required when `cross_city_move` is true

## Execution Checklist
1. Check if `support_requested` is true → Add section e (Relocation support)
2. Check if both `support_requested` and `cross_city_move` are true → Add section a (Appointment)
3. Check if `cross_city_move` is true → Add section x (Referral award)
4. Do not add sections based on name matching alone (e.g., "relocation" in section e is justified by `support_requested` being true, not just semantic similarity)
5. Avoid adding sections not explicitly justified by policy rules (e.g., sections b, c, d, f, y are not required based on current facts and available evidence)

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "relocation support" ≠ `support_requested` by policy definition)
- Strictly follow policy rules that may differ from intuitive expectations (e.g., section d may be required regardless of `company_equipment` status)
- A single example cannot establish universal rules (e.g., section x may be required for cross-city moves but not always)

Current observations and environment feedback always override this skill.