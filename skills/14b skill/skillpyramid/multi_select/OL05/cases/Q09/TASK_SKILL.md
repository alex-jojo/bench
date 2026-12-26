# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the five defined facts using the company's fixed policy, which may require sections based on specific fact combinations even if their names do not explicitly match request attributes.

## Retrieved Lessons
- **multi-select-ol05-r20**: Cross-city move and support request handling show that relocation support (e) is required when support_requested is true, regardless of cross_city_move status.
- **multi-select-ol05-r04**: Fact-based section evaluation confirms that onboarding contact (b) is required when cross_city_move is true, and relocation support (e) is required when support_requested is true.
- **multi-select-ol05-r17**: Onboarding work order selection logic indicates that onboarding contact (b) is required for cross_city_move, and relocation support (e) is required for support_requested.

## Execution Checklist
1. Parse the five onboarding facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
2. Evaluate each catalog entry against the policy:
   - **b (Onboarding contact)**: Required when cross_city_move is true.
   - **e (Relocation support)**: Required when support_requested is true.
   - Other sections (a, c, d, f, x, y) are not required based on the current facts.
3. Add required section IDs one at a time using `add_section(section)`.
4. Submit the complete selection using `submit()`.

## Cautions
- Do not assume section requirements based solely on name matches; always verify against the company's fixed policy.
- Avoid adding sections not explicitly mandated by the facts and policy.
- Ensure no duplicates or missing required IDs in the final submission.

Current observations and environment feedback always override this skill.