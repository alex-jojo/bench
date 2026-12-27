# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes like cohort training, equipment issuance, remote work status, and relocation needs.

## Possible Strategies
- Check each fact (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against the policy.
- Apply sections based on direct fact-based justification, not option names.

## Retrieved Lessons
- **onboarding-requirements**: Identifies fact-driven section selection (a, c, d, f) but must align with current facts.
- **multi-select-ol01-r07**: Delegates to canonical skill for fact-based decisions.
- **multi-select-ol01-r03**: Ensures sections are added only when facts explicitly trigger inclusion.

## Execution Checklist
1. **cohort_training = true** → Add **c (Training schedule)**.
2. **normally_remote = true** → Add **f (Remote access)**.
3. **company_equipment = false** → Do **not** add **d (Equipment handover)**.
4. **cross_city_move = false** and **support_requested = false** → Do **not** add **e (Relocation support)**.
5. **Specific start date (2027-05-31)** → Add **a (Appointment)**.

## Cautions
- Do not assume option names indicate requirements; rely strictly on facts and policy.
- Exclude sections not explicitly required by the policy (e.g., b, x, y).
- Verify that all sections match exactly the ones returned by the policy-based logic.

Current observations and environment feedback always override this skill.