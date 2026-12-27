---
name: multi-select-ol01-r03
description: |
  Provisional Skill: Adds onboarding sections based on employee facts, delegating to onboarding-requirements for fact-driven decisions.
---

# Multi-Select Onboarding Requirements

## Purpose
Delegates onboarding section selection to a fact-based skill, ensuring alignment with policy-driven criteria.

## When to Use
When determining which onboarding sections to include based on employee attributes like cohort training, equipment issuance, remote work status, and relocation needs.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training or company_equipment or normally_remote or support_requested | provides: fact-driven section selection]

## Verification
Check that sections a, c, d, f are included when their corresponding facts are true, and exclude sections not explicitly required by the policy.

## Constraints / Guardrails
- Only delegates to onboarding-requirements when facts explicitly trigger section inclusion.
- Does not include sections without direct fact-based justification (e.g., b, x, y).

## Output
A draft containing sections a, c, d, f when their facts are true, and excluding untested or unsupported sections.
