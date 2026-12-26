---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Check each catalog entry against these conditions:
- **a** (Appointment): Always required
- **b** (Onboarding contact): Always required
- **c** (Training schedule): Required if `cohort_training` is true
- **d** (Equipment handover): Required if `company_equipment` is true
- **e** (Relocation support): Required if `cross_city_move` AND `support_requested` are both true
- **f** (Remote access): Required if `normally_remote` is true
- **x** (Referral award): Never required
- **y** (Anniversary benefit): Never required

Each catalog entry must be checked against the five facts independently. Do not assume relevance based on section names. For example:
  - Section `c` applies if `cohort_training` is true
  - Section `e` applies if `cross_city_move` AND `support_requested` are both true
  - Sections `x`/`y` never apply unless explicitly stated in the request

- **Strict Fact-Only Matching**: Sections must be selected based solely on the five defined facts and explicit policy rules, not section names. For example, cross_city_move=true does not automatically trigger section e unless support_requested=true.
- **Check All Catalog Entries**: Systematically verify each catalog ID against policy conditions, even if no reward is expected. Omit sections unless policy explicitly requires them.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check each section's conditions against the employee's facts
2. Use `add_section()` only for sections meeting their conditional requirements
3. Avoid adding sections marked as 'Never required'
4. Submit only when all required sections are included exactly once

Before adding any section, verify it matches the applicability rules. Reject sections with no policy basis in the facts. Only add sections with explicit conditional matches.
