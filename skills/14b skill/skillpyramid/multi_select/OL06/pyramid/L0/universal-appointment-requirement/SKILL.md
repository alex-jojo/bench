---
name: universal-appointment-requirement
description: |
  Appointment (a) is universally required for all onboarding tasks regardless of other conditions
---

# Universal Appointment Requirement

## Purpose
Ensure the Appointment section (a) is always included in onboarding workflows as a mandatory step.

## When to Use
Whenever any onboarding task is initiated, regardless of employee-specific facts or conditions.

## Inputs / Expected Context
None - this is a policy rule that applies unconditionally to all onboarding tasks.

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Include section "a" (Appointment) in the onboarding draft
3. Do not exclude "a" based on any employee facts or policy conditions

## Verification
Confirm that section "a" is present in the onboarding draft and was rewarded in the task outcome.

## Constraints / Guardrails
- This rule applies to all onboarding tasks without exception
- No other facts or conditions can override the requirement for "a"
- This rule exists independently of other section requirements

## Output
A onboarding draft that includes section "a" (Appointment) as the first required element
