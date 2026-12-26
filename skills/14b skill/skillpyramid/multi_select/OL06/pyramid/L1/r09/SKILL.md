---
name: multi-select-ol06-r09
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Requirement
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e)** is required when `support_requested` is true (observed in this case). This was **missing** in the draft, leading to task failure.
- **Equipment Handover (d)** is excluded when `company_equipment` is false (observed here). Its inclusion in the draft was **incorrect**.
- **Remote Access (f)** is required when `normally_remote` is true (observed). This was correctly added.
- **Training Schedule (c)** is likely tied to `cohort_training` (true here). While added, its reward was 0, suggesting it may not be required, but this remains **unresolved** due to ambiguous policy.
- **Referral Award (x)** and **Anniversary Benefit (y)** are unrelated to the observed facts and were **incorrectly added**.

**Unresolved Alternatives:**
- The applicability of **Training Schedule (c)** depends on unstated policy rules. Its inclusion/exclusion cannot be definitively ruled out based on the observed facts alone.

**Evidence:**
- Missing `e` (relocation support) directly violates the policy for `support_requested = true` (trajectory ID R09).
- Incorrect inclusion of `d`, `x`, and `y` contradicts observed facts (`company_equipment = false`, no referral/anniversary mentions).

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiated | provides: mandatory appointment inclusion]
2. Check if `support_requested` is true → include section `e` (Relocation Support)
3. Check if `company_equipment` is false → exclude section `d` (Equipment Handover)
4. Check if `normally_remote` is true → include section `f` (Remote Access)
5. Check if `cohort_training` is true → consider including section `c` (Training Schedule), though policy ambiguity remains
6. Exclude sections `x` and `y` as they are unrelated to observed facts

## Verification
Confirm:
- Section `a` (Appointment) is present via reuse reference
- Section `e` is included when `support_requested = true`
- Section `d` is excluded when `company_equipment = false`
- Section `f` is included when `normally_remote = true`
- Sections `x` and `y` are not included

## Constraints / Guardrails
- The universal appointment requirement cannot be overridden by any other condition
- Section `c` inclusion remains policy-ambiguous and requires further clarification
- Sections `x` and `y` must be excluded unless explicitly requested in the work order

## Output
A onboarding draft that includes section `a` (Appointment) as the first required element and applies conditional rules for other sections based on employee facts.
