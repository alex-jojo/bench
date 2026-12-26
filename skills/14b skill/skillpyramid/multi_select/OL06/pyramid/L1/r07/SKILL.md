---
name: multi-select-ol06-r07
description: |
  Provisional Skill with Delegated Appointment Requirement
---

# Provisional Skill with Delegated Appointment Requirement

## Purpose
Apply conditional rules for sections e, f, and c while delegating the universal Appointment requirement to a shared atomic skill.

## When to Use
Whenever any onboarding task is initiated, regardless of employee-specific facts or conditions.

## Inputs / Expected Context
None - this is a policy rule that applies unconditionally to all onboarding tasks.

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a"]
2. When `support_requested` is true, include **section e (Relocation support)**.
3. When `normally_remote` is false, exclude **section f (Remote access)**.
4. When `cohort_training` is false, exclude **section c (Training schedule)**.

## Verification
Confirm that:
- Section "a" is present in the onboarding draft via the universal-appointment-requirement reuse.
- Section "e" is included if `support_requested` is true.
- Section "f" is excluded if `normally_remote` is false.
- Section "c" is excluded if `cohort_training` is false.

## Constraints / Guardrails
- This rule applies to all onboarding tasks without exception.
- No other facts or conditions can override the requirement for "a".
- This rule exists independently of other section requirements.

## Output
A onboarding draft that includes section "a" (Appointment) via reuse reference, with conditional inclusion/exclusion of sections e, f, and c based on employee-specific facts.
