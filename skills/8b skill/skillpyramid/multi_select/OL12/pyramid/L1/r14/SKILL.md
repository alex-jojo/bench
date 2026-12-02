---
name: multi-select-ol12-r14
description: |
  Determines onboarding letter sections based on employee attributes, reusing foundational sections from always-required-sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Includes conditional sections in an onboarding letter based on employee attributes while reusing mandatory sections from a shared skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes (cross_city_move, support_requested, normally_remote).

## Inputs / Expected Context
- cross_city_move flag
- support_requested flag
- normally_remote flag

## Workflow
1. [reuse skill: always-required-sections | when: letter generation | provides: position/start date and contact info]
2. If cross_city_move is true, include Section d (Handover Method & Date)
3. If cross_city_move and support_requested are both true, include Section e (Relocation Contact & Deadline)
4. If normally_remote is true, include Section x (Referral Code)

## Verification
Confirm:
- Conditional sections d/e/x are included only when their respective flags are true
- No duplicate or incorrect sections are present

## Constraints / Guardrails
- Cannot include Section x unless normally_remote is explicitly true
- Must follow exact field requirements for all sections
- Conditional sections must align with flag states

## Output
A complete onboarding letter containing conditionally included sections d/e/x based on employee attributes, with mandatory sections handled by the shared skill
