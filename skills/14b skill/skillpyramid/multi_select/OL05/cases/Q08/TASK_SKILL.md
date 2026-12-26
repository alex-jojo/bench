# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog entry against policy rules using employee facts. Add required sections sequentially based on explicit policy dependencies, not name matching.

## Retrieved Lessons
- From multi-select-ol05-r01: Relocation support (e) is required when `support_requested = true`.
- From multi-select-ol05-r04: Equipment handover (d) is required when `company_equipment = true`.
- From multi-select-ol05-r03: Remote access (f) is conditionally required based on `normally_remote` status.
- From multi-select-ol05-r15: Some sections (a, b, c, d, x, y) may be universally required regardless of facts.

## Execution Checklist
1. Check `support_requested` status:
   - If true, add **e** (Relocation support)
2. Check `company_equipment` status:
   - If true, add **d** (Equipment handover)
3. Check `normally_remote` status:
   - If true, add **f** (Remote access)
4. Check `cohort_training` status:
   - If true, add **c** (Training schedule)
5. Verify if **a** (Appointment) or **b** (Onboarding contact) are universally required (policy ambiguity)
6. Exclude **x** (Referral award) and **y** (Anniversary benefit) unless explicitly tied to facts

## Cautions
- Do not assume section requirements based on name matches alone
- Verify each catalog entry against explicit policy rules
- Avoid adding sections (e.g., x/y) unless directly tied to facts
- Treat sections like **f** and **e** with caution based on `normally_remote` and `support_requested` values
- Policy may require sections unconditionally (e.g., d in r15) despite fact values

Current observations and environment feedback always override this skill.